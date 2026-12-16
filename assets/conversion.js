(()=>{'use strict';
const key='ld-entry';
let entry=location.pathname;
try{if(!sessionStorage.getItem(key))sessionStorage.setItem(key,entry);entry=sessionStorage.getItem(key)||entry}catch(_){}
const normalizePack=value=>/VIP/i.test(value||'')?'VIP Complet':/Pro Gold/i.test(value||'')?'Pro Gold':/Éclat/i.test(value||'')?'Éclat':undefined;
function track(name,cta,pack){
 const params={cta_location:cta,page_path:location.pathname,entry_path:entry};
 const normalized=normalizePack(pack);if(normalized)params.pack=normalized;
 if(typeof window.gtag==='function')window.gtag('event',name,params);
 else {window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:name,...params});}
}
window.ldTrackBooking=pack=>{track('booking_submit','booking_form',pack);track('whatsapp_click','booking_form',pack)};
document.addEventListener('click',e=>{
 const a=e.target.closest?.('a[href]');if(!a)return;
 const wa=a.hostname==='wa.me',phone=a.protocol==='tel:';if(!wa&&!phone)return;
 const cta=a.dataset.cta||(a.closest('.ld-hero-conversion')?'hero':a.closest('header')?'header':a.closest('[aria-label="Réservation rapide"],.ld-service-sticky,.sticky')?'sticky':a.closest('footer')?'footer':'content');
 const msg=wa?(new URL(a.href).searchParams.get('text')||''):'';
 const pack=normalizePack(msg);
 track(wa?'whatsapp_click':'phone_click',cta,pack);
},true);
})();
