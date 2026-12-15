#!/usr/bin/env python3
"""Build the combined Alcanza website: index.html, about.html, gallery.html.
Run from the repo root:  python3 -I source/site.py
Shared styles: assets/site.css, assets/motion.css. Shared scripts: assets/site.js, assets/motion.js."""
import os, urllib.parse, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = lambda p: open(os.path.join(ROOT, p)).read()
LOGO = R('source/logo.svg').replace('fill="#14171f"', 'fill="currentColor"').replace('width="456" height="124"', 'width="456" height="124" aria-hidden="true"')
ICON = urllib.parse.quote(R('source/icon.svg'))
TRADE = 'https://shafeqmohammed.github.io/Alcanza-trade-desk/'
WA = 'https://wa.me/917675991956'
VID = lambda n: os.path.exists(os.path.join(ROOT, f'video/{n}.mp4'))
HAS_VIDEO = VID('hero-port')

I = {  # stroke icons, 24x24
 'ship': '<path d="M3 17l2 4h14l2-4H3Z"/><path d="M5 16V9h14v7"/><path d="M9 9V5h6v4"/>',
 'import': '<path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M4 21h16"/>',
 'van': '<path d="M2 7h11v9H2z"/><path d="M13 10h4l4 3v3h-8"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
 'track': '<circle cx="12" cy="10" r="3"/><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11Z"/>',
 'leaf': '<path d="M12 21c0-6 2-10 8-12-1 6-4 9-8 12Zm0 0c0-5-2-8-7-9 1 5 3 7 7 9Z"/>',
 'check': '<path d="M9 12l2 2 4-4"/><circle cx="12" cy="12" r="9"/>',
 'doc': '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
 'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4-6 8-6s7 2 8 6"/>',
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2Z"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 'pin': '<circle cx="12" cy="10" r="3"/><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11Z"/>',
 'box': '<path d="M3 7l9-4 9 4-9 4-9-4Z"/><path d="M3 7v10l9 4 9-4V7"/><path d="M12 11v10"/>',
}
ico = lambda k, c='': f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{" class=%s" % chr(34)+c+chr(34) if c else ""}>{I[k]}</svg>'
WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.3-.4.8-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.4.8 3.2.6a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.2-.2-.4-.3Z"/></svg>'

NAV = [('./', 'Home', 'home'), ('./#services', 'Services', ''), ('./#products', 'Products', ''), ('./#kerala', 'Kerala supply', ''), ('./#tracking', 'Tracking', ''), ('about.html', 'About', 'about'), ('gallery.html', 'Gallery', 'gallery'), ('./#contact', 'Contact', '')]


def page(slug, title, desc, body):
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if k == slug else ""}>{t}</a>' for h, t, k in NAV)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="images/hero.jpg">
<meta name="theme-color" content="#14171F">
<link rel="icon" href="data:image/svg+xml,{ICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Montserrat:wght@600;700;800&display=swap" rel="stylesheet">
<script>try{{const m=localStorage.getItem("alc-site-theme");if(m)document.documentElement.dataset.theme=m;if(!sessionStorage.getItem('alc-ld'))document.documentElement.classList.add('ld')}}catch(e){{}}</script>
<link rel="stylesheet" href="assets/site.css">
<link rel="stylesheet" href="assets/motion.css">
<script src="assets/site.js" defer></script>
<script src="assets/motion.js" defer></script>
</head>
<body{" class=has-hero" if slug == "home" else ""}>
<div class="top"><div class="wrap">
  <a href="mailto:sales@alcanzaglobalexim.com">sales@alcanzaglobalexim.com</a>
  <a class="hide-s" href="{WA}">WhatsApp +91 76759 91956</a>
  <span class="hide-s">Dubai, UAE · Thiruvananthapuram, Kerala</span>
  <a class="login sp" href="{TRADE}" target="_blank" rel="noopener">Partner &amp; team login <span>↗</span></a>
</div></div>
<header class="site{" over" if slug == "home" else ""}"><div class="wrap">
  <a class="logo" href="./" aria-label="Alcanza Global Exim, home">{LOGO}</a>
  <nav class="main" aria-label="Main">{nav}</nav>
  <a class="call" href="{WA}"><i>{ico('phone')}</i><span><small>Call or WhatsApp</small><b>+91 76759 91956</b></span></a>
  <button class="tgl" type="button" aria-label="Switch light or dark mode" title="Light or dark mode"><svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 13A9 9 0 1 1 11 3a7 7 0 0 0 10 10Z"/></svg><svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>
  <a class="btn red hq" href="./#contact">Get a quote <span class="ar">→</span></a>
  <details class="menu"><summary aria-label="Menu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h10"/></svg></summary>
    <div class="drop">{nav}<a href="{TRADE}" target="_blank" rel="noopener">Partner &amp; team login ↗</a><a class="btn red" href="./#contact">Get a quote</a></div>
  </details>
</div></header>
<main id="top">
{body}
</main>
<footer class="site">
  <div class="wrap cols">
    <div><a class="logo" href="./" aria-label="Alcanza Global Exim, home">{LOGO}</a>
      <p>Export of Indian spices and coconut to the Gulf and Asia, imports into the UAE, and wholesale distribution across Kerala. Every order tracked in our Alcanza Trade app.</p></div>
    <div><h4>Company</h4><ul><li><a href="about.html">About us</a></li><li><a href="gallery.html">Shipment gallery</a></li><li><a href="./#process">How we work</a></li><li><a href="./#registrations">Registrations</a></li></ul></div>
    <div><h4>Services</h4><ul><li><a href="./#services">Export from India</a></li><li><a href="./#services">Import into the UAE</a></li><li><a href="./#kerala">Kerala distribution</a></li><li><a href="./#packaging">Food packaging</a></li><li><a href="./#tracking">Order tracking</a></li></ul></div>
    <div><h4>Contact</h4><ul><li><a href="mailto:sales@alcanzaglobalexim.com">sales@alcanzaglobalexim.com</a></li><li><a href="{WA}">WhatsApp +91 76759 91956</a></li><li>Dubai, United Arab Emirates</li><li>Thiruvananthapuram, Kerala, India</li><li><a href="{TRADE}" target="_blank" rel="noopener">Trade Desk login ↗</a></li></ul></div>
  </div>
  <div class="wrap legal"><span>© <span class="yr">2026</span> Alcanza Global Exim LLP</span><span>Photos: Unsplash and Pexels · Video: Pexels (representative)</span></div>
