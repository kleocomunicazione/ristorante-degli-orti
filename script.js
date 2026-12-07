{
const root=document.documentElement,$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];

/* ---- orari: aperto ora, calcolato sull'ora di Roma ----
   SLOTS: 12:30-15:00 e 19:30-21:30 (in minuti). CLOSED: giorno di chiusura settimanale (3 = mercoledì).
   CHIUSURE: periodi di ferie o chiusure straordinarie, date incluse, formato AAAA-MM-GG.
   Esempio: ['2027-01-07','2027-01-31'] */
const SLOTS=[[750,900],[1170,1290]],CLOSED=3;
const CHIUSURE=[];
const DAYS={it:['domenica','lunedì','martedì','mercoledì','giovedì','venerdì','sabato'],en:['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']};
const hm=m=>String(Math.floor(m/60)).padStart(2,'0')+':'+String(m%60).padStart(2,'0');
function rome(){
 const p=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Rome',year:'numeric',month:'2-digit',day:'2-digit',weekday:'short',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date());
 const g=t=>p.find(x=>x.type===t).value;
 return{d:['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(g('weekday')),m:+g('hour')*60+ +g('minute'),iso:`${g('year')}-${g('month')}-${g('day')}`};
}
const addDays=(iso,n)=>{const d=new Date(iso+'T12:00:00Z');d.setUTCDate(d.getUTCDate()+n);return d.toISOString().slice(0,10)};
const closedOn=iso=>CHIUSURE.find(([a,b])=>iso>=a&&iso<=b);
const dayLabel=(iso,en)=>new Date(iso+'T12:00:00Z').toLocaleDateString(en?'en-GB':'it-IT',{day:'numeric',month:'long',timeZone:'UTC'});
function status(){
 let r;try{r=rome()}catch(_){return}
 $$('#hours li').forEach(li=>li.classList.toggle('today',+li.dataset.d===r.d));
 const el=$('#status'),tx=$('#stxt');if(!el||!tx)return;
 const en=root.dataset.lang==='en';
 const hol=closedOn(r.iso);
 if(hol){
  el.className='today closed';
  tx.textContent=en?`Closed for holidays until ${dayLabel(hol[1],1)}`:`Chiuso per ferie fino al ${dayLabel(hol[1],0)}`;
  return;
 }
 if(r.d!==CLOSED){
  const s=SLOTS.find(([a,b])=>r.m>=a&&r.m<b);
  if(s){el.className='today open';tx.textContent=en?`Open now · until ${hm(s[1])}`:`Aperto ora · fino alle ${hm(s[1])}`;return}
  const n=SLOTS.find(([a])=>r.m<a);
  if(n){el.className='today closed';tx.textContent=en?`Closed now · opens today at ${hm(n[0])}`:`Ora chiuso · riapre oggi alle ${hm(n[0])}`;return}
 }
 /* prossimo giorno di apertura, saltando il mercoledì e le chiusure */
 let k=1,iso=addDays(r.iso,1),d=(r.d+1)%7;
 while(k<90&&(d===CLOSED||closedOn(iso))){k++;iso=addDays(iso,1);d=(d+1)%7}
 el.className='today closed';
 const when=k===1?(en?'tomorrow':'domani'):k<7?(en?'on '+DAYS.en[d]:DAYS.it[d]):(en?'on '+dayLabel(iso,1):'il '+dayLabel(iso,0));
 tx.textContent=en?`Closed now · opens ${when} at 12:30`:`Ora chiuso · riapre ${when} alle 12:30`;
}

/* ---- lingua ----
   Pagine italiane alla radice, inglesi in en/: i pulsanti IT/EN sono collegamenti fra le due versioni.
   Nella pagina di errore (404) e nel file unico di anteprima la lingua cambia nella pagina stessa. */
const inpage=!!root.dataset.inpage||!!root.dataset.single;
const ATTRS=['alt','aria-label','title'];
const swapAttrs=l=>ATTRS.forEach(a=>$$(`[data-${l}-${a}]`).forEach(el=>el.setAttribute(a,el.getAttribute(`data-${l}-${a}`))));
const save=l=>{try{localStorage.setItem('ddo-lang',l)}catch(_){}};
function setLang(l){
 root.dataset.lang=l;root.lang=l;swapAttrs(l);
 const tt=root.dataset[l==='en'?'titleEn':'titleIt'];if(tt)document.title=tt;
 $$('.lang button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.l===l)));
 status();
}
$$('.lang [data-l]').forEach(b=>b.addEventListener('click',ev=>{
 save(b.dataset.l);
 if(inpage){ev.preventDefault();setLang(b.dataset.l)}
 else if(b.tagName==='A'&&location.hash){ev.preventDefault();location.href=b.href+location.hash}
}));
let saved=null;try{saved=localStorage.getItem('ddo-lang')}catch(_){}
const bot=/bot|crawl|spider|slurp|lighthouse|preview/i.test(navigator.userAgent);
const browserLang=(navigator.language||'it').toLowerCase().startsWith('it')?'it':'en';
const wantsEn=new URLSearchParams(location.search).get('lang')==='en';
if(inpage){
 setLang(wantsEn?'en':(saved||(bot?'it':browserLang)));
}else{
 const page=root.lang;
 /* versione inglese: dal QR del menu (?lang=en), dalla scelta salvata o, alla prima visita, da un browser non italiano */
 const en=$('.lang a[data-l="en"]');
 if(page==='it'&&en&&!bot&&(wantsEn||saved==='en'||(!saved&&browserLang==='en'))){location.replace(en.href+location.hash)}
 setLang(page);
}
setInterval(status,60000);

/* ---- solo vegetariani ---- */
const menu=$('#menu'),vt=$('#vtog');
if(menu&&vt)vt.addEventListener('click',()=>{const on=vt.getAttribute('aria-pressed')!=='true';vt.setAttribute('aria-pressed',String(on));menu.classList.toggle('vegonly',on)});

/* ---- scheda del menu attiva ---- */
const chips=$$('.tabs a');
if(chips.length&&'IntersectionObserver' in window){
 const map=new Map(chips.map(a=>[a.getAttribute('href').slice(1),a]));map.set('insalate',map.get('contorni'));
 const io=new IntersectionObserver(es=>{es.forEach(x=>{if(x.isIntersecting){chips.forEach(c=>c.classList.remove('on'));const c=map.get(x.target.id);if(c){c.classList.add('on');const bar=c.parentElement;bar.scrollTo({left:c.offsetLeft-bar.offsetLeft-20,behavior:'smooth'})}}})},{rootMargin:'-140px 0px -60% 0px'});
 $$('.msec').forEach(s=>io.observe(s));
}

/* ---- mappa caricata solo su richiesta ---- */
const lm=$('#loadmap');
if(lm)lm.addEventListener('click',()=>{const f=document.createElement('iframe');f.title=root.dataset.lang==='en'?'Map: Ristorante degli Orti, Assisi':'Mappa: Ristorante degli Orti, Assisi';f.loading='lazy';f.referrerPolicy='no-referrer-when-downgrade';f.src='https://www.google.com/maps?q=Ristorante+degli+Orti,+Salita+degli+Orti+8,+06081+Assisi+PG&output=embed';$('#map').append(f);lm.hidden=true});
}
