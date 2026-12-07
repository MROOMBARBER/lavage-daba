(()=>{"use strict";
window.dataLayer=window.dataLayer||[];
const entryKey="ld-entry";
let entry=location.pathname;
try{if(!sessionStorage.getItem(entryKey))sessionStorage.setItem(entryKey,entry);entry=sessionStorage.getItem(entryKey)||entry;}catch(_){}
const emit=(event,params={})=>{const detail={page_path:location.pathname,entry_path:entry,...params};if(typeof window.gtag==="function")window.gtag("event",event,detail);else window.dataLayer.push({event,...detail});};
window.ldTrack=emit;
document.addEventListener("click",e=>{
 const link=e.target.closest?.('a[href*="wa.me/"],a[href^="tel:"]');if(!link)return;
 const isWA=link.href.includes("wa.me/");
 const pack=link.closest("article")?.querySelector("h3")?.textContent.trim()||"";
 const cta=link.dataset.cta||(link.closest('[aria-label="Réservation rapide"],.sticky,.ld-mobile-booking')?"sticky":link.closest("#accueil,.hero")?"hero":link.closest("header")?"header":link.closest("footer")?"footer":"content");
 emit(isWA?"whatsapp_click":"phone_click",{cta_location:cta,...(pack?{pack:pack.slice(0,60)}:{})});
},{capture:true});
})();