</footer>
<button class="totop" type="button" aria-label="Back to top">↑</button>
<a class="wa" href="{WA}?text=Hello%20Alcanza%2C%20I%27d%20like%20a%20quote%20for%20" aria-label="Chat on WhatsApp">{WA_SVG}<span>WhatsApp us</span></a>
</body>
</html>
'''


def marquee(words, cls=''):
    s = ''.join(f'<span>{w}</span>' for w in words)
    return f'<div class="marq {cls}" aria-hidden="true"><div class="tr">{s}{s}</div></div>'


# ---------------- data ----------------
P = [
 ('Dried red chilli', 'Teja S17, 334 and Byadgi', '0904 21', 'Guntur, Andhra Pradesh · Byadgi, Karnataka', 'Loose-packed, pressed bales or bags to your spec', 'b-chilli', 'A pile of dried red chillies'),
 ('Black pepper', 'Whole, graded by density', '0904 11', 'Kerala and Karnataka', 'Bags to your spec, e.g. 25 kg or 50 kg', 'b-pepper', 'Whole black peppercorns'),
 ('Coconut', 'Semi-husked, mature', '0801 19', 'Kerala, Karnataka and Tamil Nadu', 'Mesh bags, by the container', 'b-coconut-shells', 'Husked coconuts with coir'),
 ('Cashew kernels', 'W180, W240, W320, W450 and splits', '0801 32', 'Kollam, Kerala, the home of Indian cashew processing', 'Vacuum-packed tins or pouches, 2 × 10 kg cartons', 'cashew', 'Whole white cashew kernels'),
 ('Onion', 'Red onion, 40–60 mm and above', '0703 10', 'Nashik, Maharashtra and Karnataka', 'Mesh bags of 10, 25 or 50 kg, by the container', 'onion', 'A pile of red onions'),
]
MORE = ['Cardamom', 'Turmeric', 'Desiccated coconut', 'Coconut oil', 'Coir products', 'Fresh fruit and vegetables']
TS = [('Order and payment', ['Order confirmed (PO signed)', 'Payment terms accepted', 'Advance received or LC opened']),
      ('Procurement and packing', ['Goods bought from supplier', 'Quality check and lab report', 'Packed and labelled']),
      ('Origin and export', ['Container booked', 'Goods loaded into container and sealed', 'Container reached the port', 'Export customs cleared', 'Loaded on vessel, sailed']),
      ('Documents and payment', ['Documents sent', 'Balance payment received', 'Bill of lading released to you']),
      ('Destination and delivery', ['Arrived at destination port', 'Import customs cleared', 'Out for delivery', 'Delivered to you', 'You accept the goods'])]
STEPS = [('Enquiry', 'You share product, grade, quantity and port.'), ('Sample', 'We send specs and a pre-shipment sample.'), ('Quote', 'Price on FOB, CFR or CIF with lead time.'), ('Contract', 'Proforma, purchase order and advance.'), ('Shipment', 'Inspection, stuffing and booking.'), ('Delivery', 'Documents, tracking and arrival.')]
REGS = ['Importer Exporter Code (IEC)', 'GST registration', 'Spices Board registration (CRES)', 'Coconut Development Board (RCMC)', 'FSSAI licence']
DOCS = ['Commercial invoice and packing list', 'Bill of lading', 'Certificate of origin', 'Phytosanitary certificate', 'Lab report: moisture, aflatoxin, pesticide residues', 'Fumigation certificate where required']
MK = [('UAE', 'First shipments, January 2027'), ('Oman', 'Next after the UAE'), ('Qatar', 'Next after the UAE'), ('Malaysia', 'Dried red chilli buyers')]
# Kerala distribution: SAMPLE data, to be confirmed
KROUTE = [('Thiruvananthapuram', 'Hub and warehouse · twice a week', True), ('Kollam', 'Weekly run'), ('Alappuzha', 'Weekly run'), ('Kochi (Ernakulam)', 'Weekly run'), ('Thrissur', 'Fortnightly, from launch'), ('Kozhikode', 'Planned next')]
KFACTS = [('South and central Kerala', 'Delivery areas at launch'), ('Weekly runs', 'Next-day delivery in Thiruvananthapuram'), ('₹5,000', 'Minimum order value'), ('UPI or bank transfer', '15-day credit for approved accounts')]
KWHO = ['Supermarkets', 'Kirana and provision stores', 'Hotels and restaurants', 'Cloud kitchens', 'Bakeries', 'Caterers', 'Food manufacturers']
KR = [('Dried red chilli, whole', 'Teja S17, stemless', '1 kg, 5 kg, 25 kg', '5 kg'), ('Kashmiri chilli powder', 'Colour grade', '100 g, 250 g, 1 kg', '5 kg'), ('Black pepper, whole', '550 g/l', '100 g, 500 g, 1 kg, 25 kg', '5 kg'), ('Turmeric powder', 'Curcumin 3% or more', '100 g, 250 g, 1 kg, 10 kg', '10 kg'), ('Coriander powder', 'Machine cleaned', '250 g, 1 kg, 10 kg', '10 kg'), ('Desiccated coconut', 'Fine, high fat', '500 g, 1 kg, 25 kg', '10 kg'), ('Cashew kernels', 'W320 and W240', '250 g, 500 g, 1 kg, 10 kg tin', '5 kg'), ('Onion', 'Red, medium', '5 kg, 10 kg, 25 kg bags', '50 kg'), ('Coconut oil', 'Cold-pressed', '500 ml, 1 l, 5 l, 15 kg tin', '20 l'), ('Food containers', 'RO16 to RE38, plastic, aluminium or paper', 'Cartons', '1 carton')]
WHY = [('check', 'Sample first', 'You see and test the product before you commit to a container.'), ('doc', 'Documents that clear', 'Phytosanitary certificate, certificate of origin and lab reports prepared for your customs.'), ('user', 'One named contact', 'A real person on WhatsApp and email from enquiry to delivery.'), ('track', 'Tracked in 19 steps', 'Dates, photos and videos at every stage in our Alcanza Trade app.')]


# Food packaging (sizes from Shafeq, 2026-12-14)
PACK = [
 ('Plastic food containers', 'Round and rectangular takeaway containers with lids, in the RO and RE size series.', 'pack-containers', 'Clear plastic takeaway containers with lids'),
 ('Aluminium', 'Aluminium foil containers with lids and foil rolls for kitchens, caterers and takeaway.', 'pack-foil', 'Aluminium foil food containers'),
 ('Paper', 'Paper cups, kraft boxes, bowls and bags, and food-wrapping paper.', 'pack-paper', 'Kraft paper food boxes and bags'),
]
SIZES = [('RO16', 'Round', '16 oz', 'about 470 ml'), ('RO24', 'Round', '24 oz', 'about 710 ml'), ('RE12', 'Rectangular', '12 oz', 'about 350 ml'), ('RE16', 'Rectangular', '16 oz', 'about 470 ml'), ('RE24', 'Rectangular', '24 oz', 'about 710 ml'), ('RE28', 'Rectangular', '28 oz', 'about 830 ml'), ('RE32', 'Rectangular', '32 oz', 'about 950 ml'), ('RE38', 'Rectangular', '38 oz', 'about 1,120 ml')]

# ---------------- home ----------------
def hero_media():
    clips = [('hero-port', 'hero'), ('hero-spice', 'b-hero-chilli'), ('hero-truck', 'b-hero-warehouse')]
    out = []
    for i, (v, img) in enumerate(clips):
        if VID(v):
            poster = f'video/{v}.jpg' if os.path.exists(os.path.join(ROOT, f'video/{v}.jpg')) else f'images/{img}.jpg'
            src = f' src="video/{v}.mp4"' if i == 0 else f' data-src="video/{v}.mp4"'
            out.append(f'<video{src} poster="{poster}" muted loop playsinline preload="{"auto" if i == 0 else "none"}" aria-hidden="true"{" class=on" if i == 0 else ""}></video>')
        else:
            out.append(f'<img src="images/{img}.jpg" alt=""{" fetchpriority=high" if i == 0 else " loading=lazy"} decoding="async"{" class=on" if i == 0 else ""}>')
    return ''.join(out)

REEL = ','.join(f'video/{v}.mp4' for v in ('hero-port', 'hero-spice', 'hero-truck') if VID(v))


def journey():
    st = [('leaf', 'Farm and supplier', 'Steps 1–4'), ('check', 'Quality check', 'Step 5'), ('box', 'Packed and sealed', 'Steps 6–8'), ('ship', 'Port and vessel', 'Steps 9–11'), ('doc', 'Documents and customs', 'Steps 12–16'), ('van', 'At your door', 'Steps 17–19')]
    path = 'M100 104 C 200 40, 200 40, 300 104 S 400 168, 500 104 S 600 40, 700 104 S 800 168, 900 104 S 1000 40, 1100 104'
    g = [f'<svg class="jsvg" viewBox="0 0 1200 230" preserveAspectRatio="xMidYMid meet">',
         '<defs><linearGradient id="jg" x1="0" x2="1"><stop offset="0" stop-color="#2FBF71"/><stop offset=".5" stop-color="#FF6A55"/><stop offset="1" stop-color="#E63323"/></linearGradient></defs>',
         '<path class="hills" d="M0 230 L0 196 Q120 160 240 190 T480 186 T720 192 T960 182 T1200 194 L1200 230Z"/>',
         '<g class="waves"><path d="M640 214 q15 -8 30 0 t30 0 t30 0 t30 0"/><path d="M660 224 q15 -8 30 0 t30 0 t30 0"/></g>',
         f'<path class="jbase" d="{path}"/><path class="jline" d="{path}" pathLength="1"/>']
    for i, (k, t, n) in enumerate(st):
        x, y = 100 + i * 200, 104
        g.append(f'<g class="stn" style="--i:{i}"><circle class="halo" cx="{x}" cy="{y}" r="44"/><circle class="disc" cx="{x}" cy="{y}" r="34"/><svg x="{x - 16}" y="{y - 16}" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{I[k]}</svg><text x="{x}" y="{y + 62}" class="t1">{t}</text><text x="{x}" y="{y + 80}" class="t2">{n}</text></g>')
    g.append(f'<g class="pkg"><rect x="-9" y="-9" width="18" height="18" rx="4"/><path d="M-9 -2 H9 M0 -9 V9"/><animateMotion dur="9s" repeatCount="indefinite" rotate="0" path="{path}"/></g>')
    g.append('</svg>')
    return ''.join(g)
JOURNEY = journey()

home = f'''<section class="hero" aria-roledescription="carousel" aria-label="Highlights">
  <div class="media">{hero_media()}</div>
  <div class="wrap">
    <div class="slides">
      <div class="hs on" data-d="9" aria-roledescription="slide" aria-label="1 of 3">
        <span class="kick">Export from India</span>
        <h1>Spices and coconut, from the farm gate <em>to your port.</em></h1>
        <p>Black pepper, dried red chilli, coconut, cashew kernels and onion, sourced at origin, checked against your specification and shipped on FOB, CFR or CIF terms.</p>
        <div class="ctas"><a class="btn red" href="#contact" data-type="export">Get an export quote <span class="ar">→</span></a><button class="play" type="button" data-reel="{REEL}"><i><svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg></i>Watch how we ship</button></div>
      </div>
      <div class="hs" data-d="9" aria-roledescription="slide" aria-label="2 of 3" aria-hidden="true">
        <span class="kick">Quality at origin</span>
        <h2 class="h1">Bought by grade, <em>checked</em> before it ships.</h2>
        <p>From the chilli yards of Guntur to the pepper and coconut farms of Kerala: pre-shipment samples, lab reports and inspection at stuffing when you ask for it.</p>
        <div class="ctas"><a class="btn red" href="#contact">Request a sample <span class="ar">→</span></a><a class="btn line" href="#products">Our products</a></div>
      </div>
      <div class="hs" data-d="9" aria-roledescription="slide" aria-label="3 of 3" aria-hidden="true">
        <span class="kick">Now distributing in Kerala</span>
        <h2 class="h1">Graded spices, delivered <em>across Kerala.</em></h2>
        <p>Wholesale supply from our Thiruvananthapuram hub to supermarkets, stores, hotels and caterers, with every order tracked until it reaches your hands.</p>
        <div class="ctas"><a class="btn red" href="#contact" data-type="local">Become a stockist <span class="ar">→</span></a><a class="btn line" href="#kerala">See the route</a></div>
      </div>
    </div>
  </div>
  <div class="hctl"><span class="hnum"></span><span class="hdots"></span></div>
  <span class="hscroll" aria-hidden="true"></span>
