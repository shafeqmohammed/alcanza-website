/* Alcanza site behaviour: theme, menu, hero video/slides, tabs, quote form, small motions. */
(function(){
const d=document,$=s=>d.querySelector(s),$$=s=>[...d.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
const SAVE=navigator.connection&&navigator.connection.saveData;

/* theme */
$$('.tgl').forEach(b=>b.addEventListener('click',()=>{const r=d.documentElement,cur=r.dataset.theme||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light'),n=cur==='dark'?'light':'dark';r.dataset.theme=n;try{localStorage.setItem('alc-site-theme',n)}catch(e){}}));
/* menu */
const menu=$('.menu');if(menu)menu.addEventListener('click',e=>{if(e.target.closest('.drop a'))setTimeout(()=>{menu.open=false},0)});
/* same-page section links (header, footer, buttons): scroll below the docked header, work in every browser */
d.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href*="#"]');if(!a||e.defaultPrevented||e.metaKey||e.ctrlKey||e.shiftKey||a.target==='_blank')return;
  const u=new URL(a.href,location.href);if(u.origin!==location.origin||u.pathname!==location.pathname||!u.hash||u.hash.length<2)return;
  let t=null;try{t=d.getElementById(decodeURIComponent(u.hash.slice(1)))}catch(_){}if(!t)return;
  e.preventDefault();const hd=$('header.site'),off=(hd?hd.getBoundingClientRect().height:0)+8;
  scrollTo({top:Math.max(0,t.getBoundingClientRect().top+scrollY-off),behavior:RM?'auto':'smooth'});
  if(location.hash!==u.hash)history.pushState(null,'',u.hash);if(menu)setTimeout(()=>{menu.open=false},0)});
/* year */
$$('.yr').forEach(e=>e.textContent=new Date().getFullYear());
/* back to top */
const tt=$('.totop');if(tt){addEventListener('scroll',()=>tt.classList.toggle('on',scrollY>900),{passive:true});tt.addEventListener('click',()=>scrollTo({top:0,behavior:RM?'auto':'smooth'}))}

/* split hero headlines into words */
$$('.hs h1,.hs .h1').forEach(h=>{let i=0;const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=d.createDocumentFragment();c.nodeValue.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t))f.append(t);else{const s=d.createElement('span');s.className='w';s.style.setProperty('--w',i++);s.textContent=t;f.append(s)}});c.replaceWith(f)}else if(c.nodeType===1)walk(c)})};walk(h)});

/* header sits transparent over the hero until you scroll past it */
const hdr=$('header.site');if(hdr&&$('.hero')){const hh=$('.hero');const upd=()=>hdr.classList.toggle('over',hh.getBoundingClientRect().bottom>hdr.offsetHeight+10);addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);upd()}

/* hero: slides synced with video clips (or photos) */
const hero=$('.hero');
if(hero){
  const sl=$$('.hs'),media=$$('.hero .media>*'),dots=$('.hdots'),num=$('.hnum');let cur=0,timer=0;
  const canVideo=!RM&&!SAVE&&!!d.createElement('video').canPlayType;
  media.forEach(m=>{if(m.tagName==='VIDEO'){if(!canVideo){const im=d.createElement('img');im.src=m.getAttribute('poster');im.alt='';im.className=m.className;m.replaceWith(im)}}});
  const M=()=>$$('.hero .media>*');
  dots.innerHTML=sl.map((_,i)=>`<button type="button" aria-label="Show banner ${i+1}"></button>`).join('');
  const db=[...dots.children];
  const go=i=>{cur=(i+sl.length)%sl.length;
    sl.forEach((s,k)=>{s.classList.toggle('on',k===cur);s.setAttribute('aria-hidden',k!==cur)});
    M().forEach((m,k)=>{const on=k===cur;m.classList.toggle('on',on);if(m.tagName==='VIDEO'){if(on){if(!m.src&&m.dataset.src)m.src=m.dataset.src;try{m.currentTime=0}catch(e){}const p=m.play();if(p)p.catch(()=>{})}else setTimeout(()=>m.pause(),1200)}});
    const dur=(+sl[cur].dataset.d||8);db.forEach((b,k)=>{b.removeAttribute('aria-current');if(k===cur){b.style.setProperty('--hd',dur+'s');void b.offsetWidth;b.setAttribute('aria-current','true')}});
    if(num)num.innerHTML=`<b>0${cur+1}</b> / 0${sl.length}`;
    clearTimeout(timer);if(!RM)timer=setTimeout(()=>go(cur+1),dur*1000);
  };
  db.forEach((b,i)=>b.addEventListener('click',()=>go(i)));
  hero.addEventListener('focusin',()=>clearTimeout(timer));
  go(0);
  /* pause videos when hero is off screen */
  if('IntersectionObserver' in window)new IntersectionObserver(es=>es.forEach(e=>{const v=M()[cur];if(v&&v.tagName==='VIDEO'){e.isIntersecting?v.play().catch(()=>{}):v.pause()}})).observe(hero);
}

