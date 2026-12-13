import re, sys
idx = open(sys.argv[1]).read()
out = sys.argv[2]
head = idx[:idx.index('</style>')]
chrome_top = idx[idx.index('<div class="top">'):idx.index('</header>') + 9]
foot = idx[idx.index('<footer'):]
foot = foot[:foot.index('<script>')]

def page(title, desc, search, css, body, js=''):
    h = head
    h = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', h)
    h = re.sub(r'<meta name="claude:search" content="[^"]*">', f'<meta name="claude:search" content="{search}">', h)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', h)
    h = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', h)
    return (h + css + '\n</style>\n<script>try{const m=localStorage.getItem("alc-site-theme");if(m)document.documentElement.dataset.theme=m}catch(e){}</script>\n<script>try{if(!sessionStorage.getItem(\"alc-ld\"))document.documentElement.classList.add(\"ld\")}catch(e){}</script>\n<link rel=\"stylesheet\" href=\"assets/motion.css\">\n<script src=\"assets/motion.js\" defer></script>\n</head>\n<body>\n' + chrome_top + '\n<main>\n' + body + '\n</main>\n' + foot +
            '<script>\n{\nconst $=s=>document.querySelector(s);\n$("#yr").textContent=new Date().getFullYear();\n'
            'document.querySelectorAll(".tgl").forEach(b=>b.addEventListener("click",()=>{const r=document.documentElement,cur=r.dataset.theme||(matchMedia("(prefers-color-scheme:dark)").matches?"dark":"light"),n=cur==="dark"?"light":"dark";r.dataset.theme=n;try{localStorage.setItem("alc-site-theme",n)}catch(e){}}));\n'
            'document.querySelectorAll(".drop a").forEach(a=>a.addEventListener("click",()=>{document.querySelector(".menu").open=false}));\n'
            + js + '\n}\n</script>\n</body>\n</html>\n')

PCSS = '''
.ptitle{position:relative;isolation:isolate;color:#fff;padding:clamp(56px,8vw,120px) max(5vw,16px) clamp(40px,5vw,72px);overflow:hidden;background:#14171F}
.ptitle img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2}
.ptitle::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(14,16,22,.9),rgba(14,16,22,.55))}
.ptitle h1{color:#fff;margin-bottom:12px}
.crumb{font-size:15px;color:#C9CCD4}.crumb a{color:#fff}
.ptitle .lede{color:#D5D7DE}
.split{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,72px);align-items:center}
.split.rev>:first-child{order:2}
.ph2{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:16px;display:block;background:#2A2E39}
.kick{display:block;font:700 15px Montserrat,sans-serif;color:var(--redt);margin-bottom:10px}
.cards{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;margin-top:36px}
.cd{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:24px}
.cd h3{font-size:18px}.cd p{color:var(--mute);font-size:15px;margin:0}
.offices{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin-top:32px}
.off{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden}
.off img{width:100%;aspect-ratio:16/8;object-fit:cover;display:block;background:#2A2E39}
.off div{padding:22px}
.off small{color:var(--redt);font-weight:700;font-size:14px}
.off p{color:var(--mute);margin:6px 0 0;font-size:15px}
.redband{background:var(--red);color:#fff}
.redband .wrap{display:flex;flex-wrap:wrap;gap:20px 40px;align-items:center;justify-content:space-between}
.redband h2{color:#fff;margin:0;max-width:22ch}
.redband .btn{background:#fff;color:#14171F}
.alt{background:var(--card);border-block:1px solid var(--line)}
@media (max-width:960px){.cards{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:760px){.split{grid-template-columns:1fr}.split.rev>:first-child{order:0}.offices{grid-template-columns:1fr}}
@media (max-width:520px){.cards{grid-template-columns:1fr}}
'''