</section>

<section class="strip" id="services" aria-label="Services"><div class="wrap">
  <a class="svc" href="#products"><span class="n">01</span><div class="ic">{ico('ship')}</div><h3>Export from India</h3><p>Container loads of chilli, pepper and coconut to the Gulf and Asia.</p></a>
  <a class="svc" href="#contact" data-type="export"><span class="n">02</span><div class="ic">{ico('import')}</div><h3>Import into the UAE</h3><p>Graded Indian produce cleared through UAE customs for trade buyers.</p></a>
  <a class="svc" href="#kerala"><span class="n">03</span><div class="ic">{ico('van')}</div><h3>Kerala distribution</h3><p>Weekly wholesale runs from our Thiruvananthapuram hub.</p></a>
  <a class="svc" href="#tracking"><span class="n">04</span><div class="ic">{ico('track')}</div><h3>Order tracking</h3><p>19 steps logged with photos and videos, day 1 to delivery.</p></a>
</div></section>


<section class="band" id="about"><div class="wrap ab">
  <div class="stackimg" data-rv="l"><span class="blk"></span><img loading="lazy" decoding="async" class="i1" src="images/b-who-ship.jpg" alt="Container ship at sea under an evening sky"><img loading="lazy" decoding="async" class="i2" src="images/spices.jpg" alt="Sacks of spices at a market"><div class="badge"><b>19</b><span>tracking steps<br>on every order</span></div></div>
  <div>
    <span class="kick">About Alcanza</span>
    <h2>Rooted in Kerala, trading from Dubai</h2>
    <p class="lede">Alcanza Global Exim LLP connects India's spice and coconut growers with buyers in the Gulf and beyond, and now supplies shops and kitchens across Kerala. Alcanza means "reach" in Spanish and Portuguese, and that is what we help buyers and growers do.</p>
    <ul class="ticks"><li>Bought by grade and specification, checked against a sample before shipping</li><li>Clear prices, clear terms and documents on time, with no surprises at the port</li><li>One named contact for every buyer, on WhatsApp, email or in person</li></ul>
    <div class="stats" aria-label="Alcanza in numbers"><div class="ct"><b>5</b><span>Export products</span></div><div class="ct"><b>4</b><span>First markets</span></div><div class="ct"><b>19</b><span>Tracking steps</span></div><div class="ct"><b>2</b><span>Offices</span></div></div>
    <div class="ctas"><a class="btn ink" href="about.html">More about us <span class="ar">→</span></a><a class="btn line" href="gallery.html">See the gallery</a></div>
  </div>