/* video reel modal */
const vm=$('dialog.vm');
$$('[data-reel]').forEach(b=>b.addEventListener('click',()=>{if(!vm)return;const box=vm.querySelector('.vbox');const clips=(b.dataset.reel||'').split(',').filter(Boolean);
  if(clips.length){let i=0;box.innerHTML='<video controls autoplay muted playsinline></video>';const v=box.firstChild;const next=()=>{v.src=clips[i++%clips.length];v.play().catch(()=>{})};v.addEventListener('ended',next);next()}
  else box.innerHTML='<img src="images/hero.jpg" alt="">';
  vm.showModal()}));
if(vm){vm.querySelector('.x').addEventListener('click',()=>vm.close());vm.addEventListener('click',e=>{if(e.target===vm)vm.close()});vm.addEventListener('close',()=>{vm.querySelector('.vbox').innerHTML=''})}

/* tabs (quote / track) */
$$('[role=tablist]').forEach(tl=>{const tabs=[...tl.querySelectorAll('[role=tab]')];const sel=t=>{tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;d.getElementById(x.getAttribute('aria-controls')).hidden=!on})};
  tabs.forEach((t,i)=>{t.addEventListener('click',()=>sel(t));t.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){const n=tabs[(i+(e.key==='ArrowRight'?1:-1)+tabs.length)%tabs.length];sel(n);n.focus()}})});
  d.addEventListener('click',e=>{const a=e.target.closest('a[data-tab]');if(a){const t=d.getElementById(a.dataset.tab);if(t)sel(t)}})});

/* tracking lookup: explains where tracking lives (no fake data) */
const tf=$('#trk');if(tf)tf.addEventListener('submit',e=>{e.preventDefault();const v=(tf.querySelector('input').value||'').trim();const r=$('#trkres');
  r.innerHTML=v?`Order <b>${v.replace(/[<>&"]/g,'')}</b>: live tracking for our buyers is in the Alcanza Trade app, with every step logged with dates, photos and videos. Sign in with the email you placed the order with, or <a href="https://wa.me/917675991956?text=${encodeURIComponent('Tracking update for order '+v)}">ask us on WhatsApp</a> for an update.<br><a class="btn red" style="margin-top:14px" href="https://shafeqmohammed.github.io/Alcanza-trade-desk/" target="_blank" rel="noopener">Open Alcanza Trade ↗</a>`:'Please enter your order or PO number.'});

/* phone: collapsed long lists get a 'show all' button */
$$('[data-clip]').forEach(el=>{const b=d.createElement('button');b.type='button';b.className='mmore';b.textContent=el.dataset.more||'Show all';b.setAttribute('aria-expanded','false');
  b.addEventListener('click',()=>{const o=el.classList.toggle('open');b.setAttribute('aria-expanded',o);b.textContent=o?'Show less':(el.dataset.more||'Show all')});el.after(b)});

/* route + process line animate when seen */
if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('go');io.unobserve(e.target)}}),{threshold:.35});$$('.route,.proc,.kxr,.journey').forEach(x=>io.observe(x))}
else $$('.route,.proc,.kxr,.journey').forEach(x=>x.classList.add('go'));

/* gentle parallax on marked images */
if(!RM){const px=$$('[data-px]');if(px.length){let tk=0;const run=()=>{tk=0;px.forEach(el=>{const r=el.parentElement.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;const p=(r.top+r.height/2-innerHeight/2)/innerHeight;el.style.transform=`translate3d(0,${(-p*(+el.dataset.px||40)).toFixed(1)}px,0)`})};addEventListener('scroll',()=>{if(!tk){tk=1;requestAnimationFrame(run)}},{passive:true});run()}}