about = page(
 'About Alcanza Global Exim',
 'About Alcanza Global Exim LLP: an export and import company with offices in Dubai and Thiruvananthapuram, Kerala, trading Indian spices and coconut.',
 'About page for an Indian spice and coconut export and import company with offices in Dubai and Kerala. Photo title band, who we are, mission and vision with photos, what we do cards, two office cards and a red call-to-action band. Similar to a trading company About us page.',
 PCSS,
 '''<section class="ptitle">
  <img src="images/port.jpg" alt="" fetchpriority="high">
  <div class="wrap"><p class="crumb"><a href="./">Home</a> / About</p><h1>About Alcanza Global Exim</h1><p class="lede">An export and import house connecting India's growers with buyers in the Gulf and beyond.</p></div>
</section>

<section class="band"><div class="wrap split">
  <div>
    <span class="kick">Who we are</span>
    <h2>Rooted in Kerala, trading from Dubai</h2>
    <p class="lede">Alcanza Global Exim LLP is an India-registered export and import company. Our India office in Thiruvananthapuram works with farmers, aggregators and processors across Kerala and South India. Our Dubai office looks after buyers in the UAE and the wider Gulf, and runs our new local distribution.</p>
    <p class="lede">We trade a focused range: dried red chilli, black pepper, coconut and related spices and coconut products. Each one is bought by grade and checked against a sample before it ships.</p>
    <a class="btn red" href="./#contact">Talk to us</a>
  </div>
  <img loading="lazy" decoding="async" class="ph2" src="images/spices.jpg" alt="Open sacks of spices in a market">
</div></section>

<section class="band alt"><div class="wrap split rev">
  <div>
    <span class="kick">Our mission</span>
    <h2>Fair, reliable trade from the farm gate</h2>
    <p class="lede">To give growers and suppliers a dependable route to international buyers, and to give buyers consistent product, clear terms and documents they can rely on.</p>
  </div>
  <img loading="lazy" decoding="async" class="ph2" src="images/coconut-farm.jpg" alt="Coconut palms on a farm">
</div></section>

<section class="band"><div class="wrap split">
  <div>
    <span class="kick">Our vision</span>
    <h2>A name buyers trust for Indian produce</h2>
    <p class="lede">To grow Alcanza into a trusted trading partner across the Gulf and Asia, known for transparency: every order tracked from day 1 until it reaches the customer's hands.</p>
  </div>
  <img loading="lazy" decoding="async" class="ph2" src="images/ship-sea.jpg" alt="Cargo ship at sea">
</div></section>

<section class="band alt"><div class="wrap">
  <span class="kick">What we do</span>
  <h2>Export, import and local supply</h2>
  <div class="cards">
    <div class="cd"><h3>Export from India</h3><p>Container loads of chilli, pepper and coconut on FOB, CFR or CIF terms, with full export documents.</p></div>
    <div class="cd"><h3>Import into the UAE</h3><p>We bring graded Indian produce into the UAE and clear it through customs for our own distribution and for trade buyers.</p></div>
    <div class="cd"><h3>Local distribution</h3><p>Retail packs and trade sacks for shops, restaurants and caterers, delivered on weekly runs.</p></div>
    <div class="cd"><h3>Order tracking</h3><p>Every shipment is tracked in 19 steps in our Alcanza Trade app, with photos and videos at each stage. <a href="./#desk">See how</a></p></div>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <span class="kick">Our offices</span>
  <h2>Two offices, one team</h2>
  <div class="offices">
    <div class="off"><img loading="lazy" decoding="async" src="images/dubai-creek.jpg" alt="Dhows moored on Dubai Creek"><div><small>United Arab Emirates</small><h3>Dubai</h3><p>Buyer relations, imports into the UAE and local distribution.</p></div></div>
    <div class="off"><img loading="lazy" decoding="async" src="images/coconut-farm.jpg" alt="Coconut palms beside a green field"><div><small>India</small><h3>Thiruvananthapuram (Trivandrum), Kerala</h3><p>Sourcing, supplier network, quality checks and export documentation.</p></div></div>
  </div>
  <p class="lede" style="margin-top:24px">Email <a href="mailto:sales@alcanzaglobalexim.com">sales@alcanzaglobalexim.com</a> or WhatsApp <a href="https://wa.me/917675991956">+91 76759 91956</a>.</p>
</div></section>

<section class="band redband"><div class="wrap">
  <h2>Clear terms, checked product and every order tracked</h2>
  <a class="btn" href="./#contact">Request a quote</a>
</div></section>''')