</div></section>


<section class="band" id="products"><div class="wrap">
  <div class="sh row"><div><span class="kick">Our products</span><h2>Spices, nuts, onion and food packaging</h2></div><p class="lede">Grades, packing and specifications are agreed per order and confirmed against a sample before shipment. Food packaging comes in plastic, aluminium and paper.</p></div>
  <div class="pgrid">{''.join(f"""<article class="pc"><div class="im"><img loading="lazy" decoding="async" src="images/{img}.jpg" alt="{alt}"><span class="hs6">HS {hs}</span></div><div class="body"><h3>{n}</h3><dl><dt>Grades</dt><dd>{g}</dd><dt>Origin</dt><dd>{o}</dd><dt>Packing</dt><dd>{pk}</dd></dl><a class="lk" href="#contact" data-product="{n}" data-type="export">Get a quote <span class="ar">→</span></a></div></article>""" for n, g, hs, o, pk, img, alt in P)}{''.join(f"""<article class="pc"><div class="im"><img loading="lazy" decoding="async" src="images/{img}.jpg" alt="{alt}"><span class="hs6">Packaging</span></div><div class="body"><h3>{n}</h3><p class="muted" style="font-size:15px">{t}</p><a class="lk" href="#packaging">See sizes <span class="ar">→</span></a></div></article>""" for n, t, img, alt in PACK)}</div>
  <div class="more"><span class="muted">Also on request:</span>{''.join(f'<span class="chip">{m}</span>' for m in MORE)}</div>
  <div class="sizes" id="packaging"><div class="szh"><span class="kick">Food packaging</span><h3>Container sizes for kitchens, caterers and stores</h3><p class="note">Plastic, aluminium and paper. Tell us the size, material and quantity, and we quote by the carton.</p></div><div class="sz">{''.join(f'<a href="#contact" data-product="Food container {c}" data-type="local"><b>{c}</b><span>{sh}</span><small>{oz} · {ml.replace('about ', '~')}</small></a>' for c, sh, oz, ml in SIZES)}</div></div>
