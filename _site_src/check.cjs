// All tests use a local static server. Intercept every external navigation.
const fs = require("node:fs");
const assert = require("node:assert/strict");
const { chromium, webkit, devices } = require("playwright");
const engine = process.argv[2];
const root = "http://127.0.0.1:4173";
const paths = [...fs.readFileSync("sitemap.xml", "utf8").matchAll(/<loc>(.*?)<\/loc>/g)]
  .map(m => new URL(m[1]).pathname);
const packs = { "Éclat": 100, "Pro Gold": 150, "VIP Complet": 800 };
const sizes = engine === "webkit" ? [[390,844]] : [[1440,900],[393,852],[1280,800],[1024,768],[768,1024],[360,800],[320,568],[430,932],[1920,1080]];
fs.mkdirSync("reports", {recursive:true});

async function check() {
  const browser = engine === "webkit" ? await webkit.launch() : await chromium.launch({channel:"chrome"});
  try {
    const issues = [];
    const requests = [];
    const ctx = await browser.newContext({reducedMotion: "reduce", deviceScaleFactor:1,
      ...(engine==="webkit" ? {...devices["iPhone 13"],deviceScaleFactor:1} : {})});
    await ctx.route("**/*", r => {
      const url = new URL(r.request().url());
      if (url.origin === root) return r.continue();
      if (url.origin === "https://wa.me") {
        requests.push(url.href);
        return r.fulfill({status:200,body:"Intercepted for testing",contentType:"text/plain"});
      }
      issues.push("External request " + url.origin);
      return r.abort();
    });
    const page = await ctx.newPage();
    page.setDefaultTimeout(6000);
    page.on("pageerror", e => issues.push(String(e)));
    page.on("response", r => { if (r.status() >= 400) issues.push(r.url()+" "+r.status()); });
    const ready = () => page.evaluate(() => document.fonts.ready.then(() => true));
    const snap = (name, fullPage=false) => page.screenshot({path:"reports/"+name+".jpg",quality:88,fullPage});
    async function widthCheck(name) {
      const delta = await page.evaluate(() => document.documentElement.scrollWidth-innerWidth);
      if (delta>1) issues.push(name+" overflows by "+delta);
    }
    for (const [width,height] of sizes) {
      await page.setViewportSize({width,height});
      await page.goto(root+"/");
      await ready();
      await widthCheck(width);
      const actions = await page.locator(".actions a").evaluateAll(elements=>elements.map(a=>a.offsetHeight));
      if (actions[0] !== actions[1]) issues.push("Button rows at "+width);
      await page.evaluate(() => Promise.all(Array.from(document.images)
        .filter(img=>img.getBoundingClientRect().top < innerHeight).map(img=>img.decode())));
      await snap(String(width));
      if ([1440,393,390].includes(width)) {
        await page.evaluate(() => Promise.all(Array.from(document.images, i => { i.loading="eager"; return i.decode(); })));
        await snap(width+"-full",true);
      }
    }
    await page.setViewportSize(engine==="webkit" ? {width:390,height:844} : {width:393,height:852});
    await page.goto(root+"/");
    assert.equal(await page.evaluate(() => performance.getEntriesByType("resource").some(r=>r.name.includes("brillance"))),false);
    await page.click(".switcher button:last-child");
    await page.waitForSelector(".scene.clean");
    await snap("result");
    await page.click(".switcher button:first-child");
    await page.click(".menu");
    await page.click('#nav a[href="#packs"]');
    assert.equal(await page.locator(".menu").getAttribute("aria-expanded"),"false");
    await snap("packs");
    await page.click(".compare");
    await snap("compare");
    await page.click("dialog .close");
    await page.click(".faq summary");
    assert(await page.locator(".faq details").first().evaluate(el=>el.open));
    await page.goto(root+"/");
    const booking = page.locator("#booking-form");
    await booking.scrollIntoViewIfNeeded();
    await page.selectOption("#booking-pack","Lavage Pro Gold - 150 DH");
    await page.selectOption("#booking-quartier","Maârif");
    await page.fill("#booking-vehicle","Porsche Cayenne");
    await snap("booking");
    const events = [];
    await ctx.exposeBinding("record",(_,name,params)=>events.push({name,params}));
    await page.evaluate(() => { window.gtag=(event,name,params)=>window.record(name,params); });
    await page.click("#booking-form button");
    await page.waitForURL("https://wa.me/**");
    const message = new URL(requests.at(-1));
    assert.equal(message.pathname,"/212661389143");
    for (const q of ["Pro Gold - 150 DH","Maârif","Porsche Cayenne"]) assert(message.searchParams.get("text").includes(q));
    assert.deepEqual(events.map(e=>e.name),["booking_submit","whatsapp_click"]);
    assert(events.every(e=>e.params.pack==="Pro Gold"));
    assert(!JSON.stringify(events).includes("Cayenne"));
    await page.goto(root+"/");
    await page.selectOption("#booking-quartier","Autre");
    await page.fill("#booking-other","   ");
    await page.fill("#booking-vehicle","Renault Clio");
    await page.click("#booking-form button");
    assert.equal(requests.length,1);
    await page.fill("#booking-other","CFC & centre");
    await page.click("#booking-form button");
    await page.waitForURL("https://wa.me/**");
    assert(new URL(requests.at(-1)).searchParams.get("text").includes("CFC & centre"));
    for(const path of paths) {
      const res = await page.goto(root+path);
      assert.equal(res.status(),200,path);
      await ready();
      await widthCheck(path);
      assert.equal(await page.locator("h1").count(),1,path);
      if (!path.endsWith("/")) continue;
      assert.equal(await page.locator('link[rel="canonical"]').getAttribute("href"),"https://lavagedaba.com"+path);
      await page.locator('script[type="application/ld+json"]').evaluate(el => JSON.parse(el.textContent));
      const links = await page.locator("a[data-cta]").evaluateAll(list=>list.map(a=>[a.href,a.dataset.pack,a.dataset.cta]));
      let count = 0;
      for (const [href,pack,source] of links) {
        if(href.startsWith("tel:")) assert.equal(href,"tel:+212661389143");
        else {
          const url = new URL(href);
          assert.equal(url.origin+url.pathname,"https://wa.me/212661389143");
          if (pack) assert(url.searchParams.get("text").includes(pack+" à "+packs[pack]+" DH"),href);
          if (source==="packs") count++;
        }
      }
      assert.equal(count,3);
      if (path.includes("bouskoura")) assert.equal(await page.inputValue("#booking-quartier"),"Bouskoura");
      if (path.includes("sidi-maarouf")) await snap("local");
      if (path.includes("lavage-complet")) assert.equal(await page.inputValue("#booking-pack"),"Lavage VIP Complet - 800 DH");
      await page.locator(".actions .primary, .bar .phone").evaluateAll(links=>links.forEach(a=>{
        a.addEventListener("click",e=>e.preventDefault(),{once:true}); a.click();
      }));
      assert.deepEqual(await page.evaluate(()=>window.dataLayer.map(e=>e.event)),["phone_click","whatsapp_click"]);
    }
    console.log("Verified", paths.length, "paths and booking flows in",engine);
    assert.deepEqual(issues,[]);
  } finally { await browser.close(); }
}
check().catch(e=>{console.error(e);process.exitCode=1;});
