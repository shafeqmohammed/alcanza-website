/* Alcanza site behaviour: theme, menu, hero video/slides, tabs, quote form, small motions. */
(function(){
const d=document,$=s=>d.querySelector(s),$$=s=>[...d.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
const SAVE=navigator.connection&&navigator.connection.saveData;

/* theme */
$$('.tgl').forEach(b=>b.addEventListener('click',()=>{const r=d.documentElement,cur=r.dataset.theme||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light'),n=cur==='dark'?'light':'dark';r.dataset.theme=n;try{localStorage.setItem('alc-site-theme',n)}catch(e){}}));
/* menu */
const menu=$('.menu');if(menu)menu.addEventListener('click',e=>{if(e.target.closest('.drop a'))menu.open=false});
/* year */
$$('.yr').forEach(e=>e.textContent=new Date().getFullYear());
/* back to top */
const tt=$('.totop');if(tt){addEventListener('scroll',()=>tt.classList.toggle('on',scrollY>900),{passive:true});tt.addEventListener('click',()=>scrollTo({top:0,behavior:RM?'auto':'smooth'}))}

/* split hero headlines into words */
$$('.hs h1,.hs .h1').forEach(h=>{let i=0;const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=d.createDocumentFragment();c.nodeValue.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t))f.append(t);else{const s=d.createElement('span');s.className='w';s.style.setProperty('--w',i++);s.textContent=t;f.append(s)}});c.replaceWith(f)}else if(c.nodeType===1)walk(c)})};walk(h)});

/* header sits transparent over the hero until you scroll past it */
const hdr=$('header.site');if(hdr&&$('.hero')){const hh=$('.hero');const upd=()=>hdr.classList.toggle('over',hh.getBoundingClientRect().bottom>hdr.offsetHeight+10);addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);upd()}

/* hide the header while scrolling down, bring it back on scroll up */
if(hdr){let last=scrollY,tk=0;const mn=$('.menu');
  const run=()=>{tk=0;const y=scrollY,dy=y-last;if(Math.abs(dy)<6)return;
    const hide=dy>0&&y>hdr.offsetHeight+160&&!(mn&&mn.open);hdr.classList.toggle('hide',hide);last=y};
  addEventListener('scroll',()=>{if(!tk){tk=1;requestAnimationFrame(run)}},{passive:true});
  hdr.addEventListener('focusin',()=>hdr.classList.remove('hide'));}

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
if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('go');io.unobserve(e.target)}}),{threshold:.35});$$('.route,.proc').forEach(x=>io.observe(x))}
else $$('.route,.proc').forEach(x=>x.classList.add('go'));

/* gentle parallax on marked images */
if(!RM){const px=$$('[data-px]');if(px.length){let tk=0;const run=()=>{tk=0;px.forEach(el=>{const r=el.parentElement.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;const p=(r.top+r.height/2-innerHeight/2)/innerHeight;el.style.transform=`translate3d(0,${(-p*(+el.dataset.px||40)).toFixed(1)}px,0)`})};addEventListener('scroll',()=>{if(!tk){tk=1;requestAnimationFrame(run)}},{passive:true});run()}}

/* quote form */
const f=$('#quote');
if(f){
  const msg=$('#msg');
  const syncType=()=>{const exp=$('#t-export').checked;f.querySelectorAll('.exp-only').forEach(e=>e.style.display=exp?'':'none')};
  f.addEventListener('change',e=>{if(e.target.name==='type')syncType()});
  d.addEventListener('click',e=>{const a=e.target.closest('a[data-product],a[data-type]');if(!a)return;if(a.dataset.product)$('#q-product').value=a.dataset.product;if(a.dataset.type){$(a.dataset.type==='local'?'#t-local':'#t-export').checked=true;syncType()}const qt=d.getElementById('tab-q');if(qt)qt.click()});
  const CFG={url:'https://tithqmtsyfbqjdqffzvi.supabase.co',key:'sb_publishable_xwAdXCqP2Vgznplox9yEQw_qysN7zcW'};
  const say=(t,c)=>{msg.style.color=c;msg.textContent=t};
  f.addEventListener('submit',async ev=>{
    ev.preventDefault();
    const v=Object.fromEntries(new FormData(f).entries());
    if(v.website){f.reset();say('Thank you. We will be in touch shortly.','');return}
    if(!v.name||!v.country||!v.product){say('Please fill in your name, country or city, and product.','var(--redt)');return}
    if(!v.email&&!v.phone){say('Please give an email or a phone number so we can reply.','var(--redt)');return}
    const local=v.type!=='Export';
    const row={name:v.name,company:v.company||null,country:v.country,email:v.email||null,phone:v.phone||null,product:v.product,quantity:v.quantity||null,incoterm:local?null:(v.incoterm||null),port:local?null:(v.port||null),message:('['+v.type+'] '+(v.message||'')).trim(),page:location.pathname+'#contact'};
    const b=f.querySelector('button[type=submit]');b.disabled=true;say('Sending…','');
    try{const r=await fetch(CFG.url+'/rest/v1/web_enquiries',{method:'POST',headers:{apikey:CFG.key,'Content-Type':'application/json',Prefer:'return=minimal'},body:JSON.stringify(row)});
      if(!r.ok)throw new Error(r.status);f.reset();syncType();say('Thank you. Your request has reached our trade desk and we will reply within one working day.','#1E7F4F');
    }catch(e){say('Sorry, that did not go through. Please WhatsApp us on +91 76759 91956 or email sales@alcanzaglobalexim.com.','var(--redt)')}
    b.disabled=false;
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