</div></section>


<section class="band kx" id="kerala"><div class="wrap">
  <div class="kx-top">
    <div class="kx-media" data-rv="l"><img class="m1" loading="lazy" decoding="async" src="images/van-loading.jpg" alt="Cartons being loaded into a delivery van"><img class="m2" loading="lazy" decoding="async" src="images/spices.jpg" alt="Sacks of spices at a market"><div class="kx-live"><i></i>Now taking stockists</div><div class="kx-badge">{ico('van')}<span><b>Next-day</b>in Thiruvananthapuram</span></div></div>
    <div class="kx-copy">
      <span class="kick">Kerala distribution</span>
      <h2>Graded spices and kitchen supplies, delivered across Kerala</h2>
      <p class="lede">The same graded spices, nuts and coconut products we export, plus food packaging, packed for retail and trade. Order on WhatsApp or the form, and track every delivery in our app.</p>
      <div class="kx-who">{''.join(f'<span>{w}</span>' for w in KWHO)}</div>
      <div class="kterms">{''.join(f'<div>{ico(k)}<b>{a}</b><span>{b}</span></div>' for k, (a, b) in zip(['pin', 'van', 'box', 'check'], KFACTS))}</div>
      <div class="ctas"><a class="btn red" href="#contact" data-type="local">Become a stockist <span class="ar">→</span></a><a class="btn line" href="{WA}">Order on WhatsApp</a></div>
    </div>
  </div>
  <div class="kx-panel">
    <div class="kx-head"><h3>Delivery route, south to north</h3><div class="kx-leg"><span class="hub">Hub</span><span class="wk">Weekly</span><span class="fn">Fortnightly</span><span class="pl">Planned</span></div></div>
    <div class="kxr-wrap"><ol class="kxr"><span class="prog" aria-hidden="true"></span><span class="truck" aria-hidden="true">{ico('van')}</span>{''.join(f'<li class="{"hub" if len(r) > 2 else "pl" if "Planned" in r[1] else "fn" if "Fortnight" in r[1] else "wk"}"><i></i><b>{r[0]}</b><span>{r[1]}</span></li>' for r in KROUTE)}</ol></div>
    <details class="krange"><summary><span>See the Kerala range</span><small>{len(KR)} products with grades, pack sizes and minimum orders</small></summary><table><thead><tr><th>Product</th><th>Grade</th><th>Pack sizes</th><th>Minimum order</th></tr></thead><tbody>{''.join('<tr>' + ''.join(f'<td data-l="{l}">{c}</td>' for l, c in zip(['Product', 'Grade', 'Pack sizes', 'Minimum order'], r)) + '</tr>' for r in KR)}</tbody></table></details>
  </div>
  <p class="note">Sample range, route and terms for review. Final products, pack sizes, prices and areas will be confirmed at launch.</p>
</div></section>

<section class="band" id="process"><div class="wrap">
  <div class="sh row"><div><span class="kick">How it works</span><h2>From enquiry to delivery, in six steps</h2></div><p class="lede">The same clear process for every buyer, so you always know what happens next.</p></div>
  <ol class="proc"><span class="ln" aria-hidden="true"></span>{''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in STEPS)}</ol>
  <div class="terms">
    <div class="term"><b>30% advance</b>70% balance against a scanned bill of lading. Letters of credit for repeat buyers.</div>
    <div class="term"><b>Sample first</b>Pre-shipment samples and lab results before you commit to a container.</div>
    <div class="term"><b>Inspection</b>Third-party inspection at stuffing on request, by the agency you choose.</div>
    <div class="term"><b>Tracked in our app</b>Every step logged with photos and videos in Alcanza Trade.</div>
  </div>
</div></section>


<section class="band desk" id="tracking"><span class="orb o1" aria-hidden="true"></span><span class="orb o2" aria-hidden="true"></span><div class="wrap">
  <div class="sh row"><div><h2>Every order tracked, from day 1 until it reaches your hands</h2></div><p class="lede">Every shipment and every Kerala delivery runs through Alcanza Trade, our own tracking app. Each of its 19 steps is logged with dates, photos and videos, so nothing happens out of sight.</p></div>
  <div class="journey" aria-hidden="true">{JOURNEY}</div>
  <div id="tsteps" class="phases">{''.join(f'<div class="ph"><span class="pn">{i + 1:02d}</span><h3>{h}</h3><ol>' + ''.join(f'<li><span>{n}</span>{x}</li>' for n, x in s) + '</ol></div>' for i, (h, s) in enumerate([(h, list(zip(range(sum(len(t[1]) for t in TS[:i]) + 1, 99), s))) for i, (h, s) in enumerate(TS)]))}</div>
  <div class="dfoot">
    <ul class="dchips"><li>{ico('check')}<span><b>Photos and videos</b>of checks, packing, loading and sealing</span></li><li>{ico('doc')}<span><b>Documents on record</b>invoice, packing list, bill of lading, certificates</span></li><li>{ico('track')}<span><b>One timeline</b>updates sent to you at every step</span></li></ul>
    <div class="ctas"><a class="btn red" href="#contact" data-tab="tab-t">Track an order <span class="ar">→</span></a><a class="btn glass" href="{TRADE}" target="_blank" rel="noopener">Partner &amp; team login ↗</a></div>
  </div>
