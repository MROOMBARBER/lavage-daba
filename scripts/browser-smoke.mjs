import { chromium, devices } from 'playwright';
import { readFileSync, mkdirSync } from 'node:fs';
import assert from 'node:assert/strict';
const routes=[...readFileSync('sitemap.xml','utf8').matchAll(/<loc>(.*?)<\/loc>/g)].map(m=>new URL(m[1]).pathname);
const browser=await chromium.launch({headless:true});
mkdirSync('qa-results',{recursive:true});
try {
 for(const [name,profile] of [['mobile',devices['iPhone 13']],['android',devices['Pixel 7']],['desktop',{viewport:{width:1440,height:900}}]]){
  const ctx=await browser.newContext({...profile,reducedMotion:'reduce'});
  await ctx.addInitScript(()=>{window.gtag=(...args)=>{(window.__qaEvents??=[]).push(args)}});
  await ctx.route('https://wa.me/**',route=>route.abort());
  await ctx.route('https://www.google-analytics.com/**',route=>route.abort());
  for(const path of routes){
   const page=await ctx.newPage();
   const res=await page.goto('http://127.0.0.1:4173'+path,{waitUntil:'domcontentloaded',timeout:45000});
   assert.equal(res.status(),200,path);
   assert.equal(await page.locator('h1').count(),1,path);
   assert.ok(await page.locator('h1').isVisible(),path);
   assert.equal(await page.locator('script[src*="cdn.tailwindcss.com"]').count(),0);
   const css=page.locator('link[href="/assets/tailwind.min.css"]');
   if(await css.count())assert.ok(await css.evaluate(el=>!!el.sheet),path+' CSS');
   const links=await page.locator('a[href^="https://wa.me/"]').evaluateAll(els=>els.map(el=>el.href));
   assert.ok(links.length&&links.every(x=>new URL(x).pathname==='/212661389143'),path);
   await page.evaluate(()=>{const a=document.querySelector('a[href^="https://wa.me/"]');a.addEventListener('click',e=>e.preventDefault(),{once:true});a.click();});
   assert.ok(await page.evaluate(()=>window.__qaEvents?.some(x=>x[1]==='whatsapp_click')),path+' WA event');
   if(await page.locator('a[href^="tel:"]').count()){
    await page.evaluate(()=>{const a=document.querySelector('a[href^="tel:"]');a.addEventListener('click',e=>e.preventDefault(),{once:true});a.click();});
    assert.ok(await page.evaluate(()=>window.__qaEvents?.some(x=>x[1]==='phone_click')),path+' phone event');
   }
   if(path==='/'){
    await page.evaluate(()=>window.ldTrackBooking('Éclat'));
    assert.ok(await page.evaluate(()=>window.__qaEvents?.some(x=>x[1]==='booking_submit')), 'booking event hook');
   }
   if(path==='/'||path.includes('maarif')||path.includes('casablanca')&&!path.includes('interieur'))await page.screenshot({path:'qa-results/'+name+'-'+(path.replaceAll('/','-')||'home')+'.png',animations:'disabled',timeout:30000});
   await page.close();
  }
  await ctx.close();
 }
}finally{await browser.close()}
console.log('Browser smoke and mocked tracking events passed; live GA4 and real devices still require verification.');
