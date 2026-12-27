/* Runs only on aidealdeck.com: analytics, cookie choice and checkout helpers carried over from the current site */
if(/(^|\.)aidealdeck\.com$/.test(location.hostname)){
/* Links in our emails carry e=<that person's unsubscribe id>. Take it out of the address before analytics loads, and tell our script the person tapped a link (Dec 25: 30 days with no tap = one prompt a week). Skipped after Decline or with Global Privacy Control, except "daily again", which the person asked for. */
(function(){try{var q=new URLSearchParams(location.search),t=q.get('e'),back=q.get('daily')==='1';if(!t||!/^[a-f0-9]{20}$/.test(t))return;q.delete('e');q.delete('daily');var r=q.toString();history.replaceState(null,'',location.pathname+(r?'?'+r:'')+location.hash);
if(!back&&(navigator.globalPrivacyControl||localStorage.getItem('ck')==='no'))return;
fetch('https://script.google.com/macros/s/AKfycbxgjN_RQJlPgyL2hd6ZNf9QPRy020qsZmSF9f0kVub5vX9DwiadjtiLUhGkQRXyIXw/exec',{method:'POST',credentials:'omit',keepalive:true,body:JSON.stringify({action:'seen',t:t,daily:back?1:0})}).then(function(x){return x.json()}).then(function(j){if(!back)return;var d=document.createElement('div');d.setAttribute('role','status');d.textContent=j&&j.ok?"Done. You're back on daily prompts.":'That did not work. Reply to the email and we will fix it.';d.style.cssText='background:#2B50E6;color:#fff;font-weight:600;font-size:16px;line-height:1.4;text-align:center;padding:12px 16px';document.body.insertBefore(d,document.body.firstChild);}).catch(function(){});}catch(e){}})();
window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}
var EUV=false,CKV=null;try{EUV=/^(Europe\/|Atlantic\/(Reykjavik|Canary|Madeira|Azores|Faroe))/.test(Intl.DateTimeFormat().resolvedOptions().timeZone||'');CKV=localStorage.getItem('ck');}catch(e){}
var TEAM=false;try{var tq=/[?&]team=(on|off)\b/.exec(location.search);if(tq){if(tq[1]==='on')localStorage.setItem('add_team','1');else localStorage.removeItem('add_team');}TEAM=localStorage.getItem('add_team')==='1';}catch(e){}
if(TEAM)document.addEventListener('DOMContentLoaded',function(){var d=document.createElement('div');d.textContent='Team view: this device is not counted as a visitor.';d.style.cssText='background:#D4AE5C;color:#13203F;font:600 12px/1.4 Arial,sans-serif;text-align:center;padding:4px 8px';document.body.insertBefore(d,document.body.firstChild);});
window.ADD_NEEDS_CONSENT=CKV===null&&!navigator.globalPrivacyControl;window.ADD_EU=EUV;window.ADD_TRACK=!TEAM&&!navigator.globalPrivacyControl&&(CKV==='yes'||(CKV===null&&!EUV));
window.ADD_SCRUB=function(t){return String(t||'').replace(/[^\s@]+@[^\s@]+\.[^\s@]+/g,'[email]').replace(/(\+?\d[\d\s().-]{7,}\d)/g,'[phone]');};
if(window.ADD_TRACK){
/* Dec 25 (Kyle: make phones quicker): the page comes first. Google, Meta and Clarity load one at a time, on the first touch or scroll, or 2 seconds after the page is done. Events wait in line until then. If someone leaves first, Meta still gets its events by a tiny picture request. */
var LATER=[];function tagJS(u){LATER.push(u);}
tagJS('https://www.googletagmanager.com/gtag/js?id=G-GG42FBV7Z8');
gtag('js',new Date());gtag('config','G-GG42FBV7Z8');
!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];tagJS(v)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init','2646978299095912');
fbq('track','PageView');
(function(c,l,a,r,i){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};tagJS('https://www.clarity.ms/tag/'+i);})(window,document,'clarity','script','zj9l2a03km');
fbq('track','ViewContent',{content_name:'The AI Agent Deck',value:49,currency:'USD'});
(function(){var on=false,EV=['pointerdown','touchstart','keydown','scroll'];
function next(){var u=LATER.shift();if(!u)return;var t=document.createElement('script');t.async=true;t.src=u;t.onload=t.onerror=function(){setTimeout(next,250);};document.head.appendChild(t);}
function start(){if(on)return;on=true;EV.forEach(function(k){window.removeEventListener(k,start,true);});next();}
EV.forEach(function(k){window.addEventListener(k,start,{capture:true,passive:true});});
function timer(){setTimeout(function(){window.requestIdleCallback?requestIdleCallback(start,{timeout:1500}):start();},2000);}
if(document.readyState==='complete')timer();else window.addEventListener('load',timer);
window.addEventListener('pagehide',function(){if(!window.fbq||fbq.callMethod||!fbq.queue)return;[].slice.call(fbq.queue).forEach(function(a){if(a[0]!=='track')return;var d=a[2]||{},q='https://www.facebook.com/tr?id=2646978299095912&noscript=1&ev='+encodeURIComponent(a[1])+'&dl='+encodeURIComponent(location.href.split('#')[0]);['content_name','value','currency'].forEach(function(k){if(d[k]!=null)q+='&cd['+k+']='+encodeURIComponent(d[k]);});try{fetch(q,{mode:'no-cors',keepalive:true,credentials:'include'});}catch(e){new Image().src=q;}});fbq.queue=[];});
})();
}
/* Path tracking: tag every buy link with the page, the button position and the ad campaign that brought the visitor. */
(function(){
var page=({'/':'deck','/numbers/':'numbers','/free/':'free','/demo/':'demo','/faq/':'faq'})[location.pathname]||(location.pathname.indexOf('/cards/')===0?'card_'+location.pathname.split('/')[2]:'other');
var ad={};try{var q=new URLSearchParams(location.search);['utm_source','utm_campaign','utm_term'].forEach(function(k){var v=q.get(k);if(v)ad[k]=v.slice(0,80);});
 if(Object.keys(ad).length){sessionStorage.setItem('ad',JSON.stringify(ad));}else{ad=JSON.parse(sessionStorage.getItem('ad')||'{}');}
 if(!sessionStorage.getItem('land'))sessionStorage.setItem('land',page);}catch(e){}
var land=page;try{land=sessionStorage.getItem('land')||page;}catch(e){}
function pos(a){var m=[['.hd','topbar'],['.stick','mobilebar'],['.hero','hero'],['.gohero','hero'],['.chatp','chat'],['.dlg','details'],['.pay','pricebox'],['.ones','cardgrid'],['.last','lastband'],['#demo','demo'],['.cta','blog']];for(var i=0;i<m.length;i++){if(a.closest(m[i][0]))return m[i][1];}return 'other';}
function tag(){document.querySelectorAll('a[data-buy]').forEach(function(a){try{var u=new URL(a.href);u.searchParams.set('utm_source',ad.utm_source||'direct');u.searchParams.set('utm_medium','site_'+land);u.searchParams.set('utm_campaign',ad.utm_campaign||'none');u.searchParams.set('utm_content',page+'_'+pos(a));a.href=u.toString();a.setAttribute('data-pos',pos(a));}catch(e){}});}
if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',tag);}else{tag();}window.ADD_tag=tag;
document.addEventListener('click',function(e){var a=e.target.closest('a[data-buy]');if(!a)return;gtag('event','begin_checkout',{content_type:'button',content_id:page+' / '+(a.getAttribute('data-pos')||'')+' / '+a.getAttribute('data-buy'),content_group:location.pathname,item_name:a.getAttribute('data-buy'),value:parseFloat(a.getAttribute('data-value')||'0'),currency:'USD',page:page,landing:land,position:a.getAttribute('data-pos')||''});if(!window.fbq)return;fbq('track','InitiateCheckout',{content_name:a.getAttribute('data-buy'),value:parseFloat(a.getAttribute('data-value')||'0'),currency:'USD',page:page,landing:land,position:a.getAttribute('data-pos')||''});});
})();
(function(){var d=document.createElement('div');d.id='ckbar';d.hidden=true;d.innerHTML='<span id="ckmsg">We use cookies for analytics, page recordings and ads. Accept to allow them, or Decline to keep them off.</span><span class="ckb"><button type="button" data-ck="yes" id="ckyes">Accept</button><button type="button" data-ck="no">Decline</button><a href="/privacy/">Privacy</a></span>';document.body.appendChild(d);
/* lift the corner buttons, buy bar and chat above the cookie bar so nothing is covered */
function fit(){var h=d.hidden?0:Math.ceil(d.getBoundingClientRect().height);document.documentElement.style.setProperty('--ckh',h+'px');document.body.classList.toggle('ckon',h>0);}
if(window.ResizeObserver)new ResizeObserver(fit).observe(d);new MutationObserver(fit).observe(d,{attributes:true,attributeFilter:['hidden']});window.addEventListener('resize',fit);fit();})();
(function(){var b=document.getElementById('ckbar'),l=document.getElementById('cklink'),was=null;try{was=localStorage.getItem('ck');}catch(x){}if(l)l.addEventListener('click',function(e){e.preventDefault();b.hidden=false;});if(!window.ADD_EU){var m=document.getElementById('ckmsg'),y=document.getElementById('ckyes');if(m)m.textContent='We use cookies for analytics, page recordings and ads. Click Decline to turn them off.';if(y)y.textContent='OK';}if(window.ADD_NEEDS_CONSENT)b.hidden=false;b.addEventListener('click',function(e){var v=e.target.getAttribute&&e.target.getAttribute('data-ck');if(!v)return;try{localStorage.setItem('ck',v);}catch(x){}b.hidden=true;if(!!window.ADD_TRACK!==(v==='yes'))location.reload();});})();
(function(){try{var m=/[?&]ref=(REF[A-Z0-9]{5})\b/i.exec(location.search),c=m?m[1].toUpperCase():null;try{if(c)localStorage.setItem('add_ref',c);else c=localStorage.getItem('add_ref');}catch(e){}if(!c||!/^REF[A-Z0-9]{5}$/.test(c))return;function put(a){var h=a.getAttribute('href');if(h.indexOf('client_reference_id')<0)a.setAttribute('href',h+(h.indexOf('?')<0?'?':'&')+'client_reference_id='+c);}[].forEach.call(document.querySelectorAll('a[href^="https://buy.stripe.com/"]'),put);/* buttons made later (chat, pop-ups) too: the friend who shared must get the $10 */document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('a[href^="https://buy.stripe.com/"]');if(b)put(b);},true);}catch(e){}})();
(function(){var U='https://script.google.com/macros/s/AKfycbxgjN_RQJlPgyL2hd6ZNf9QPRy020qsZmSF9f0kVub5vX9DwiadjtiLUhGkQRXyIXw/exec';
document.addEventListener('submit',function(e){try{var i=e.target.querySelector&&e.target.querySelector('input[type=email]');if(i&&/^[^@\s]+@[^@\s]+\.[a-z]{2,}$/i.test(i.value.trim()))localStorage.setItem('addEm',i.value.trim().toLowerCase());}catch(x){}},true);
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[data-buy]');if(!a)return;var dk=a.getAttribute('data-buy')==='The AI Agent Deck';if(!/^https:\/\/buy\.stripe\.com\//.test(String(a.href)))return;try{var em=localStorage.getItem('addEm');if(!em||localStorage.getItem('addCart'))return;localStorage.setItem('addCart','1');var b=JSON.stringify({action:'cart',email:em,page:location.pathname,item:a.getAttribute('data-buy'),href:String(a.href).split('?')[0]});if(navigator.sendBeacon)navigator.sendBeacon(U,b);else fetch(U,{method:'POST',credentials:'omit',body:b,keepalive:true});}catch(x){}},true);})();
/* Dec 19: put the email we already know into Stripe checkout, so buyers type less. */
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="https://buy.stripe.com/"]');if(!a)return;try{var em=localStorage.getItem('addEm'),h=a.getAttribute('href');if(em&&h.indexOf('prefilled_email')<0)a.setAttribute('href',h+(h.indexOf('?')<0?'?':'&')+'prefilled_email='+encodeURIComponent(em));}catch(x){}},true);
(function(){var ua=navigator.userAgent||'';if(!/Android/i.test(ua)||!/FBAN|FBAV|FB_IAB|Instagram/i.test(ua))return;window.addEventListener('click',function(e){if(e.defaultPrevented||e.button)return;var a=e.target.closest&&e.target.closest('a[data-buy]');if(!a)return;try{var u=new URL(a.href);if(u.protocol!=='https:')return;e.preventDefault();if(window.gtag)gtag('event','open_in_chrome',{content_type:'button',content_id:location.pathname});location.href='intent://'+u.host+u.pathname+u.search+'#Intent;scheme=https;package=com.android.chrome;S.browser_fallback_url='+encodeURIComponent(u.href)+';end';}catch(x){}});})();
/* Behavior tracking (no recordings, no personal data): how long each section and card is on screen, hover time on cards, and how far people scroll. */
(function(){if(navigator.globalPrivacyControl||!('IntersectionObserver' in window))return;
(function(){
var T={},vis={},H={},maxScroll=0,sent=false;
function name(el,i){if(el.classList.contains('pcard')){var h=el.querySelector('h3');return 'card: '+(h?h.textContent.trim().slice(0,40):i);}
var id=el.id||'';var h2=el.querySelector('h1,h2');return (id?id+': ':'')+(h2?h2.textContent.trim().slice(0,50):'section '+i);}
var els=[].slice.call(document.querySelectorAll('main > section, main .pcard, .leadband'));
var io=new IntersectionObserver(function(es){var now=Date.now();es.forEach(function(e){var k=e.target._k;if(e.isIntersecting&&e.intersectionRatio>=0.4){if(!vis[k])vis[k]=now;}else if(vis[k]){T[k]=(T[k]||0)+now-vis[k];vis[k]=0;}});},{threshold:[0,0.4,0.8]});
els.forEach(function(el,i){el._k=name(el,i);io.observe(el);
if(el.classList.contains('pcard')){var t0=0;el.addEventListener('mouseenter',function(){t0=Date.now();});el.addEventListener('mouseleave',function(){if(t0){H[el._k]=(H[el._k]||0)+Date.now()-t0;t0=0;}});}});
window.addEventListener('scroll',function(){var d=document.documentElement;var p=Math.round(100*(d.scrollTop+window.innerHeight)/d.scrollHeight);if(p>maxScroll)maxScroll=Math.min(p,100);},{passive:true});
function flush(){if(sent||!window.gtag)return;sent=true;var now=Date.now(),page=location.pathname;
Object.keys(vis).forEach(function(k){if(vis[k]){T[k]=(T[k]||0)+now-vis[k];vis[k]=0;}});
Object.keys(T).map(function(k){return [k,T[k]];}).sort(function(a,b){return b[1]-a[1];}).slice(0,14).forEach(function(r){if(r[1]>=2000)gtag('event','section_time',{content_type:'section',content_id:r[0],content_group:page,value:Math.round(r[1]/1000)});});
Object.keys(H).forEach(function(k){if(H[k]>=1500)gtag('event','card_hover',{content_type:'card_hover',content_id:k,content_group:page,value:Math.round(H[k]/1000)});});
gtag('event','scroll_depth',{content_type:'scroll',content_id:page,content_group:page,value:maxScroll});}
document.addEventListener('visibilitychange',function(){if(document.visibilityState==='hidden')flush();});
window.addEventListener('pagehide',flush);
})();})();
}