</div></section>

<section class="band"><div class="wrap why">
  <div>
    <span class="kick">Why Alcanza</span>
    <h2>Clear terms, checked product, documents on time</h2>
    <p class="lede">We start where we can serve buyers in person: the UAE first, then other Gulf and Asian markets.</p>
    <div class="feat">{''.join(f'<div>{ico(k)}<h3>{a}</h3><p>{b}</p></div>' for k, a, b in WHY)}</div>
  </div>
  <div class="mkimg"><img data-px="50" loading="lazy" decoding="async" src="images/b-hero-ship.jpg" alt="Container ship guided by tugs out of port"><div class="mkt"><h3>Where we're focused first</h3><ul>{''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in MK)}</ul></div></div>
</div></section>

<section class="band alt" id="registrations"><div class="wrap">
  <div class="sh row"><div><span class="kick">Registrations and documents</span><h2>Know who you are dealing with</h2></div><p class="lede">Our registrations are being completed ahead of the first shipment. Numbers will be listed here as each one is issued.</p></div>
  <div class="regs" data-clip data-more="Show all registrations and documents"><ul class="doclist">{''.join(f'<li><span>{r}</span><span class="pill">In process</span></li>' for r in REGS)}</ul><ul class="doclist">{''.join(f'<li><span>{x}</span></li>' for x in DOCS)}</ul></div>
</div></section>

<section class="band" id="reel"><div class="wrap"><div class="sh row"><div><span class="kick">Gallery</span><h2>From the farm to the port</h2></div><a class="lk" href="gallery.html">Open the gallery <span class="ar">→</span></a></div></div>
  <div class="reel"><div class="tr">{(lambda s: s + s.replace('<img ', '<img aria-hidden="true" '))(''.join(f'<a href="gallery.html"><img loading="lazy" decoding="async" src="images/{f}.jpg" alt=""><span>{c}</span></a>' for f, c in [('chilli-drying', 'Origin'), ('export', 'Export'), ('b-note-coconut', 'Kerala'), ('warehouse', 'Warehouse'), ('b-spices', 'Market'), ('container-yard', 'Port'), ('b-note-chilli', 'Origin'), ('truck-road', 'Delivery'), ('pepper', 'Products'), ('dubai-creek', 'Dubai')]))}</div></div>
</section>

<section class="band qt" id="contact"><div class="wrap">
  <div class="info">
    <span class="kick">Get in touch</span>
    <h2>Request a quote or track an order</h2>
    <p class="lede">Tell us the product, grade and quantity. We reply within one working day with a price, terms and lead time.</p>
    <div class="cinfo">
      <div><i>{ico('mail')}</i><span><small>Email</small><a href="mailto:sales@alcanzaglobalexim.com">sales@alcanzaglobalexim.com</a></span></div>
      <div><i>{ico('phone')}</i><span><small>WhatsApp and phone</small><a href="{WA}">+91 76759 91956</a></span></div>
      <div><i>{ico('pin')}</i><span><small>Offices</small><span>Dubai, UAE · Thiruvananthapuram, Kerala</span></span></div>
    </div>
  </div>
  <div class="panel">
    <div class="tabs" role="tablist" aria-label="Quote or tracking"><button type="button" role="tab" id="tab-q" aria-controls="pq" aria-selected="true">Request a quote</button><button type="button" role="tab" id="tab-t" aria-controls="pt" aria-selected="false" tabindex="-1">Track an order</button></div>
    <div class="tpanel" id="pq" role="tabpanel" aria-labelledby="tab-q">
      <form id="quote" novalidate>
        <fieldset class="seg"><legend>I'm buying for</legend>
          <label><input type="radio" name="type" id="t-export" value="Export" checked> Export to my country</label>
          <label><input type="radio" name="type" id="t-local" value="Kerala supply"> Supply in Kerala</label>
        </fieldset>
        <label class="f">Your name *<input name="name" required maxlength="120" autocomplete="name"></label>
        <label class="f">Company or shop<input name="company" maxlength="160" autocomplete="organization"></label>
        <label class="f">Country or city *<input name="country" required maxlength="80" placeholder="e.g. UAE, or Kochi"></label>
        <label class="f">Phone or WhatsApp<input name="phone" type="tel" maxlength="40" autocomplete="tel" placeholder="+971 … or +91 …"></label>
        <label class="f full">Email<input name="email" type="email" maxlength="160" autocomplete="email"></label>
        <label class="f">Product *<input id="q-product" name="product" required maxlength="160" list="plist" placeholder="e.g. Teja S17 dried red chilli"></label>
        <label class="f">Quantity<input name="quantity" maxlength="80" placeholder="e.g. 1 × 40ft, or 50 kg a week"></label>
        <label class="f exp-only">Delivery terms<select name="incoterm"><option value="">Not sure yet</option><option>FOB</option><option>CFR</option><option>CIF</option></select></label>
        <label class="f exp-only">Destination port<input name="port" maxlength="120" placeholder="e.g. Jebel Ali"></label>
        <label class="f full">Requirements<textarea name="message" maxlength="3900" placeholder="Grade, packing, specifications, target price, delivery date"></textarea></label>
        <input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
        <datalist id="plist">{''.join(f'<option value="{html.escape(x)}">' for x in [p[0] for p in P] + [k[0] for k in KR] + [x[0] for x in PACK] + ['Food container ' + z[0] for z in SIZES] + MORE)}</datalist>
        <button class="btn red" type="submit">Send request <span class="ar">→</span></button>
        <p id="msg" role="status"></p>
      </form>
    </div>
    <div class="tpanel" id="pt" role="tabpanel" aria-labelledby="tab-t" hidden>
      <form id="trk" class="trk" novalidate>
        <label class="f full">Order or PO number<span class="row"><input name="order" maxlength="40" placeholder="e.g. ALC-2027-001"><button class="btn red" type="submit">Track</button></span></label>
        <div class="res" id="trkres" role="status">Your order is logged in 19 steps in our Alcanza Trade app, with dates, photos and videos:<ol><li>Order and payment</li><li>Procurement and packing</li><li>Origin and export</li><li>Documents and payment</li><li>Destination and delivery</li></ol></div>
      </form>
    </div>
  </div>
