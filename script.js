{
const root=document.documentElement,$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
/* aperto ora: calcolato sull'ora di Roma. Orari: 12:30-15:00 e 19:30-21:30, chiuso il mercoledì */
const SLOTS=[[750,900],[1170,1290]],CLOSED=3;
const DAYS={it:['domenica','lunedì','martedì','mercoledì','giovedì','venerdì','sabato'],en:['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']};
const hm=m=>String(Math.floor(m/60)).padStart(2,'0')+':'+String(m%60).padStart(2,'0');
function rome(){const p=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Rome',weekday:'short',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date());const g=t=>p.find(x=>x.type===t).value;return{d:['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(g('weekday')),m:+g('hour')*60+ +g('minute')}}
function status(){
 let r;try{r=rome()}catch(_){return}
 $$('#hours li').forEach(tr=>tr.classList.toggle('today',+tr.dataset.d===r.d));
 const el=$('#status'),tx=$('#stxt');if(!el||!tx)return;
 const en=root.dataset.lang==='en';
 if(r.d!==CLOSED){const s=SLOTS.find(([a,b])=>r.m>=a&&r.m<b);if(s){el.className='today open';tx.textContent=en?`Open now · until ${hm(s[1])}`:`Aperto ora · fino alle ${hm(s[1])}`;return}
  const n=SLOTS.find(([a])=>r.m<a);if(n){el.className='today closed';tx.textContent=en?`Closed now · opens today at ${hm(n[0])}`:`Ora chiuso · riapre oggi alle ${hm(n[0])}`;return}}
 let d=(r.d+1)%7,k=1;if(d===CLOSED){d=(d+1)%7;k=2}
 el.className='today closed';
 const when=k===1?(en?'tomorrow':'domani'):(en?'on '+DAYS.en[d]:DAYS.it[d]);
 tx.textContent=en?`Closed now · opens ${when} at 12:30`:`Ora chiuso · riapre ${when} alle 12:30`;
}
/* lingua */
const ATTRS=['alt','aria-label','title'];
const swapAttrs=l=>ATTRS.forEach(a=>$$(`[data-en-${a}]`).forEach(el=>{if(!el.dataset['it'+a.replace('-','')])el.dataset['it'+a.replace('-','')]=el.getAttribute(a);el.setAttribute(a,l==='en'?el.getAttribute(`data-en-${a}`):el.dataset['it'+a.replace('-','')])}));
const setLang=l=>{root.dataset.lang=l;root.lang=l;swapAttrs(l);$$('.lang button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.l===l)));try{localStorage.setItem('ddo-lang',l)}catch(_){}status()};
$$('.lang button').forEach(b=>b.addEventListener('click',()=>setLang(b.dataset.l)));
let saved=null;try{saved=localStorage.getItem('ddo-lang')}catch(_){}
/* inglese automatico solo per i visitatori con browser non italiano; i motori di ricerca vedono sempre l'italiano */
const bot=/bot|crawl|spider|slurp|lighthouse|preview/i.test(navigator.userAgent);
setLang(saved||(!bot&&!(navigator.language||'it').toLowerCase().startsWith('it')?'en':'it'));
setInterval(status,60000);
/* solo vegetariani */
const menu=$('#menu'),vt=$('#vtog');
if(menu&&vt)vt.addEventListener('click',()=>{const on=vt.getAttribute('aria-pressed')!=='true';vt.setAttribute('aria-pressed',String(on));menu.classList.toggle('vegonly',on)});
/* scheda del menu attiva */
const chips=$$('.tabs a');
if(chips.length&&'IntersectionObserver' in window){
 const map=new Map(chips.map(a=>[a.getAttribute('href').slice(1),a]));map.set('insalate',map.get('contorni'));
 const io=new IntersectionObserver(es=>{es.forEach(x=>{if(x.isIntersecting){chips.forEach(c=>c.classList.remove('on'));const c=map.get(x.target.id);if(c){c.classList.add('on');const bar=c.parentElement;bar.scrollTo({left:c.offsetLeft-bar.offsetLeft-20,behavior:'smooth'})}}})},{rootMargin:'-140px 0px -60% 0px'});
 $$('.msec').forEach(s=>io.observe(s));
}
/* mappa caricata solo su richiesta */
const lm=$('#loadmap');
if(lm)lm.addEventListener('click',()=>{const f=document.createElement('iframe');f.title='Mappa: Ristorante degli Orti, Assisi';f.loading='lazy';f.referrerPolicy='no-referrer-when-downgrade';f.src='https://www.google.com/maps?q=Ristorante+degli+Orti,+Salita+degli+Orti+8,+06081+Assisi+PG&output=embed';$('#map').append(f);lm.hidden=true});
}