/* quote form: field checks, team email, clear confirmation */
const f=$('#quote');
if(f){
  const msg=$('#msg');
  const T0=Date.now();
  const sel=$('#q-product'),oth=f.querySelector('.other-only');
  const syncOther=()=>{const o=sel.value==='__other';oth.hidden=!o;if(!o)setErr('product_other','')};
  const setProduct=x=>{const opt=[...sel.options].find(o=>o.value===x);if(opt)sel.value=x;else{sel.value='__other';f.elements.product_other.value=x}syncOther()};
  sel.addEventListener('change',()=>{syncOther();check('product');if(sel.value==='__other')f.elements.product_other.focus()});
  const syncType=()=>{const exp=$('#t-export').checked;f.querySelectorAll('.exp-only').forEach(e=>e.style.display=exp?'':'none')};
  f.addEventListener('change',e=>{if(e.target.name==='type')syncType()});
  d.addEventListener('click',e=>{const a=e.target.closest('a[data-product],a[data-type]');if(!a)return;if(a.dataset.product)setProduct(a.dataset.product);if(a.dataset.type){$(a.dataset.type==='local'?'#t-local':'#t-export').checked=true;syncType()}const qt=d.getElementById('tab-q');if(qt)qt.click()});
  {const q=new URLSearchParams(location.search),qp=q.get('product');if(qp){setProduct(qp);const ty=q.get('type');if(ty){const r=$(ty==='local'?'#t-local':'#t-export');if(r){r.checked=true;syncType()}}const qt=d.getElementById('tab-q');if(qt)qt.click()}}
  const CFG={url:'https://tithqmtsyfbqjdqffzvi.supabase.co',key:'sb_publishable_xwAdXCqP2Vgznplox9yEQw_qysN7zcW'};
  
  const WAN='918590848025';
  const say=(t,c)=>{msg.style.color=c;msg.textContent=t};
  const RULES={
    name:v=>!v?'Please enter your name.':v.length<2?'Name looks too short.':/[0-9@<>]/.test(v)?'Please use letters only.':'',
    country:v=>!v?'Please enter your country or city.':v.length<2?'Please enter a country or city.':'',
    phone:v=>!v?'':(v.replace(/\D/g,'').length<7||v.replace(/\D/g,'').length>15||!/^\+?[0-9\s\-().]+$/.test(v))?'Enter a valid phone number with country code, e.g. +971 50 123 4567.':'',
    email:v=>!v?'':/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(v)?'':'Enter a valid email address, e.g. name@company.com.',
    product:v=>!v?'Please choose a product.':'',
    product_other:v=>sel.value==='__other'&&v.length<2?'Please tell us which product you need.':'',
    quantity:v=>v&&v.length>80?'Please keep the quantity short.':'',
    port:v=>v&&v.length>120?'Please keep the port name short.':'',
    message:v=>v&&v.length>3900?'Please shorten your message.':''
  };
  const fieldOf=n=>f.elements[n];
  const setErr=(n,t)=>{const el=fieldOf(n);if(!el)return;const lab=el.closest('.f');let e=lab.querySelector('.fe');if(!e){e=d.createElement('small');e.className='fe';e.id='fe-'+n;lab.appendChild(e)}e.textContent=t;lab.classList.toggle('bad',!!t);lab.classList.toggle('ok',!t&&!!el.value.trim());el.setAttribute('aria-invalid',t?'true':'false');if(t)el.setAttribute('aria-describedby',e.id);else el.removeAttribute('aria-describedby')};
  const check=n=>{const el=fieldOf(n);if(!el||!RULES[n])return '';const t=RULES[n](el.value.trim());setErr(n,t);return t};
  const contactCheck=()=>{const e=fieldOf('email').value.trim(),p=fieldOf('phone').value.trim();if(!e&&!p){setErr('phone','Give a phone number or an email so we can reply.');return false}return true};
  Object.keys(RULES).forEach(n=>{const el=fieldOf(n);if(!el)return;el.addEventListener('blur',ev=>{if(ev.relatedTarget&&ev.relatedTarget.type==='submit')return;if(el.value.trim()||el.closest('.f').classList.contains('bad'))check(n)});el.addEventListener('input',()=>{if(el.closest('.f').classList.contains('bad'))check(n)})});
  const done=$('#qdone');
  const showDone=v=>{const first=(v.name||'').split(' ')[0];
    done.querySelector('.qd-name').textContent=first?`Thank you, ${first}.`:'Thank you.';
    done.querySelector('.qd-mail').textContent=v.email?`A confirmation email is on its way to ${v.email}.`:'';
    const sm=done.querySelector('.qd-sum');sm.innerHTML='';[['Product',v.product],['Quantity',v.quantity],['Reply to',v.email||v.phone]].forEach(([k,x])=>{if(!x)return;const r=d.createElement('div');const a=d.createElement('span');a.textContent=k;const b=d.createElement('b');b.textContent=x;r.append(a,b);sm.appendChild(r)});
    done.querySelector('.qd-wa').href=`https://wa.me/${WAN}?text=${encodeURIComponent(`Hello Alcanza Global Exim, I just sent an enquiry through your website. My name is ${v.name}.`)}`;
    f.hidden=true;done.hidden=false;done.focus();done.scrollIntoView({behavior:RM?'auto':'smooth',block:'center'})};
  done&&done.querySelector('.qd-again').addEventListener('click',()=>{done.hidden=true;f.hidden=false;f.querySelectorAll('.f').forEach(l=>l.classList.remove('ok','bad'));fieldOf('name').focus()});
  f.addEventListener('submit',async ev=>{
    ev.preventDefault();say('','');
    const v=Object.fromEntries(new FormData(f).entries());Object.keys(v).forEach(k=>{if(typeof v[k]==='string')v[k]=v[k].trim()});
    if(v.website){f.reset();return}
    if(v.product==='__other')v.product=v.product_other||'';delete v.product_other;
    const bad=Object.keys(RULES).filter(n=>check(n));
    if(!contactCheck()&&!bad.includes('phone'))bad.push('phone');
    if(bad.length){say(bad.length===1?'Please fix the highlighted field.':`Please fix the ${bad.length} highlighted fields.`,'var(--redt)');fieldOf(bad[0]).focus();return}
    const local=v.type!=='Export';
    const row={name:v.name,company:v.company||null,country:v.country,email:v.email||null,phone:v.phone||null,product:v.product,quantity:v.quantity||null,incoterm:local?null:(v.incoterm||null),port:local?null:(v.port||null),message:('['+v.type+'] '+(v.message||'')).trim(),page:location.pathname+'#contact'};
    const b=f.querySelector('button[type=submit]');b.disabled=true;b.classList.add('busy');say('Sending your request…','');
    const mail={_subject:`New ${local?'Kerala supply':'export'} enquiry: ${v.product} from ${v.name}`,_template:'table',_captcha:'false',Type:v.type,Name:v.name,Company:v.company||'',Country_or_city:v.country,Phone:v.phone||'',Email:v.email||'',Product:v.product,Quantity:v.quantity||'',Delivery_terms:local?'':(v.incoterm||''),Destination_port:local?'':(v.port||''),Requirements:v.message||''};
    if(v.email){mail._replyto=v.email;mail.email=v.email;mail._autoresponse=`Dear ${v.name},

Thank you for contacting Alcanza Global Exim. We have received your request and one of our representatives will contact you shortly, within one working day, with a price, terms and lead time.

Your request
Product: ${v.product}${v.quantity?`
Quantity: ${v.quantity}`:''}
Type: ${local?'Supply in Kerala':'Export'}${v.country?`
Country or city: ${v.country}`:''}

If you need us sooner, message us on WhatsApp: +91 85908 48025 (https://wa.me/918590848025).

Warm regards,
Alcanza Global Exim LLP
Dubai, UAE · Thiruvananthapuram, Kerala, India
sales@alcanzaglobalexim.com · https://alcanzaglobalexim.com`}
    const tmo=(p,ms)=>Promise.race([p,new Promise((_,j)=>setTimeout(()=>j(new Error('timeout')),ms))]);
    mail._cc=['shafeq.m','abhimanyu.a','joel.rk','praveen.s','ciril.j','paul.pj'].map(x=>x+'@alcanzaglobalexim.com').join(',');
    const viaForm=()=>fetch('https://formsubmit.co/ajax/0b531e25b4a49088e78e60b6a3c19e7a',{method:'POST',keepalive:true,headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(mail)}).then(r=>{if(!r.ok)throw new Error(r.status)});
    const direct=()=>fetch(CFG.url+'/rest/v1/web_enquiries',{method:'POST',headers:{apikey:CFG.key,'Content-Type':'application/json',Prefer:'return=minimal'},body:JSON.stringify(row)}).then(r=>{if(!r.ok)throw new Error(r.status)});
    let ok=false;
    try{
      const r=await tmo(fetch(CFG.url+'/functions/v1/website-enquiry',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({...v,elapsed:Date.now()-T0,page:location.pathname+'#contact'})}),9000);
      const j=await r.json().catch(()=>({}));
      if(r.status===429||r.status===422||r.status===403){b.disabled=false;b.classList.remove('busy');say(r.status===429?'Too many requests from this connection. Please wait a few minutes, or WhatsApp us on +91 85908 48025.':'Please check your details and try again.','var(--redt)');return}
      ok=!!(j.saved||j.emailed);
      if(ok&&!j.emailed)viaForm().catch(()=>{}); /* branded sender not connected yet: fall back */
      if(!ok)throw new Error('fn');
    }catch(e){
      const sent=viaForm();sent.catch(()=>{});
      try{await tmo(direct(),8000);ok=true}catch(e2){try{await tmo(sent,10000);ok=true}catch(e3){}}
    }
    b.disabled=false;b.classList.remove('busy');
    if(ok){say('','');f.reset();syncType();f.querySelectorAll('.f').forEach(l=>l.classList.remove('ok','bad'));syncOther();showDone(v)}
    else say('Sorry, that did not go through. Please WhatsApp us on +91 85908 48025 or email sales@alcanzaglobalexim.com.','var(--redt)');
  });
  syncType();
}