</div></section>

<section class="cta"><div class="wrap">
  <h2>Clear terms, checked product and every order tracked</h2>
  <div class="ctas"><a class="btn white" href="#contact">Request a quote <span class="ar">→</span></a><a class="btn line" style="color:#fff" href="{WA}">WhatsApp us</a></div>
</div></section>
<dialog class="vm" aria-label="Video"><button class="x" type="button" aria-label="Close">×</button><div class="vbox"></div></dialog>'''

# ---------------- about ----------------
about = f'''<section class="ptitle">
  <img src="images/port.jpg" alt="" fetchpriority="high">
  <div class="wrap"><p class="crumb"><a href="./">Home</a> / About us</p><h1>About Alcanza Global Exim</h1><p class="lede">An export and import house connecting India's growers with buyers in the Gulf and beyond, and a wholesale distributor across Kerala.</p></div>
</section>

<section class="band"><div class="wrap split">
  <div>
    <span class="kick">Who we are</span>
    <h2>Rooted in Kerala, trading from Dubai</h2>
    <p class="lede">Alcanza Global Exim LLP is an India-registered export and import company. Our office in Thiruvananthapuram works with farmers, aggregators and processors across Kerala and South India, and runs our Kerala distribution. Our Dubai office looks after buyers in the UAE and the wider Gulf.</p>
    <p class="lede">We trade a focused range: dried red chilli, black pepper, coconut, cashew kernels and onion, plus related spice and coconut products. Each one is bought by grade and checked against a sample before it ships.</p>
    <a class="btn red" href="./#contact">Talk to us <span class="ar">→</span></a>
  </div>
  <img loading="lazy" decoding="async" class="ph2" src="images/spices.jpg" alt="Open sacks of spices in a market">
</div></section>

<section class="band alt"><div class="wrap split rev">
  <div>
    <span class="kick">Our mission</span>
    <h2>Fair, reliable trade from the farm gate</h2>
    <p class="lede">To give growers and suppliers a dependable route to buyers at home and abroad, and to give buyers consistent product, clear terms and documents they can rely on.</p>
  </div>
  <img loading="lazy" decoding="async" class="ph2" src="images/coconut-farm.jpg" alt="Coconut palms on a farm in Kerala">
</div></section>

<section class="band"><div class="wrap split">
  <div>
    <span class="kick">Our vision</span>
    <h2>A name buyers trust for Indian produce</h2>
    <p class="lede">To grow Alcanza into a trusted trading partner across Kerala, the Gulf and Asia, known for transparency: every order tracked from day 1 until it reaches the customer's hands.</p>
  </div>
  <img loading="lazy" decoding="async" class="ph2" src="images/ship-sea.jpg" alt="Cargo ship at sea">
</div></section>

<section class="band alt"><div class="wrap">
  <div class="sh"><span class="kick">What we do</span><h2>Export, import and Kerala distribution</h2></div>
  <div class="cards">
    <div class="cd"><div class="ic">{ico('ship')}</div><h3>Export from India</h3><p>Container loads of chilli, pepper and coconut on FOB, CFR or CIF terms, with full export documents.</p></div>
    <div class="cd"><div class="ic">{ico('import')}</div><h3>Import into the UAE</h3><p>Graded Indian produce brought into the UAE and cleared through customs for trade buyers.</p></div>
    <div class="cd"><div class="ic">{ico('van')}</div><h3>Kerala distribution</h3><p>Retail packs and trade sacks for supermarkets, stores, hotels and caterers, delivered on weekly runs.</p></div>
    <div class="cd"><div class="ic">{ico('track')}</div><h3>Order tracking</h3><p>Every order tracked in 19 steps in our Alcanza Trade app, with photos and videos. <a href="./#tracking">See how</a></p></div>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <div class="sh"><span class="kick">Our journey</span><h2>Where we are now</h2><p class="lede">We are a young company and say so plainly. Here is where things stand.</p></div>
  <ol class="tl">
    <li><b>2026</b><p>Alcanza Global Exim LLP set up, with offices in Dubai and Thiruvananthapuram.</p></li>
    <li><b>Now</b><p>Export registrations in process. Alcanza Trade tracking app built and in use.</p></li>
    <li><b>Kerala</b><p>Wholesale distribution starting from our Thiruvananthapuram hub.</p></li>
    <li><b>Jan 2027</b><p>First export container planned for the UAE, then Oman, Qatar and Malaysia.</p></li>
  </ol>
</div></section>

<section class="band alt"><div class="wrap">
  <div class="sh"><span class="kick">Our offices</span><h2>Two offices, one team</h2></div>
  <div class="offices">
    <div class="off"><div class="oi"><img loading="lazy" decoding="async" src="images/dubai-creek.jpg" alt="Dhows moored on Dubai Creek"></div><div class="t"><small>United Arab Emirates</small><h3>Dubai</h3><p>Buyer relations across the Gulf and imports into the UAE.</p></div></div>
    <div class="off"><div class="oi"><img loading="lazy" decoding="async" src="images/b-note-coconut.jpg" alt="Green coconuts on a palm"></div><div class="t"><small>India</small><h3>Thiruvananthapuram (Trivandrum), Kerala</h3><p>Sourcing, quality checks, export documents and our Kerala distribution hub.</p></div></div>
  </div>
  <p class="lede" style="margin-top:26px">Email <a href="mailto:sales@alcanzaglobalexim.com">sales@alcanzaglobalexim.com</a> or WhatsApp <a href="{WA}">+91 76759 91956</a>.</p>
