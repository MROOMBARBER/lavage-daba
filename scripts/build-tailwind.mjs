import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
const xml = readFileSync('sitemap.xml','utf8');
const routes = [...xml.matchAll(/<loc>(.*?)<\/loc>/g)].map(m => new URL(m[1]).pathname);
assert.equal(routes.length,13);
const pages = routes.map(p => p.replace(/^\//,'').replace(/\/?$/,'/')+'index.html').map(p=>p.replace(/^\//,''));
const packs = [['Éclat',100],['Pro Gold',150],['VIP Complet',800]];
const districts = {'ain-chock':'Aïn Chock','ain-diab':'Aïn Diab','anfa':'Anfa','bouskoura':'Bouskoura','californie':'Californie','maarif':'Maârif','oasis':'Oasis','sidi-maarouf':'Sidi Maârouf'};
let count=0, links=0;
const changed=[];
for (const file of pages) {
  const html=readFileSync(file,'utf8');
  assert.equal((html.match(/<h1\b/gi)||[]).length,1,file+' H1');
  assert.match(html,/<link\b[^>]*rel=["']canonical["']/i,file+' canonical');
  assert.match(html,/\/assets\/conversion\.js/,file+' tracking');
  const messages=[...html.matchAll(/href=["'](https:\/\/wa\.me\/[^"']+)["']/g)].map(m=>{
    const u=new URL(m[1].replaceAll('&amp;','&')); assert.equal(u.pathname,'/212661389143',file);return u.searchParams.get('text')||'';
  });
  assert.ok(messages.length,file+' links'); links+=messages.length;
  const district=Object.entries(districts).find(([slug])=>file.startsWith('lavage-auto-domicile-'+slug+'/'))?.[1]||'Casablanca';
  if(!file.startsWith('zones-desservies/'))for(const [pack,price] of packs)assert.ok(messages.some(m=>m.includes(pack+' à '+price+' DH')&&m.includes(district)),file+' '+pack);
  const after=html.replace(/<script\s+src=["']https:\/\/cdn\.tailwindcss\.com["']\s*><\/script>/g,'<link rel="stylesheet" href="/assets/tailwind.min.css">').replace(/<link\s+rel=["']preconnect["']\s+href=["']https:\/\/cdn\.tailwindcss\.com["']\s*\/?>\s*/g,'');
  if(after!==html){count++;changed.push([file,after]);}
}
assert.ok(count===12||count===0,'Unexpected CDN page count: '+count);
execFileSync('npx',['--no-install','tailwindcss','-i','scripts/tailwind.input.css','--content','./*.html,./*/index.html,./assets/*.js','-o','assets/tailwind.min.css','--minify'],{stdio:'inherit'});
assert.ok(existsSync('assets/tailwind.min.css'));
assert.ok(readFileSync('assets/tailwind.min.css','utf8').length>10000);
for(const [file,after] of changed)writeFileSync(file,after);
console.log('Validated '+pages.length+' pages, '+links+' WhatsApp links; replaced CDN on '+count+' pages.');