/* gallery */
const figs=$$('.gi'),lb=$('dialog.lb');
if(figs.length&&lb){let cur=0;const vis=()=>figs.filter(f=>!f.hidden);
  const show=i=>{const v=vis();cur=(i+v.length)%v.length;const im=v[cur].querySelector('img');$('#lbimg').src=im.src;$('#lbimg').alt=im.alt;$('#lbcap').textContent=im.alt};
  $$('.filters button').forEach(b=>b.addEventListener('click',()=>{$$('.filters button').forEach(x=>x.setAttribute('aria-pressed',x===b));const k=b.dataset.f;figs.forEach(g=>{g.hidden=!(k==='all'||g.dataset.c===k);if(!g.hidden&&!RM){g.classList.remove('in');void g.offsetWidth;g.classList.add('in')}})}));
  figs.forEach(g=>g.querySelector('button').addEventListener('click',()=>{show(vis().indexOf(g));lb.showModal()}));
  $('#lbp').addEventListener('click',()=>show(cur-1));$('#lbn').addEventListener('click',()=>show(cur+1));$('#lbc').addEventListener('click',()=>lb.close());
  lb.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')show(cur-1);if(e.key==='ArrowRight')show(cur+1)});
  lb.addEventListener('click',e=>{if(e.target===lb)lb.close()});
}
})();
/* header: hides while scrolling down, returns on scroll up or when scrolling stops */
(()=>{const hd=document.querySelector('header.site');if(!hd)return;let last=scrollY,idle=0,tick=false;
  const show=()=>hd.classList.remove('hide');
  const run=()=>{tick=false;const y=scrollY,dy=y-last;last=y;const busy=hd.contains(document.activeElement)||document.querySelector('.menu[open]');
    if(y<120||busy||dy<-4)show();else if(dy>4)hd.classList.add('hide');
    clearTimeout(idle);idle=setTimeout(show,250)};
  addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(run)}},{passive:true})})();