</div></section>

<section class="cta"><div class="wrap">
  <h2>Clear terms, checked product and every order tracked</h2>
  <a class="btn white" href="./#contact">Request a quote <span class="ar">→</span></a>
</div></section>'''

# ---------------- gallery ----------------
G = [
 ('hero', 'Container terminal at night', 'export'), ('b-hero-ship', 'Container ship guided out of port by tugs', 'export'), ('export', 'Container vessel at the terminal', 'export'),
 ('port', 'Loading under the gantry cranes', 'export'), ('containers', 'Shipping containers ready for export', 'export'), ('ship-sea', 'Cargo ship at sea', 'export'),
 ('container-yard', 'Container terminal and gantry cranes', 'export'), ('b-who-ship', 'Container ship at sea at dusk', 'export'), ('b-note-ship', 'Bulk carrier at sea', 'export'),
 ('dubai-creek', 'Dubai Creek, where trade has run for generations', 'import'), ('dubai-dhow', 'Traditional dhow at a Dubai pier', 'import'), ('truck-road', 'Trucking from port to warehouse', 'import'),
 ('warehouse', 'Warehouse racking and pallets', 'local'), ('forklift-warehouse', 'Pallets moving through the warehouse', 'local'), ('b-hero-warehouse', 'Warehouse aisle with wrapped pallets', 'local'), ('van-loading', 'Loading cartons for delivery', 'local'),
 ('chilli', 'Dried red chillies', 'origin'), ('b-hero-chilli', 'Dried red chillies, close up', 'origin'), ('chilli-drying', 'Chillies drying in the sun', 'origin'), ('b-note-chilli', 'Dried chillies in woven market baskets', 'origin'),
 ('chilli-plant', 'Red chillies on the plant', 'origin'), ('pepper', 'Whole black peppercorns', 'origin'), ('b-pepper', 'Black peppercorns, close up', 'origin'), ('coconut', 'Husked coconuts', 'origin'),
 ('b-coconut', 'Halved white coconuts', 'origin'), ('coconuts-brown', 'Husked coconut halves on coir fibre', 'origin'), ('b-coconut-shells', 'Husked coconuts with coir', 'origin'),
 ('cashew', 'Whole cashew kernels', 'origin'), ('onion', 'Red onions', 'origin'), ('coconut-farm', 'Coconut palms in Kerala country', 'origin'), ('b-note-coconut', 'Green coconuts on a palm', 'origin'), ('spices', 'Spices at market', 'origin'), ('b-spices', 'Market trays of ground spices', 'origin'),
]
CAT = {'export': 'Export shipments', 'import': 'Import and UAE', 'local': 'Warehouse and distribution', 'origin': 'Origin and products'}
items = ''.join(f'<figure class="gi" data-c="{c}"><button type="button" aria-label="Open photo: {cap}"><img loading="lazy" decoding="async" src="images/{f}.jpg" alt="{cap}"><figcaption><small>{CAT[c]}</small>{cap}</figcaption></button></figure>' for f, cap, c in G)
gallery = f'''<section class="ptitle">
  <img src="images/containers.jpg" alt="" fetchpriority="high">
  <div class="wrap"><p class="crumb"><a href="./">Home</a> / Gallery</p><h1>Export and import shipments</h1><p class="lede">From the farms of Kerala and Andhra Pradesh to the port, and from the port to our buyers' warehouses.</p></div>
</section>
<section class="band"><div class="wrap">
  <div class="filters" role="group" aria-label="Filter photos"><button type="button" data-f="all" aria-pressed="true">All</button>{''.join(f'<button type="button" data-f="{k}" aria-pressed="false">{v}</button>' for k, v in CAT.items())}</div>
  <div class="grid" id="grid">{items}</div>
  <p class="note" style="margin-top:20px">Representative photos from Unsplash. Photos of our own shipments will be added as each order ships, and every one is also logged in our Alcanza Trade tracking app.</p>
</div></section>
<section class="cta"><div class="wrap">
  <h2>Want to see your order at every step?</h2>
  <a class="btn white" href="./#tracking">How we track orders <span class="ar">→</span></a>
</div></section>
<dialog class="lb" aria-label="Photo viewer"><img id="lbimg" alt=""><p id="lbcap"></p><div class="lbx"><button type="button" id="lbp" aria-label="Previous photo">←</button><button type="button" id="lbc">Close</button><button type="button" id="lbn" aria-label="Next photo">→</button></div></dialog>'''

pages = {
 'index.html': page('home', 'Alcanza Global Exim · Spices and coconut from origin to your port', 'Alcanza Global Exim LLP exports black pepper, dried red chilli (Teja S17, 334, Byadgi), coconut, cashew kernels and onion from India on FOB, CFR and CIF terms, imports into the UAE, and distributes across Kerala. Every order tracked in 19 steps.', home),
 'about.html': page('about', 'About us · Alcanza Global Exim', 'About Alcanza Global Exim LLP: export, import and Kerala distribution of Indian spices and coconut, with offices in Dubai and Thiruvananthapuram.', about),
 'gallery.html': page('gallery', 'Gallery · Alcanza Global Exim', 'Photos of export and import shipments, warehouse and distribution, and the spices and coconut Alcanza Global Exim trades.', gallery),
}
for name, txt in pages.items():
    assert '{' + '{' not in txt
    open(os.path.join(ROOT, name), 'w').write(txt)
    print('wrote', name, len(txt), 'video' if HAS_VIDEO else 'photos')
