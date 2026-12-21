/* Alcanza motion layer. Safe to run on any page; skips motion when the visitor asks for reduced motion. */
(function(){
  var d=document,h=d.documentElement,RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
  var ICON='<svg viewBox="93.6 62 120 120" aria-hidden="true"><path fill="#fff" d="M209.196 176H174.278V153.909H183.038L166.585 112.182L150.132 153.909H158.891V176H123.973L166.585 68L209.196 176Z"/><path fill="#E63323" d="M98 176H113.785L157.251 68L142.103 68L98 176Z"/></svg>';

  function ready(fn){d.readyState!=='loading'?fn():d.addEventListener('DOMContentLoaded',fn)}

  /* loader */
  if(h.classList.contains('ld')){
    var L=d.createElement('div');L.id='ald';L.setAttribute('aria-hidden','true');
    L.innerHTML='<div class="in">'+ICON+'<div class="wm">ALCANZA</div><div class="bar"><i></i></div></div>';
    (d.body||h).appendChild(L);
    var t0=Date.now(),done=function(){setTimeout(function(){h.classList.add('ld-done');try{sessionStorage.setItem('alc-ld','1')}catch(e){};setTimeout(function(){L.remove()},600)},Math.max(0,(RM?0:900)-(Date.now()-t0)))};
    if(d.readyState==='complete')done();else addEventListener('load',done);
    setTimeout(function(){h.classList.add('ld-done')},3500);
  }

  ready(function(){
    /* progress bar + header shadow */
    var P=d.createElement('div');P.id='aprog';d.body.appendChild(P);
    var hd=d.querySelector('header'),tick=false;
    function onScroll(){tick=false;var m=h.scrollHeight-innerHeight;P.style.transform='scaleX('+(m>0?scrollY/m:0)+')';if(hd)hd.classList.toggle('scrolled',scrollY>8)}
    addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(onScroll)}},{passive:true});onScroll();

    /* page leave transition for links to other pages on this site */
    if(!RM)d.addEventListener('click',function(e){
      var a=e.target.closest&&e.target.closest('a[href]');if(!a||e.defaultPrevented||e.metaKey||e.ctrlKey||e.shiftKey||a.target==='_blank')return;
      var u=new URL(a.href,location.href);if(u.origin!==location.origin||(u.pathname===location.pathname)||!/\.html$|\/$/.test(u.pathname))return;
      e.preventDefault();h.classList.add('leaving');setTimeout(function(){location.href=a.href},230);setTimeout(function(){h.classList.remove('leaving')},2500);
    });
    addEventListener('pageshow',function(){h.classList.remove('leaving')});

    /* lazy images: everything below the hero loads on demand and fades in */
    d.querySelectorAll('img').forEach(function(im){
      if(im.closest('.hero,header,#ald'))return;
      if(!im.hasAttribute('loading'))im.loading='lazy';if(!im.hasAttribute('decoding'))im.decoding='async';
      if(RM||im.complete)return;im.classList.add('lz');im.addEventListener('load',function(){im.classList.add('lzd')},{once:true});im.addEventListener('error',function(){im.classList.add('lzd')},{once:true});
    });

    /* facts stagger index */
    d.querySelectorAll('.facts li').forEach(function(li,i){li.style.setProperty('--i',i)});

    /* Option B slides: move the photo into a zoomable layer */
    var slides=d.querySelectorAll('.slide');
    slides.forEach(function(s){var bg=s.style.background;if(!bg)return;var k=d.createElement('div');k.className='kbg';k.style.background=bg;s.style.background='none';s.prepend(k)});
    if(slides.length&&'IntersectionObserver' in window){
      var so=new IntersectionObserver(function(es){es.forEach(function(e){if(e.intersectionRatio>.6){e.target.classList.remove('vis');void e.target.offsetWidth;e.target.classList.add('vis')}else if(e.intersectionRatio<.1)e.target.classList.remove('vis')})},{threshold:[0,.1,.6]});
      slides.forEach(function(s){so.observe(s)});
    }

    /* live dot above the tracking heading */
    var dk=d.querySelector('#desk h2, .desk h2');
    if(dk&&!d.querySelector('.alive')){var lv=d.createElement('div');lv.className='alive';lv.textContent='Live tracking';dk.parentNode.insertBefore(lv,dk)}

    if(RM||!('IntersectionObserver' in window))return;

    /* scroll reveals */
    var groups=['.strip .wrap','.pgrid','.cards','.feat','.terms','.proc','.kfacts','.who','.doclist','.offices','.tl','.mv','.ticks','.dpoints','.counters .wrap','.more','.cinfo','footer.site .cols','#grid','.filters'];
    var singles='section h2,section .lede,section .kick,.sh .btn,.ph2,.note,.route,.kx-panel,.kx-media,.track,.panel,.mkimg,.wy,.mkband,.stackimg,.cta .wrap>*,.ptitle .wrap>*,.split>*,[data-rv]';
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var t=e.target;t.classList.add('in');io.unobserve(t);setTimeout(function(){t.classList.remove('rv','in','rv-l','rv-r','rv-z');t.style.removeProperty('--d')},1100+(parseFloat(t.style.getPropertyValue('--d'))||0)*1000)}})},{rootMargin:'0px 0px -8% 0px',threshold:.08});
    function mark(el,cls,delay){if(el.closest('.hero,#ald,.qt .info>.kick')||el.classList.contains('rv'))return;el.classList.add('rv');if(cls)el.classList.add(cls);if(delay)el.style.setProperty('--d',delay+'s');io.observe(el)}
    function scan(){
      groups.forEach(function(g){d.querySelectorAll(g).forEach(function(box){[].forEach.call(box.children,function(c,i){mark(c,box.matches('#grid,.pgrid,.offices')?'rv-z':'',Math.min(i,8)*.08)})})});
      d.querySelectorAll(singles).forEach(function(el,i){var c='';if(el.dataset&&el.dataset.rv)c='rv-'+el.dataset.rv;else if(el.parentNode&&el.parentNode.classList&&(el.parentNode.classList.contains('split')||el.parentNode.classList.contains('ab')||el.parentNode.classList.contains('why')||el.parentNode.classList.contains('kgrid')))c=el.previousElementSibling?'rv-r':'rv-l';mark(el,c,0)});
    }
    scan();setTimeout(scan,400);

    /* count-up numbers */
    function countUp(el){
      var tn=[].find.call(el.childNodes,function(n){return n.nodeType===3&&/\d/.test(n.nodeValue)});if(!tn)return;
      var m=tn.nodeValue.match(/^(\D*)(\d+)(.*)$/s);if(!m)return;var end=+m[2],t0=performance.now(),dur=1400;
      function f(t){var p=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-p,3);tn.nodeValue=m[1]+Math.round(end*e)+m[3];if(p<1)requestAnimationFrame(f)}
      tn.nodeValue=m[1]+'0'+m[3];requestAnimationFrame(f);
    }
    var co=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){countUp(e.target);co.unobserve(e.target)}})},{threshold:.6});
    setTimeout(function(){d.querySelectorAll('.ct b,[data-count]').forEach(function(b){co.observe(b)})},50);

    /* tracking steps light up in order */
    setTimeout(function(){
      var steps=d.querySelectorAll('#tsteps li');if(!steps.length)return;
      steps.forEach(function(s){s.classList.add('step')});
      var to=new IntersectionObserver(function(es){if(!es[0].isIntersecting)return;to.disconnect();
        var i=0;(function n(){if(i<steps.length){steps[i++].classList.add('lit');setTimeout(n,140)}})()},{threshold:.25});
      to.observe(d.getElementById('tsteps'));
    },100);
  });
})();