/* product page: tap a thumbnail to show it large */
(()=>{const m=document.querySelector('.pd-main');if(!m)return;document.querySelectorAll('.pd-thumbs img').forEach(t=>t.addEventListener('click',()=>{const s=m.src,a=m.alt;m.src=t.src;m.alt=t.alt;t.src=s;t.alt=a}))})();
/* Trade app showcase tabs */
(()=>{const tabs=document.querySelectorAll('.appx-tabs button');if(!tabs.length)return;const imgs=document.querySelectorAll('.appx-shots img');
  tabs.forEach(t=>t.addEventListener('click',()=>{tabs.forEach(x=>x.setAttribute('aria-selected',x===t));imgs.forEach(i=>i.hidden=i.dataset.shot!==t.dataset.shot)}))})();
/* Trade app showcase: light / dark screens */
(()=>{const sec=document.querySelector('.appx');if(!sec)return;const bs=sec.querySelectorAll('.appx-mode button');
  bs.forEach(b=>b.addEventListener('click',()=>{const m=b.dataset.mode;bs.forEach(x=>x.setAttribute('aria-pressed',x===b));sec.classList.toggle('dark-on',!!m);
    sec.querySelectorAll('img[src*="images/app/"]').forEach(i=>{i.src=i.getAttribute('src').replace(/(-dark)?\.jpg$/,m+'.jpg')})}))})();