G = [
 ('hero','Container ship and cranes at the port','export'),('export','Container vessel at the terminal','export'),('port','Loading under the gantry cranes','export'),
 ('containers','Shipping containers ready for export','export'),('ship-sea','Cargo ship at sea','export'),('container-yard','Container terminal and gantry cranes','export'),
 ('dubai-creek','Dubai Creek, where trade has run for generations','import'),('dubai-dhow','Traditional dhow at a Dubai pier','import'),('truck-road','Trucking from port to warehouse','import'),
 ('warehouse','Warehouse racking and pallets','local'),('forklift-warehouse','Pallets moving through the warehouse','local'),('van-loading','Loading cartons for local delivery','local'),
 ('chilli','Dried red chillies','origin'),('chilli-drying','Chillies drying in the sun','origin'),('chilli-plant','Red chillies on the plant','origin'),('pepper','Whole black peppercorns','origin'),
 ('coconut','Husked coconuts','origin'),('coconuts-brown','Husked coconut halves on coir fibre','origin'),('coconut-farm','Coconut palms in Kerala country','origin'),('spices','Spices at market','origin'),
]
CAT = {'export':'Export shipments','import':'Import and UAE','local':'Warehouse and local supply','origin':'Origin and products'}
GCSS = PCSS + '''
.filters{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:28px}
.filters button{min-height:44px;padding:0 18px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);font:600 15px Inter,sans-serif;cursor:pointer}
.filters button[aria-pressed=true]{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.gi{margin:0;position:relative;border-radius:14px;overflow:hidden;background:#2A2E39;cursor:zoom-in}
.gi button{all:unset;display:block;width:100%;cursor:zoom-in}
.gi button:focus-visible{outline:3px solid var(--bright);outline-offset:-3px}
.gi img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block;transition:transform .4s}
.gi:hover img{transform:scale(1.04)}
.gi figcaption{position:absolute;left:0;right:0;bottom:0;padding:28px 16px 14px;background:linear-gradient(180deg,transparent,rgba(5,8,20,.85));color:#fff;font-size:15px;font-weight:600}
.gi figcaption small{display:block;color:#FF8A70;font-size:13px;font-weight:700}
.gi[hidden]{display:none}
dialog{border:0;padding:0;background:transparent;max-width:min(1200px,94vw);max-height:92vh}
dialog::backdrop{background:rgba(5,8,20,.9)}
dialog img{max-width:100%;max-height:80vh;display:block;border-radius:10px;margin:0 auto}
dialog p{color:#fff;text-align:center;margin:12px 0 0;font-weight:600}
.lbx{display:flex;justify-content:center;gap:10px;margin-top:12px}
.lbx button{min-height:44px;min-width:44px;padding:0 16px;border-radius:999px;border:1px solid rgba(255,255,255,.5);background:transparent;color:#fff;font:600 15px Inter,sans-serif;cursor:pointer}
@media (max-width:900px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:520px){.grid{grid-template-columns:1fr}}
'''
items = ''.join(f'<figure class="gi" data-c="{c}"><button type="button" data-i="{n}"><img src="images/{f}.jpg" alt="{cap}" loading="lazy"><figcaption><small>{CAT[c]}</small>{cap}</figcaption></button></figure>' for n,(f,cap,c) in enumerate(G))
gallery = page(
 'Shipment gallery · Alcanza Global Exim',
 'Photo gallery of export and import shipments, warehouse and local supply, and the spices and coconut Alcanza Global Exim trades.',
 'Photo gallery page for an export and import company: filter buttons for export shipments, import and UAE, warehouse and local supply, and origin and products, a grid of photos with captions, and a full-size photo viewer. Like a company gallery or portfolio page.',
 GCSS,
 f'''<section class="ptitle">
  <img src="images/containers.jpg" alt="" fetchpriority="high">
  <div class="wrap"><p class="crumb"><a href="./">Home</a> / Gallery</p><h1>Export and import shipments</h1><p class="lede">From the farms of Kerala and Andhra Pradesh to the port, and from the port to our buyers' warehouses.</p></div>
</section>
<section class="band"><div class="wrap">
  <div class="filters" role="group" aria-label="Filter photos">
    <button type="button" data-f="all" aria-pressed="true">All</button>
    {''.join(f'<button type="button" data-f="{k}" aria-pressed="false">{v}</button>' for k,v in CAT.items())}
  </div>
  <div class="grid" id="grid">{items}</div>
  <p class="note" style="margin-top:20px;color:var(--mute);font-size:14px">Representative photos from Unsplash. Photos of our own shipments will be added as each order ships, and every one is also logged in our Alcanza Trade tracking app.</p>
</div></section>
<section class="band redband"><div class="wrap">
  <h2>Want to see your order at every step?</h2>
  <a class="btn" href="./#desk">How we track orders</a>
</div></section>
<dialog id="lb" aria-label="Photo viewer"><img loading="lazy" decoding="async" id="lbimg" alt=""><p id="lbcap"></p><div class="lbx"><button type="button" id="lbp" aria-label="Previous photo">←</button><button type="button" id="lbc">Close</button><button type="button" id="lbn" aria-label="Next photo">→</button></div></dialog>''',
 '''const figs=[...document.querySelectorAll('.gi')],lb=$('#lb');let cur=0;
const vis=()=>figs.filter(f=>!f.hidden);
const show=i=>{const v=vis();cur=(i+v.length)%v.length;const im=v[cur].querySelector('img');$('#lbimg').src=im.src;$('#lbimg').alt=im.alt;$('#lbcap').textContent=im.alt;};
document.querySelectorAll('.filters button').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('.filters button').forEach(x=>x.setAttribute('aria-pressed',x===b));const f=b.dataset.f;figs.forEach(g=>g.hidden=!(f==='all'||g.dataset.c===f))}));
figs.forEach(g=>g.querySelector('button').addEventListener('click',()=>{show(vis().indexOf(g));if(lb.showModal)lb.showModal();}));
$('#lbp').addEventListener('click',()=>show(cur-1));$('#lbn').addEventListener('click',()=>show(cur+1));$('#lbc').addEventListener('click',()=>lb.close());
lb.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')show(cur-1);if(e.key==='ArrowRight')show(cur+1)});
lb.addEventListener('click',e=>{if(e.target===lb)lb.close()});''')
d = out
open(d + '/about.html', 'w').write(about)
open(d + '/gallery.html', 'w').write(gallery)
print('ok', len(about), len(gallery))
