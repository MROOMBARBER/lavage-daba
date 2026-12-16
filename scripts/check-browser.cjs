const {chromium,webkit,devices}=require('playwright');
const fs=require('node:fs'),assert=require('node:assert/strict');
const paths=[...fs.readFileSync('sitemap.xml','utf8').matchAll(/<loc>(.*?)<\/loc>/g)].map(m=>new URL(m[1]).pathname).filter(p=>p.endsWith('/'));
(async()=>{
 for(const [engine,device] of [[chromium,devices['Desktop Chrome']],[chromium,devices['Pixel 7']],[webkit,devices['iPhone 13']]]){
  const browser=await engine.launch({headless:true});
  try{
   const context=await browser.newContext({...device,reducedMotion:'reduce'});
   const recorded=[];
   await context.exposeBinding('__recordEvent',(_source,args)=>{recorded.push(args)});
   await context.addInitScript(()=>{window.__events=[];window.gtag=(...args)=>{window.__events.push(args);window.__recordEvent(args);};});
   await context.route('https://wa.me/**',route=>route.fulfill({status:200,body:'WhatsApp test only'}));
   const page=await context.newPage();
   for(const path of paths){
    const response=await page.goto('http://127.0.0.1:4173'+path,{waitUntil:'domcontentloaded'});
    assert.equal(response.status(),200,path);
    await page.locator('h1').waitFor({state:'visible'});
    assert.equal(await page.locator('h1').count(),1,path);
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2),path+' horizontal overflow');
    const css=await page.evaluate(()=>[...document.querySelectorAll('link[rel=stylesheet]')].filter(x=>x.href.includes('tailwind.min.css')).every(x=>!!x.sheet));assert(css,path+' CSS loaded');
    const a=page.locator('a[href^="https://wa.me/"]').first();
    const href=await a.getAttribute('href');assert.equal(new URL(href).pathname,'/212661389143');
    await a.evaluate(el=>{el.addEventListener('click',e=>e.preventDefault(),{once:true});el.click()});
    assert(await page.evaluate(()=>window.__events.some(e=>e[1]==='whatsapp_click')),path+' click tracking');
    const tel=page.locator('a[href^="tel:"]').first();
    if(await tel.count()){await tel.evaluate(el=>{el.addEventListener('click',e=>e.preventDefault(),{once:true});el.click()});assert(await page.evaluate(()=>window.__events.some(e=>e[1]==='phone_click')),path+' call tracking');}
   }
   await page.goto('http://127.0.0.1:4173/',{waitUntil:'domcontentloaded'});
   await page.selectOption('#booking-pack','Lavage Pro Gold - 150 DH');
   await page.selectOption('#booking-quartier','Maârif');
   await page.selectOption('#booking-vehicle','Porsche Cayenne');
   recorded.length=0;
   const [request]=await Promise.all([page.waitForRequest(r=>r.url().startsWith('https://wa.me/212661389143')),page.locator('#booking-form').evaluate(form=>form.requestSubmit())]);
   const msg=new URL(request.url()).searchParams.get('text');
   for(const value of ['Pro Gold - 150 DH','Maârif','Porsche Cayenne'])assert(msg.includes(value),value);
   assert(recorded.some(e=>e[1]==='booking_submit'&&e[2].pack==='Pro Gold'),'booking_submit tracking');
   assert(recorded.some(e=>e[1]==='whatsapp_click'&&e[2].cta_location==='booking_form'),'booking WhatsApp tracking');
   console.log('PASS browser '+engine.name()+' '+device.viewport.width+'px: '+paths.length+' pages and booking form');
   await context.close();
  }finally{await browser.close();}
 }
})().catch(e=>{console.error(e);process.exit(1)});
