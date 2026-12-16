const fs=require('node:fs'),assert=require('node:assert/strict');
const sitemap=fs.readFileSync('sitemap.xml','utf8');
const paths=[...sitemap.matchAll(/<loc>(.*?)<\/loc>/g)].map(m=>new URL(m[1]).pathname);
const areas={'oasis':'Oasis','anfa':'Anfa','ain-chock':'Aïn Chock','californie':'Californie','bouskoura':'Bouskoura','maarif':'Maârif','ain-diab':'Aïn Diab','sidi-maarouf':'Sidi Maârouf'};
let pages=0,links=0;
for(const path of paths){
 const file='.'+path+(path.endsWith('/')?'index.html':'');
 const html=fs.readFileSync(file,'utf8');
 assert.equal((html.match(/<h1\b/gi)||[]).length,1,file+' H1');
 assert(!html.includes('cdn.tailwindcss.com'),file+' CDN');
 if(html.includes('/assets/tailwind.min.css'))assert(fs.statSync('assets/tailwind.min.css').size>1000);
 if(!path.endsWith('/'))continue;
 pages++;
 assert(html.includes('conversion.js'),file+' conversion.js');
 assert(html.includes('rel="canonical"'),file+' canonical');
 const msgs=[];
 for(const m of html.matchAll(/href=["'](https:\/\/wa\.me\/[^"']+)["']/g)){
  const url=new URL(m[1].replace(/&amp;/g,'&'));
  assert.equal(url.pathname,'/212661389143',file);
  const msg=url.searchParams.get('text');assert(msg&&msg.trim(),file);msgs.push(msg);links++;
 }
 assert(msgs.length,file+' WhatsApp');
 const slug=path.replace('/lavage-auto-domicile-','').replace(/\/$/,'');
 if(areas[slug]) for(const [pack,price] of [['Éclat',100],['Pro Gold',150],['VIP Complet',800]])assert(msgs.some(m=>m.includes(pack)&&m.includes(price+' DH')&&m.includes(areas[slug])),file+' '+pack);
}
console.log('PASS: '+paths.length+' sitemap pages; '+pages+' commercial pages; '+links+' booking links.');
