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
import urllib.parse
WA = 'https://wa.me/918590848025?text=' + urllib.parse.quote("Hello Alcanza Global Exim, I'd like to know more about your products and services.")
ADDR = 'Jesus Tower, TC 2/3990, First Floor, Pullannivila, Thundathil P.O., Kariavattom, Trivandrum, Kerala 695581'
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
 'nut': '<path d="M12 3c4 0 7 3 7 7 0 5-4 11-7 11s-7-6-7-11c0-4 3-7 7-7Z"/><path d="M12 7v10"/>',
 'apple': '<path d="M12 7c-3-2-8-1-8 5 0 5 3 9 5 9 1 0 2-.5 3-.5s2 .5 3 .5c2 0 5-4 5-9 0-6-5-7-8-5Z"/><path d="M12 7c0-2 1-4 3-4"/>',
 'drop': '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11Z"/>',
 'grain': '<path d="M12 21V9"/><path d="M12 9c-2-1-3-3-3-5 2 0 3 1 3 3 0-2 1-3 3-3 0 2-1 4-3 5Z"/><path d="M12 15c-2-1-4-1-5-3 2-1 4 0 5 1 1-1 3-2 5-1-1 2-3 2-5 3Z"/>',
 'cart': '<circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/><path d="M3 4h2l2.5 11h11L21 8H6.5"/>',
 'monitor': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
 'tool': '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4 2.5-2.5Z"/>',
 'shirt': '<path d="M8 3 3 6l2 5 2-1v11h10V10l2 1 2-5-5-3c0 2-2 3-4 3S8 5 8 3Z"/>',
 'box': '<path d="M3 7l9-4 9 4-9 4-9-4Z"/><path d="M3 7v10l9 4 9-4V7"/><path d="M12 11v10"/>',
}
ico = lambda k, c='': f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{" class=%s" % chr(34)+c+chr(34) if c else ""}>{I[k]}</svg>'
WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.3-.4.8-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.4.8 3.2.6a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.2-.2-.4-.3Z"/></svg>'

NAV = [('./', 'Home', 'home'), ('./#services', 'Services', ''), ('./#products', 'Products', ''), ('./#kerala', 'Kerala supply', ''), ('./#tracking', 'Tracking', ''), ('about.html', 'About', 'about'), ('gallery.html', 'Gallery', 'gallery'), ('./#contact', 'Contact', '')]


def page(slug, title, desc, body):
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if k == slug else ""}>{t}</a>' for h, t, k in NAV)
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="light">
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
<script>try{{document.documentElement.dataset.theme="light";localStorage.removeItem("alc-site-theme");if(!sessionStorage.getItem('alc-ld'))document.documentElement.classList.add('ld')}}catch(e){{}}</script>
<link rel="stylesheet" href="assets/site.css">
<link rel="stylesheet" href="assets/motion.css">
<script src="assets/site.js" defer></script>
<script src="assets/motion.js" defer></script>
</head>
<body{" class=has-hero" if slug == "home" else ""}>
<div class="top"><div class="wrap">
  <a href="mailto:sales@alcanzaglobalexim.com">sales@alcanzaglobalexim.com</a>
  <a class="hide-s" href="{WA}">WhatsApp +91 85908 48025</a>
  <span class="hide-s">Dubai, UAE · Thiruvananthapuram, Kerala</span>
  <a class="login sp" href="{TRADE}" target="_blank" rel="noopener">Partner &amp; team login <span>↗</span></a>
</div></div>
<header class="site{" over" if slug == "home" else ""}"><div class="wrap">
  <a class="logo" href="./" aria-label="Alcanza Global Exim, home">{LOGO}</a>
  <nav class="main" aria-label="Main">{nav}</nav>
  <a class="call" href="{WA}"><i>{ico('phone')}</i><span><small>Call or WhatsApp</small><b>+91 85908 48025</b></span></a>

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
      <p>General exporter of Indian goods, from food and agri commodities to consumer, electronic and industrial products, to the Gulf and Asia. Imports into the UAE and wholesale distribution across Kerala. Every order tracked in our Alcanza Trade app.</p></div>
    <div><h4>Company</h4><ul><li><a href="about.html">About us</a></li><li><a href="gallery.html">Shipment gallery</a></li><li><a href="./#process">How we work</a></li><li><a href="./#registrations">Registrations</a></li></ul></div>
    <div><h4>Services</h4><ul><li><a href="./#services">Export from India</a></li><li><a href="./#services">Import into the UAE</a></li><li><a href="./#kerala">Kerala distribution</a></li><li><a href="./#packaging">Food packaging</a></li><li><a href="./#tracking">Order tracking</a></li></ul></div>
    <div><h4>Contact</h4><ul><li><a href="mailto:sales@alcanzaglobalexim.com">sales@alcanzaglobalexim.com</a></li><li><a href="{WA}">WhatsApp +91 85908 48025</a></li><li>Dubai, United Arab Emirates</li><li>Thiruvananthapuram, Kerala, India</li><li><a href="{TRADE}" target="_blank" rel="noopener">Trade Desk login ↗</a></li></ul></div>
  </div>
  <div class="wrap legal"><span>Copyright © <span class="yr">2026</span> Alcanza Global Exim LLP. All rights reserved.</span><span>alcanzaglobalexim.com</span></div>
</footer>
<button class="totop" type="button" aria-label="Back to top">↑</button>
<a class="wa" href="{WA}" aria-label="Chat on WhatsApp">{WA_SVG}<span>WhatsApp us</span></a>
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
CATS = [
 ('leaf', 'Spices and condiments', 'Dried red chilli, black pepper, cardamom, turmeric', ['dried-red-chilli', 'black-pepper']),
 ('nut', 'Nuts and dry fruits', 'Cashew kernels and other nuts', ['cashew-kernels']),
 ('apple', 'Fresh fruit and vegetables', 'Onion and seasonal produce', ['onion']),
 ('drop', 'Coconut products', 'Coconut, desiccated coconut, coconut oil, coir', ['coconut']),
 ('grain', 'Rice, grains and pulses', 'Basmati and non-basmati rice, pulses, flour', []),
 ('cart', 'FMCG and packaged foods', 'Packaged foods, beverages, household goods', []),
 ('box', 'Food packaging and disposables', 'Plastic, aluminium and paper food packaging', ['plastic-food-containers', 'aluminium-foil-containers', 'paper-food-packaging']),
 ('monitor', 'Computer peripherals and electronics', 'Keyboards, mice, cables, accessories, small electronics', []),
 ('tool', 'Industrial and engineering goods', 'Hardware, tools, machinery parts, building materials', []),
 ('shirt', 'Textiles and home goods', 'Garments, home textiles, kitchenware, handicrafts', []),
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
KWHO = ['Supermarkets', 'Kirana and provision stores', 'Hotels and restaurants', 'Cloud kitchens', 'Bakeries', 'Caterers', 'Food manufacturers']
WHY = [('check', 'Sample first', 'You see and test the product before you commit to a container.'), ('doc', 'Documents that clear', 'Phytosanitary certificate, certificate of origin and lab reports prepared for your customs.'), ('user', 'One named contact', 'A real person on WhatsApp and email from enquiry to delivery.'), ('track', 'Tracked in 19 steps', 'Dates, photos and videos at every stage in our Alcanza Trade app.')]


# Food packaging (sizes from Shafeq, 2026-12-14)
PACK = [
 ('Plastic food containers', 'Round and rectangular takeaway containers with lids, in the RO and RE size series.', 'pack-containers', 'Clear plastic takeaway containers with lids'),
 ('Aluminium', 'Aluminium foil containers with lids and foil rolls for kitchens, caterers and takeaway.', 'pack-foil', 'Aluminium foil food containers'),
 ('Paper', 'Paper cups, kraft boxes, bowls and bags, and food-wrapping paper.', 'pack-paper', 'Kraft paper food boxes and bags'),
]
PKS = {'Plastic food containers': 'plastic-food-containers', 'Aluminium': 'aluminium-foil-containers', 'Paper': 'paper-food-packaging'}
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
    path = 'M100 80 H1100'
    g = [f'<svg class="jsvg" viewBox="0 30 1200 160" preserveAspectRatio="xMidYMid meet">',
         '<defs><linearGradient id="jg" x1="0" x2="1"><stop offset="0" stop-color="#2FBF71"/><stop offset=".5" stop-color="#FF6A55"/><stop offset="1" stop-color="#E63323"/></linearGradient></defs>',
                           f'<path class="jbase" d="{path}"/><path class="jline" d="{path}" pathLength="1"/>']
    g.append(f'<g class="pkg"><rect x="-9" y="-9" width="18" height="18" rx="4"/><path d="M-9 -2 H9 M0 -9 V9"/><animateMotion dur="9s" repeatCount="indefinite" rotate="0" path="{path}"/></g>')
    for i, (k, t, n) in enumerate(st):
        x, y = 100 + i * 200, 80
        g.append(f'<g class="stn" style="--i:{i}"><circle class="disc" cx="{x}" cy="{y}" r="26"/><svg x="{x - 12}" y="{y - 12}" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{I[k]}</svg><text x="{x}" y="{y + 52}" class="t1">{t}</text><text x="{x}" y="{y + 70}" class="t2">{n}</text></g>')
    g.append('</svg>')
    return ''.join(g)
JOURNEY = journey()

home = f'''<section class="hero" aria-roledescription="carousel" aria-label="Highlights">
  <div class="media">{hero_media()}</div>
  <div class="wrap">
    <div class="slides">
      <div class="hs on" data-d="9" aria-roledescription="slide" aria-label="1 of 3">
        <span class="kick">Export from India</span>
        <h1>Sourced in India, <em>delivered to your port.</em></h1>
        <p>Food and agri commodities, FMCG, packaging, computer peripherals and industrial goods, sourced from trusted growers and makers, checked against your specification and shipped on FOB, CFR or CIF terms.</p>
        <div class="ctas"><a class="btn red" href="#contact" data-type="export">Get an export quote <span class="ar">→</span></a><a class="btn line" href="#products">Our products</a></div>
      </div>
      <div class="hs" data-d="9" aria-roledescription="slide" aria-label="2 of 3" aria-hidden="true">
        <span class="kick">Quality at origin</span>
        <h2 class="h1">Bought by grade, <em>checked</em> before it ships.</h2>
        <p>From farms and factories across India: pre-shipment samples, lab reports and inspection at stuffing when you ask for it, whatever the product.</p>
        <div class="ctas"><a class="btn red" href="#contact">Request a sample <span class="ar">→</span></a><a class="btn line" href="#products">Our products</a></div>
      </div>
      <div class="hs" data-d="9" aria-roledescription="slide" aria-label="3 of 3" aria-hidden="true">
        <span class="kick">Now distributing in Kerala</span>
        <h2 class="h1">Food products and FMCG, <em>across Kerala.</em></h2>
        <p>Wholesale food products and FMCG from our Thiruvananthapuram office to supermarkets, stores, hotels and caterers, with every order tracked until it reaches your hands.</p>
        <div class="ctas"><a class="btn red" href="#contact" data-type="local">Become a stockist <span class="ar">→</span></a><a class="btn line" href="#kerala">Kerala supply</a></div>
      </div>
    </div>
  </div>
  <div class="hctl"><span class="hnum"></span><span class="hdots"></span></div>
  <span class="hscroll" aria-hidden="true"></span>
</section>

<section class="strip" id="services" aria-label="Services"><div class="wrap">
  <a class="svc" href="#products"><span class="n">01</span><div class="ic">{ico('ship')}</div><h3>Export from India</h3><p>Container loads of food, consumer and industrial goods to the Gulf and Asia.</p></a>
  <a class="svc" href="#contact" data-type="export"><span class="n">02</span><div class="ic">{ico('import')}</div><h3>Import into the UAE</h3><p>Indian goods cleared through UAE customs for trade buyers.</p></a>
  <a class="svc" href="#kerala"><span class="n">03</span><div class="ic">{ico('van')}</div><h3>Kerala distribution</h3><p>Wholesale food products and FMCG across Kerala.</p></a>
  <a class="svc" href="#tracking"><span class="n">04</span><div class="ic">{ico('track')}</div><h3>Order tracking</h3><p>19 steps logged with photos and videos, day 1 to delivery.</p></a>
</div></section>


<section class="band" id="about"><div class="wrap ab">
  <div class="stackimg" data-rv="l"><span class="blk"></span><img loading="lazy" decoding="async" class="i1" src="images/b-who-ship.jpg" alt="Container ship at sea under an evening sky"><img loading="lazy" decoding="async" class="i2" src="images/spices.jpg" alt="Sacks of spices at a market"><div class="badge"><b>19</b><span>tracking steps<br>on every order</span></div></div>
  <div>
    <span class="kick">About Alcanza</span>
    <h2>Rooted in Kerala, trading from Dubai</h2>
    <p class="lede">Alcanza Global Exim LLP connects Indian growers, processors and manufacturers with buyers in the Gulf and beyond, across food, consumer and industrial categories, and supplies shops and kitchens across Kerala. Alcanza means "reach" in Spanish and Portuguese, and that is what we help buyers and growers do.</p>
    <ul class="ticks"><li>Bought by grade and specification, checked against a sample before shipping</li><li>Clear prices, clear terms and documents on time, with no surprises at the port</li><li>One named contact for every buyer, on WhatsApp, email or in person</li></ul>
    <div class="stats" aria-label="Alcanza in numbers"><div class="ct"><b>10</b><span>Product categories</span></div><div class="ct"><b>4</b><span>First markets</span></div><div class="ct"><b>19</b><span>Tracking steps</span></div><div class="ct"><b>2</b><span>Offices</span></div></div>
    <div class="ctas"><a class="btn ink" href="about.html">More about us <span class="ar">→</span></a><a class="btn line" href="gallery.html">See the gallery</a></div>
  </div>
</div></section>


<section class="band" id="products"><div class="wrap">
  <div class="sh row"><div><span class="kick">What we export</span><h2>One partner for everything you source from India</h2></div><p class="lede">We are a general exporter. Tell us the product, specification and quantity, and we find the right maker, check the goods and ship them. Specifications are confirmed against a sample before shipment.</p></div>
  <div class="cats">{''.join(f'<a class="cat" href="{("product-" + sl[0] + ".html") if len(sl) == 1 else "#contact"}"{"" if len(sl) == 1 else f' data-product="{html.escape(n)}"'}><span class="ic">{ico(i)}</span><b>{n}</b><small>{ex}</small>{f'<em>{len(sl)} product page' + ('s' if len(sl) > 1 else '') + '</em>' if sl else '<em>Sourced to order</em>'}</a>' for i, n, ex, sl in CATS)}</div>
  <div class="sh row featx"><div><span class="kick">Featured products</span><h3 class="h2s">Products we ship today</h3></div></div>
  <div class="pgrid">{''.join(f"""<article class="pc"><a class="im" href="product-{n.lower().replace(' ', '-')}.html" aria-label="{n} details"><img loading="lazy" decoding="async" src="images/{img}.jpg" alt="{alt}"><span class="hs6">HS {hs}</span></a><div class="body"><h3><a href="product-{n.lower().replace(' ', '-')}.html">{n}</a></h3><dl><dt>Grades</dt><dd>{g}</dd><dt>Origin</dt><dd>{o}</dd><dt>Packing</dt><dd>{pk}</dd></dl><div class="pc-l"><a class="lk" href="product-{n.lower().replace(' ', '-')}.html">View details <span class="ar">→</span></a><a class="lk q" href="#contact" data-product="{n}" data-type="export">Get a quote</a></div></div></article>""" for n, g, hs, o, pk, img, alt in P)}{''.join(f"""<article class="pc"><a class="im" href="product-{PKS[n]}.html" aria-label="{n} details"><img loading="lazy" decoding="async" src="images/{img}.jpg" alt="{alt}"><span class="hs6">Packaging</span></a><div class="body"><h3><a href="product-{PKS[n]}.html">{n}</a></h3><p class="muted" style="font-size:15px">{t}</p><div class="pc-l"><a class="lk" href="product-{PKS[n]}.html">View details <span class="ar">→</span></a><a class="lk q" href="#packaging">See sizes</a></div></div></article>""" for n, t, img, alt in PACK)}</div>
  <div class="more"><span class="muted">Also on request:</span>{''.join(f'<span class="chip">{m}</span>' for m in MORE)}</div>
  <div class="sizes" id="packaging"><div class="szh"><span class="kick">Food packaging</span><h3>Container sizes for kitchens, caterers and stores</h3><p class="note">Plastic, aluminium and paper. Tell us the size, material and quantity, and we quote by the carton.</p></div><div class="sz">{''.join(f'<a href="#contact" data-product="Food container {c}" data-type="local"><b>{c}</b><span>{sh}</span><small>{oz} · {ml.replace('about ', '~')}</small></a>' for c, sh, oz, ml in SIZES)}</div></div>
</div></section>


<section class="band kx" id="kerala"><div class="wrap">
  <div class="kx-top">
    <div class="kx-media" data-rv="l"><img class="m1" loading="lazy" decoding="async" src="images/forklift-warehouse.jpg" alt="Packaged goods on warehouse racks with a forklift"><img class="m2" loading="lazy" decoding="async" src="images/b-spices.jpg" alt="Graded spice powders in labelled trays"><div class="kx-live"><i></i>Now taking stockists</div><div class="kx-badge">{ico('pin')}<span><b>Trivandrum</b>Kerala office</span></div></div>
    <div class="kx-copy">
      <span class="kick">Kerala distribution</span>
      <h2>Wholesale food products and FMCG for Kerala</h2>
      <p class="lede">Wholesale food products and FMCG for Kerala businesses, including the spices, nuts and coconut products we export and food packaging. Tell us what you need on WhatsApp or through the form, and track every delivery in our app.</p>
      <div class="kx-who">{''.join(f'<span>{w}</span>' for w in KWHO)}</div>
      <div class="kterms">{''.join(f'<div>{ico(k)}<b>{a}</b><span>{b}</span></div>' for k, a, b in [('box', 'Food products and FMCG', 'Spices, nuts, coconut products and packaging'), ('user', 'Regional distribution', 'Led by Paul P Joy, Co-Founder'), ('phone', 'Order on WhatsApp', '+91 85908 48025'), ('track', 'Tracked deliveries', 'Every order logged in Alcanza Trade')])}</div>
      <div class="ctas"><a class="btn red" href="#contact" data-type="local">Become a stockist <span class="ar">→</span></a><a class="btn line" href="{WA}">Order on WhatsApp</a></div>
    </div>
  </div>
  <p class="kx-addr">{ico('pin')}<span><b>Kerala office:</b> {ADDR}</span><a class="lk" href="https://www.google.com/maps/search/?api=1&amp;query=Jesus+Tower+Pullannivila+Kariavattom+Trivandrum+695581" target="_blank" rel="noopener">Map ↗</a></p>
</div></section>

<section class="band" id="process"><div class="wrap">
  <div class="sh row"><div><span class="kick">How it works</span><h2>From enquiry to delivery, in six steps</h2></div><p class="lede">The same clear process for every buyer, so you always know what happens next.</p></div>
  <ol class="proc"><span class="ln" aria-hidden="true"></span>{''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in STEPS)}</ol>
  <div class="terms">
    <div class="term"><b>30% advance</b>70% balance against a scanned bill of lading. Letters of credit for repeat buyers.</div>
    <div class="term"><b>FOB, CFR or CIF</b>Priced on the delivery terms you choose, with the lead time stated.</div>
    <div class="term"><b>Inspection</b>Third-party inspection at stuffing on request, by the agency you choose.</div>
    <div class="term"><b>Reply in one day</b>A price, terms and lead time within one working day of your enquiry.</div>
  </div>
</div></section>


<section class="band desk dmin" id="tracking"><div class="wrap">
  <div class="sh row"><div><h2>Every order tracked, from day 1 until it reaches your hands</h2></div><p class="lede">Every shipment and every Kerala delivery runs through Alcanza Trade, our own tracking app. Each of its 19 steps is logged with dates, photos and videos, so nothing happens out of sight.</p></div>
  <div class="journey" aria-hidden="true">{JOURNEY}</div>
  <div class="dbar"><div class="ctas"><a class="btn red" href="#contact" data-tab="tab-t">Track an order <span class="ar">→</span></a><a class="lk lt" href="{TRADE}" target="_blank" rel="noopener">Partner &amp; team login ↗</a></div></div>
  <details class="dsteps"><summary>See all 19 steps</summary><div id="tsteps" class="phases">{''.join(f'<div class="ph"><span class="pn">{i + 1:02d}</span><h3>{h}</h3><ol>' + ''.join(f'<li><span>{n}</span>{x}</li>' for n, x in s) + '</ol></div>' for i, (h, s) in enumerate([(h, list(zip(range(sum(len(t[1]) for t in TS[:i]) + 1, 99), s))) for i, (h, s) in enumerate(TS)]))}</div></details>
</div></section>

<section class="band appx" id="app"><div class="wrap">
  <div class="sh row"><div><span class="kick">Alcanza Trade app</span><h2>See inside the app that runs every order</h2></div><p class="lede">Enquiries, quotes, samples, shipments and payments live in one place. Our team updates it from the field, and partners see the same timeline.</p></div>
  <div class="appx-grid">
    <div class="appx-desk">
      <div class="appx-top"><div class="appx-tabs" role="tablist" aria-label="App screens">{''.join(f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-shot="{k}">{t}</button>' for i, (k, t) in enumerate([('tracking', 'Order tracking'), ('dashboard', 'Dashboard'), ('enquiries', 'Enquiries')]))}</div><div class="appx-mode" role="group" aria-label="App theme"><button type="button" data-mode="" aria-pressed="true">☀ Light</button><button type="button" data-mode="-dark" aria-pressed="false">☾ Dark</button></div></div>
      <div class="appx-frame"><div class="appx-bar"><i></i><i></i><i></i><span>Alcanza Trade</span></div>
        <div class="appx-shots">{''.join(f'<img src="images/app/app-{k}.jpg" alt="{a}" loading="lazy" decoding="async" data-shot="{k}"{"" if i == 0 else " hidden"}>' for i, (k, a) in enumerate([('tracking', 'Alcanza Trade app: shipment tracking with 19 steps, dates and places'), ('dashboard', 'Alcanza Trade app: dashboard with enquiries, follow-ups and deal stages'), ('enquiries', 'Alcanza Trade app: enquiries board from enquiry to order')]))}</div></div>
    </div>
    <div class="appx-phone"><div class="appx-ph"><img src="images/app/app-phone-home.jpg" alt="Alcanza Trade app on a phone: home screen with enquiries and follow-ups" loading="lazy" decoding="async"></div></div>
  </div>
  <ul class="appx-pts">{''.join(f'<li>{ico(i)}<span><b>{h}</b>{t}</span></li>' for i, h, t in [('track', '19 tracked steps', 'From PO to delivery, each with date and place.'), ('doc', 'Photos and documents', 'Loading photos, lab reports and BL on each step.'), ('user', 'One shared view', 'Our team and partners see the same timeline.')])}</ul>
  <p class="appx-note">Screens shown with sample records.</p>
</div></section>

<section class="band" id="why"><div class="wrap">
  <div class="sh row"><div><span class="kick">Why Alcanza</span><h2>Clear terms, checked product, documents on time</h2></div><p class="lede">Four promises we keep on every order, starting with buyers we can serve in person: the UAE first, then other Gulf and Asian markets.</p></div>
  <div class="wy">{''.join(f'<div class="wy-i"><span class="wy-n">0{i + 1}</span><i>{ico(k)}</i><h3>{a}</h3><p>{b}</p></div>' for i, (k, a, b) in enumerate(WHY))}</div>
  <div class="mkband"><img data-px="40" loading="lazy" decoding="async" src="images/b-hero-ship.jpg" alt="Container ship guided by tugs out of port"><div class="mk-in"><h3>Where we're focused first</h3><ol class="mk-road">{''.join(f'<li class="{"on" if i == 0 else ""}"><b>{a}</b><span>{b}</span></li>' for i, (a, b) in enumerate(MK))}</ol></div></div>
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
      <div><i>{ico('phone')}</i><span><small>WhatsApp and phone</small><a href="{WA}">+91 85908 48025</a></span></div>
      <div><i>{ico('pin')}</i><span><small>Offices</small><span>Dubai, UAE<br>{ADDR}</span></span></div>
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
        <p class="freq">* Required. Give us a phone number or an email, or both, so we can reply.</p>
        <label class="f">Your name *<input name="name" required maxlength="120" autocomplete="name"></label>
        <label class="f">Company or shop<input name="company" maxlength="160" autocomplete="organization"></label>
        <label class="f">Country or city *<input name="country" required maxlength="80" placeholder="e.g. UAE, or Kochi"></label>
        <label class="f">Phone or WhatsApp<input name="phone" type="tel" maxlength="40" autocomplete="tel" placeholder="+971 … or +91 …"></label>
        <label class="f full">Email<input name="email" type="email" maxlength="160" autocomplete="email"></label>
        <label class="f">Product *<select id="q-product" name="product" required><option value="">Choose a product</option><optgroup label="Spices, nuts and produce">{''.join(f'<option>{html.escape(p[0])}</option>' for p in P)}</optgroup><optgroup label="Food packaging">{''.join(f'<option>{html.escape(x)}</option>' for x in ['Plastic food containers', 'Aluminium foil containers', 'Paper food packaging'] + ['Food container ' + z[0] for z in SIZES])}</optgroup><optgroup label="Product categories">{"".join(f"<option>{html.escape(c[1])}</option>" for c in CATS)}</optgroup><optgroup label="Also on request">{''.join(f'<option>{html.escape(m)}</option>' for m in MORE)}</optgroup><option value="__other">Something else</option></select></label>
        <label class="f full other-only" hidden>Which product? *<input name="product_other" maxlength="160" placeholder="e.g. Teja S17 dried red chilli, 5 kg packs"></label>
        <label class="f">Quantity<input name="quantity" maxlength="80" placeholder="e.g. 1 × 40ft, or 50 kg a week"></label>
        <label class="f exp-only">Delivery terms<select name="incoterm"><option value="">Not sure yet</option><option>FOB</option><option>CFR</option><option>CIF</option></select></label>
        <label class="f exp-only">Destination port<input name="port" maxlength="120" placeholder="e.g. Jebel Ali"></label>
        <label class="f full">Requirements<textarea name="message" maxlength="3900" placeholder="Grade, packing, specifications, target price, delivery date"></textarea></label>
        <input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button class="btn red" type="submit">Send request <span class="ar">→</span></button>
        <p id="msg" role="status"></p>
      </form>
      <div class="qdone" id="qdone" tabindex="-1" hidden>
        <div class="qd-ic" aria-hidden="true"><svg viewBox="0 0 52 52"><circle cx="26" cy="26" r="24"/><path d="M15 27l7 7 15-16"/></svg></div>
        <h3 class="qd-name">Thank you.</h3>
        <p>Your request has reached the Alcanza trade desk. Our team has been notified by email.</p>
        <p class="qd-mail"></p>
        <div class="qd-sum"></div>
        <ol class="qd-next"><li><b>Today</b><span>We review your product, grade and quantity.</span></li><li><b>Within one working day</b><span>You get a price, terms and lead time.</span></li><li><b>After you confirm</b><span>Your order is tracked step by step in Alcanza Trade.</span></li></ol>
        <div class="ctas"><a class="btn red qd-wa" href="{WA}" target="_blank" rel="noopener">Chat on WhatsApp now</a><button class="btn line qd-again" type="button">Send another request</button></div>
      </div>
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
  <h2>Ready to source your next container or Kerala order?</h2>
  <div class="ctas"><a class="btn white" href="#contact">Request a quote <span class="ar">→</span></a><a class="btn line" style="color:#fff" href="{WA}">WhatsApp us</a></div>
</div></section>
'''

# ---------------- about ----------------
about = f'''<section class="ptitle">
  <img src="images/port.jpg" alt="" fetchpriority="high">
  <div class="wrap"><p class="crumb"><a href="./">Home</a> / About us</p><h1>About Alcanza Global Exim</h1><p class="lede">An export and import house connecting India's growers with buyers in the Gulf and beyond, and a wholesale distributor across Kerala.</p></div>
</section>

<section class="band"><div class="wrap split">
  <div>
    <span class="kick">Who we are</span>
    <h2>Rooted in Kerala, trading from Dubai</h2>
    <p class="lede">Alcanza Global Exim LLP is an India-registered export and import company. Our office in Thiruvananthapuram works with farmers, processors and manufacturers across India, and runs our Kerala distribution. Our Dubai office looks after buyers in the UAE and the wider Gulf.</p>
    <p class="lede">We are a general exporter. Today we ship dried red chilli, black pepper, coconut, cashew kernels, onion and food packaging, and we source to order across rice and pulses, FMCG, computer peripherals and electronics, industrial goods, textiles and home goods. Every product is bought to specification and checked against a sample before it ships.</p>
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
    <div class="cd"><div class="ic">{ico('ship')}</div><h3>Export from India</h3><p>Food, agri, consumer, electronic and industrial goods on FOB, CFR or CIF terms, with full export documents.</p></div>
    <div class="cd"><div class="ic">{ico('import')}</div><h3>Import into the UAE</h3><p>Indian goods brought into the UAE and cleared through customs for trade buyers.</p></div>
    <div class="cd"><div class="ic">{ico('van')}</div><h3>Kerala distribution</h3><p>Wholesale food products and FMCG for supermarkets, stores, hotels and caterers across Kerala.</p></div>
    <div class="cd"><div class="ic">{ico('track')}</div><h3>Order tracking</h3><p>Every order tracked in 19 steps in our Alcanza Trade app, with photos and videos. <a href="./#tracking">See how</a></p></div>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <div class="sh"><span class="kick">Our journey</span><h2>Where we are now</h2><p class="lede">We are a young company and say so plainly. Here is where things stand.</p></div>
  <ol class="tl">
    <li><b>2026</b><p>Alcanza Global Exim LLP set up, with offices in Dubai and Thiruvananthapuram.</p></li>
    <li><b>Now</b><p>Export registrations in process. Alcanza Trade tracking app built and in use.</p></li>
    <li><b>Kerala</b><p>Wholesale distribution of food products and FMCG starting from our Thiruvananthapuram office.</p></li>
    <li><b>Jan 2027</b><p>First export container planned for the UAE, then Oman, Qatar and Malaysia.</p></li>
  </ol>
</div></section>

<section class="band"><div class="wrap">
  <div class="sh"><span class="kick">Our team</span><h2>Six co-founders</h2><p class="lede">The people behind Alcanza, in Dubai and Kerala.</p></div>
  <div class="team">{''.join(f'<div class="tm"><span class="av">{"".join(w[0] for w in n.split()[:2])}</span><b>{n}</b><span>{t}</span></div>' for n, t in [('Shafeq Mohammed', 'CEO & Co-Founder'), ('Joel Rajesh K', 'CFO & Co-Founder'), ('Praveen S', 'CTO & Co-Founder'), ('Abhimanyu Ani', 'COO & Co-Founder'), ('Ciril John', 'CCO & Co-Founder'), ('Paul P Joy', 'CLO & Co-Founder · Regional distribution, food products & FMCG')])}</div>
</div></section>

<section class="band alt"><div class="wrap">
  <div class="sh"><span class="kick">Our offices</span><h2>Two offices, one team</h2></div>
  <div class="offices">
    <div class="off"><div class="oi"><img loading="lazy" decoding="async" src="images/dubai-creek.jpg" alt="Dhows moored on Dubai Creek"></div><div class="t"><small>United Arab Emirates</small><h3>Dubai</h3><p>Buyer relations across the Gulf and imports into the UAE.</p></div></div>
    <div class="off"><div class="oi"><img loading="lazy" decoding="async" src="images/b-note-coconut.jpg" alt="Green coconuts on a palm"></div><div class="t"><small>India</small><h3>Thiruvananthapuram (Trivandrum), Kerala</h3><p>{ADDR}. Sourcing, quality checks, export documents and Kerala distribution.</p></div></div>
  </div>
  <p class="lede" style="margin-top:26px">Email <a href="mailto:sales@alcanzaglobalexim.com">sales@alcanzaglobalexim.com</a> or WhatsApp <a href="{WA}">+91 85908 48025</a>.</p>
</div></section>

<section class="cta"><div class="wrap">
  <h2>Ready to source your next container or Kerala order?</h2>
  <a class="btn white" href="./#contact">Request a quote <span class="ar">→</span></a>
</div></section>'''

# ---------------- gallery ----------------
G = [
 ('hero', 'Container terminal at night', 'export'), ('b-hero-ship', 'Container ship guided out of port by tugs', 'export'), ('export', 'Container vessel at the terminal', 'export'),
 ('port', 'Loading under the gantry cranes', 'export'), ('ship-sea', 'Cargo ship at sea', 'export'),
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
  <img src="images/container-yard.jpg" alt="" fetchpriority="high">
  <div class="wrap"><p class="crumb"><a href="./">Home</a> / Gallery</p><h1>Export and import shipments</h1><p class="lede">From the farms of Kerala and Andhra Pradesh to the port, and from the port to our buyers' warehouses.</p></div>
</section>
<section class="band"><div class="wrap">
  <div class="filters" role="group" aria-label="Filter photos"><button type="button" data-f="all" aria-pressed="true">All</button>{''.join(f'<button type="button" data-f="{k}" aria-pressed="false">{v}</button>' for k, v in CAT.items())}</div>
  <div class="grid" id="grid">{items}</div>
  
</div></section>
<section class="cta"><div class="wrap">
  <h2>Want to see your order at every step?</h2>
  <a class="btn white" href="./#tracking">How we track orders <span class="ar">→</span></a>
</div></section>
<dialog class="lb" aria-label="Photo viewer"><img id="lbimg" alt=""><p id="lbcap"></p><div class="lbx"><button type="button" id="lbp" aria-label="Previous photo">←</button><button type="button" id="lbc">Close</button><button type="button" id="lbn" aria-label="Next photo">→</button></div></dialog>'''

pages = {
 'index.html': page('home', 'Alcanza Global Exim · General exporter from India to the Gulf and Asia', 'Alcanza Global Exim LLP is a general exporter from India: spices, nuts, produce, coconut products, rice and pulses, FMCG, food packaging, computer peripherals, electronics and industrial goods on FOB, CFR and CIF terms, imports into the UAE, and distributes across Kerala. Every order tracked in 19 steps.', home),
 'about.html': page('about', 'About us · Alcanza Global Exim', 'About Alcanza Global Exim LLP: general export and import of Indian goods and Kerala distribution, with offices in Dubai and Thiruvananthapuram.', about),
 'gallery.html': page('gallery', 'Gallery · Alcanza Global Exim', 'Photos of export and import shipments, warehouse and distribution, and the goods Alcanza Global Exim trades.', gallery),
}
# ---------------- product detail pages (Shafeq 2026-12-21) ----------------
CHECKS_SPICE = ['Moisture', 'Aflatoxin and ochratoxin', 'Pesticide residues', 'Foreign matter and damaged pieces']
PD = [
 dict(slug='dried-red-chilli', name='Dried red chilli', hs='0904 21', img='b-chilli', alt='A pile of dried red chillies',
      gal=[('chilli-drying', 'Red chillies drying in the sun'), ('chilli-plant', 'Red chillies on the plant'), ('chilli', 'Dried red chillies close up')],
      lede='Whole dried red chilli from Guntur and Byadgi, the two best-known chilli belts of South India, sorted by variety and heat.',
      about=['We buy dried red chilli straight from aggregators and cold stores in Guntur, Andhra Pradesh, and Byadgi, Karnataka. Each lot is matched to the variety, colour and heat your market asks for.',
             'Chilli can ship with or without stems. Before a container is stuffed, a sample from the actual lot goes to an accredited lab, and the report travels with your documents.'],
      grades=[('Teja S17', 'Very hot, bright red. Popular for chilli powder, sauces and oleoresin.'), ('334 (Sannam)', 'Medium heat, good colour. An all-purpose kitchen chilli.'), ('Byadgi', 'Deep red with low heat, bought mainly for colour.')],
      facts=[('Origin', 'Guntur, Andhra Pradesh · Byadgi, Karnataka'), ('Forms', 'With stem or stemless'), ('Packing', 'Loose-packed, pressed bales or bags to your spec'), ('Terms', 'FOB, CFR or CIF')],
      checks=CHECKS_SPICE + ['Colour and pungency'], uses=['Spice traders and wholesalers', 'Chilli powder and masala makers', 'Sauce and food manufacturers', 'Supermarkets']),
 dict(slug='black-pepper', name='Black pepper', hs='0904 11', img='b-pepper', alt='Whole black peppercorns',
      gal=[('pepper', 'Black peppercorns close up'), ('spices', 'Open sacks of spices in a market'), ('b-spices', 'Whole spices')],
      lede='Whole black pepper from the Malabar coast of Kerala and from Karnataka, graded by bulk density.',
      about=['Kerala is the original home of black pepper. We source whole black pepper from growers and traders in Kerala and Karnataka and grade it by bulk density, the main measure buyers use to compare lots.',
             'Garbled grades such as Malabar MG1 and Tellicherry TGSEB are available on request. Every lot is cleaned, checked against your sample and tested before shipment.'],
      grades=[('By bulk density', 'Lots offered by grams per litre, to match your spec.'), ('Malabar MG1', 'Malabar Garbled grade 1, on request.'), ('Tellicherry TGSEB', 'Extra bold berries, on request.')],
      facts=[('Origin', 'Kerala and Karnataka'), ('Form', 'Whole, cleaned'), ('Packing', 'Bags to your spec, e.g. 25 kg or 50 kg'), ('Terms', 'FOB, CFR or CIF')],
      checks=CHECKS_SPICE + ['Bulk density and light berries'], uses=['Spice importers and wholesalers', 'Grinders and blenders', 'Food manufacturers', 'Supermarkets']),
 dict(slug='coconut', name='Coconut', hs='0801 19', img='b-coconut-shells', alt='Husked coconuts with coir',
      gal=[('coconut-farm', 'Coconut palms on a farm in Kerala'), ('coconuts-brown', 'Brown mature coconuts'), ('coconut', 'Coconuts')],
      lede='Semi-husked mature coconuts from Kerala, Karnataka and Tamil Nadu, packed in mesh bags and shipped by the container.',
      about=['Semi-husked coconuts keep a tuft of husk on top, which protects the eyes and helps the nut keep longer in transit. They suit retail shelves, kitchens and food processors.',
             'We buy mature nuts from farms and traders across South India, sort them by size and weight, and reject cracked or sprouting nuts before packing.'],
      grades=[('By size and weight', 'Nuts sorted by weight bands to your spec.'), ('Mature, semi-husked', 'Brown nuts with the top tuft of husk.')],
      facts=[('Origin', 'Kerala, Karnataka and Tamil Nadu'), ('Form', 'Semi-husked, mature'), ('Packing', 'Mesh bags, by the container'), ('Terms', 'FOB, CFR or CIF')],
      checks=['Size and weight', 'Maturity and water content', 'No cracks, mould or sprouting', 'Count per bag'], uses=['Supermarkets and retail chains', 'Fruit and vegetable wholesalers', 'Restaurants and caterers', 'Food processors']),
 dict(slug='cashew-kernels', name='Cashew kernels', hs='0801 32', img='cashew', alt='Whole white cashew kernels',
      gal=[('b-spices', 'Whole spices and nuts'), ('warehouse', 'Warehouse with stacked goods'), ('container-yard', 'Containers at a port')],
      lede='White whole cashew kernels and splits from Kollam, Kerala, the home of Indian cashew processing.',
      about=['Whole cashew kernels are graded by size: the number in the grade is roughly how many kernels make up one pound, so W180 is the largest and W450 the smallest.',
             'We work with processors in Kollam. Kernels are vacuum-packed to keep them fresh and are checked for moisture, breakage and pests before they ship.'],
      grades=[('W180', 'King size, the largest whole kernels.'), ('W240', 'Large whole kernels.'), ('W320', 'The most traded whole grade.'), ('W450', 'Smaller whole kernels, good value.'), ('Splits and pieces', 'For bakery, sweets and cooking.')],
      facts=[('Origin', 'Kollam, Kerala'), ('Form', 'White whole kernels, splits and pieces'), ('Packing', 'Vacuum-packed tins or pouches, 2 × 10 kg cartons'), ('Terms', 'FOB, CFR or CIF')],
      checks=['Moisture', 'Grade count and breakage', 'Colour', 'Insects and foreign matter'], uses=['Dry fruit importers and wholesalers', 'Bakeries and sweet makers', 'Supermarkets', 'Food manufacturers']),
 dict(slug='onion', name='Onion', hs='0703 10', img='onion', alt='A pile of red onions',
      gal=[('truck-road', 'A truck on the road'), ('container-yard', 'Containers at a port'), ('forklift-warehouse', 'Forklift in a warehouse')],
      lede='Fresh red onion from Nashik, Maharashtra and Karnataka, sized and packed in mesh bags for the container.',
      about=['Nashik is India\'s largest onion market. We buy fresh red onion by size, cure it, and sort out soft, sprouted or damaged bulbs before packing.',
             'Onion ships in ventilated or reefer containers so it arrives firm. Sizes and bag weights are set to your market.'],
      grades=[('40–60 mm', 'Medium bulbs, the standard size for most markets.'), ('55 mm and above', 'Large bulbs, on request.')],
      facts=[('Origin', 'Nashik, Maharashtra and Karnataka'), ('Form', 'Fresh red onion, cured'), ('Packing', 'Mesh bags of 10, 25 or 50 kg, by the container'), ('Terms', 'FOB, CFR or CIF')],
      checks=['Size', 'Firmness and dry skin', 'No sprouting or rot', 'Bag weight'], uses=['Fruit and vegetable wholesalers', 'Supermarkets', 'Hotels and restaurants', 'Food processors']),
 dict(slug='plastic-food-containers', name='Plastic food containers', hs='', kind='Packaging', img='pack-containers', alt='Clear plastic takeaway containers with lids',
      gal=[('van-loading', 'Goods being loaded into a van'), ('warehouse', 'Warehouse with stacked goods')],
      lede='Round and rectangular takeaway containers with lids, in the RO and RE size series, for kitchens, caterers and takeaway.',
      about=['Clear plastic containers with lids, for takeaway, cloud kitchens, caterers and food retail. Each size comes with a matching lid.',
             'We supply them across Kerala through our distribution and can quote larger quantities for export.'],
      grades=None, sizes=True,
      facts=[('Shapes', 'Round (RO) and rectangular (RE)'), ('Sizes', 'RO16, RO24, RE12, RE16, RE24, RE28, RE32, RE38'), ('Supply', 'Kerala distribution and export')],
      checks=['Size and lid fit', 'Clarity and finish', 'Carton count'], uses=['Restaurants and takeaways', 'Cloud kitchens', 'Caterers', 'Bakeries and sweet shops']),
 dict(slug='aluminium-foil-containers', name='Aluminium foil containers', hs='', kind='Packaging', img='pack-foil', alt='Aluminium foil food containers',
      gal=[('van-loading', 'Goods being loaded into a van'), ('warehouse', 'Warehouse with stacked goods')],
      lede='Aluminium foil containers with lids, and foil rolls, for kitchens, caterers and takeaway.',
      about=['Foil containers hold heat, go into the oven and stack well, which is why caterers and takeaways use them for hot food.',
             'We supply foil containers and rolls across Kerala through our distribution. Tell us the sizes you use and we will quote.'],
      grades=None,
      facts=[('Range', 'Foil containers with lids, foil rolls'), ('Supply', 'Kerala distribution and export')],
      checks=['Size and lid fit', 'Foil gauge', 'Carton count'], uses=['Restaurants and takeaways', 'Caterers', 'Cloud kitchens', 'Bakeries']),
 dict(slug='paper-food-packaging', name='Paper food packaging', hs='', kind='Packaging', img='pack-paper', alt='Kraft paper food boxes and bags',
      gal=[('van-loading', 'Goods being loaded into a van'), ('warehouse', 'Warehouse with stacked goods')],
      lede='Paper cups, kraft boxes, bowls and bags, and food-wrapping paper.',
      about=['Paper packaging for food service and retail: cups, kraft boxes, bowls, bags and wrapping paper.',
             'We supply it across Kerala through our distribution. Tell us the items and sizes you need and we will quote.'],
      grades=None,
      facts=[('Range', 'Cups, kraft boxes, bowls, bags, wrapping paper'), ('Supply', 'Kerala distribution and export')],
      checks=['Size and print', 'Food-grade material', 'Carton count'], uses=['Cafés and bakeries', 'Restaurants and takeaways', 'Cloud kitchens', 'Shops and supermarkets']),
]
PD_BY = {d['name']: d for d in PD}
PD_FILE = lambda d: f"product-{d['slug']}.html"
PD_ALIAS = {'Plastic food containers': 'plastic-food-containers', 'Aluminium': 'aluminium-foil-containers', 'Paper': 'paper-food-packaging'}

PDX = {
 'dried-red-chilli': dict(season='Main harvest January to April. Cold-stored stock ships all year.', load='About 14 MT in a 40 ft high-cube container, loose-packed or in bales.',
    packs=[('Loose-packed', 'Bags packed tight by hand, the usual way for whole chilli.'), ('Pressed bales', 'Machine-pressed bales that fit more into a container.'), ('Your brand', 'Printed bags or cartons to your label on request.')],
    specs=[('Variety', 'Teja S17, 334 or Byadgi, as ordered'), ('Stem', 'With stem or stemless'), ('Moisture', 'Tested in the lab report'), ('Aflatoxin and pesticides', 'Tested to your market rules'), ('Broken and discoloured pods', 'Agreed per order'), ('Colour and heat', 'ASTA colour and pungency on request')]),
 'black-pepper': dict(season='Harvest December to March. Stock ships all year.', load='About 13 to 14 MT in a 20 ft container, in 25 or 50 kg bags.',
    packs=[('PP or jute bags', '25 kg or 50 kg bags, the trade standard.'), ('Lined bags', 'Bags with an inner liner to keep moisture out.'), ('Retail packs', 'Smaller packs to your label on request.')],
    specs=[('Grade', 'By bulk density (grams per litre), or MG1 / TGSEB'), ('Moisture', 'Tested in the lab report'), ('Light berries and pinheads', 'Agreed per order'), ('Extraneous matter', 'Cleaned before packing'), ('Aflatoxin and pesticides', 'Tested to your market rules'), ('Steam sterilised', 'On request')]),
 'coconut': dict(season='Harvested all year round in South India.', load='Shipped by the container in ventilated or reefer boxes; count per container depends on nut size.',
    packs=[('Mesh bags', 'Breathable bags, the standard for fresh coconut.'), ('By count', 'A fixed number of nuts per bag, to your spec.'), ('Your label', 'Bag tags with your brand on request.')],
    specs=[('Type', 'Semi-husked, mature brown nuts'), ('Size and weight', 'Sorted to weight bands you choose'), ('Water content', 'Mature nuts with water inside'), ('Defects', 'No cracks, mould or sprouting'), ('Count per bag', 'Agreed per order'), ('Container', 'Ventilated or reefer')]),
 'cashew-kernels': dict(season='Processed all year in Kollam.', load='About 700 cartons of 2 × 10 kg (around 15.9 MT) in a 20 ft container.',
    packs=[('Vacuum tins', 'Two 10 kg tins in a carton, flushed to keep kernels fresh.'), ('Vacuum pouches', 'Two 10 kg pouches in a carton.'), ('Retail packs', 'Smaller packs to your label on request.')],
    specs=[('Grade', 'W180, W240, W320, W450, splits or pieces'), ('Colour', 'White whole kernels, or scorched grades on request'), ('Moisture', 'Tested before packing'), ('Broken kernels', 'Within the grade limits'), ('Insects and foreign matter', 'Checked before packing'), ('Packing', 'Vacuum or nitrogen flushed')]),
 'onion': dict(season='Rabi crop March to May stores until October; Kharif crop October to December.', load='About 28 to 29 MT in a 40 ft reefer container, in mesh bags.',
    packs=[('Mesh bags', '10, 25 or 50 kg bags that let the onion breathe.'), ('Cartons', 'Cartons for retail buyers on request.'), ('Your label', 'Bag tags with your brand on request.')],
    specs=[('Variety', 'Red onion'), ('Size', '40–60 mm, or 55 mm and above'), ('Skin and firmness', 'Cured, dry skin, firm bulbs'), ('Defects', 'No sprouting, rot or damage'), ('Bag weight', 'Checked at packing'), ('Container', 'Ventilated or reefer')]),
 'plastic-food-containers': dict(season='Supplied all year.', load='Sold by the carton in Kerala; export by the container.',
    packs=[('Cartons', 'Containers and lids packed in cartons by size.'), ('Mixed orders', 'Mix sizes in one order for your kitchen.'), ('Bulk', 'Larger quantities quoted for export.')],
    specs=[('Shapes', 'Round (RO) and rectangular (RE)'), ('Sizes', 'RO16 to RE38'), ('Lids', 'Matching lids for each size'), ('Clarity', 'Clear, food-grade plastic'), ('Use', 'Hot and cold takeaway'), ('Carton count', 'Confirmed with the quote')]),
 'aluminium-foil-containers': dict(season='Supplied all year.', load='Sold by the carton in Kerala; export by the container.',
    packs=[('Cartons', 'Containers and lids packed in cartons by size.'), ('Foil rolls', 'Kitchen and catering rolls.'), ('Bulk', 'Larger quantities quoted for export.')],
    specs=[('Range', 'Foil containers with lids, foil rolls'), ('Use', 'Oven, hot food and takeaway'), ('Lids', 'Board or foil lids'), ('Gauge', 'Confirmed with the quote'), ('Material', 'Food-grade aluminium'), ('Carton count', 'Confirmed with the quote')]),
 'paper-food-packaging': dict(season='Supplied all year.', load='Sold by the carton in Kerala; export by the container.',
    packs=[('Cartons', 'Cups, boxes and bowls packed by size.'), ('Printed', 'Your logo printed on larger orders.'), ('Bulk', 'Larger quantities quoted for export.')],
    specs=[('Range', 'Cups, kraft boxes, bowls, bags, wrapping paper'), ('Material', 'Food-grade paper and board'), ('Print', 'Plain or printed'), ('Sizes', 'Confirmed with the quote'), ('Use', 'Hot and cold food and drinks'), ('Carton count', 'Confirmed with the quote')]),
}
EXPORT_DOCS = ['Commercial invoice', 'Packing list', 'Bill of lading', 'Certificate of origin', 'Phytosanitary certificate', 'Lab report', 'Fumigation certificate where required']


def pd_extra(d):
    x = PDX[d['slug']]; pk = d.get('kind') == 'Packaging'
    q = urllib.parse.quote(d['name'])
    faq = [('Can I see a sample first?', 'Yes. We send a sample from the lot we plan to ship, so you can check it before you confirm.' if not pk else 'Yes. We can send sample pieces of each size before you order.'),
           ('What are your payment terms?', '30% advance and 70% against a scanned bill of lading. Letters of credit for repeat buyers.' if not pk else 'For Kerala orders, payment on delivery or agreed credit for regular stockists. Export on the same terms as our other goods.'),
           ('Which delivery terms do you quote?', 'FOB, CFR or CIF from the Indian port nearest the origin, such as Cochin, Chennai or Nhava Sheva.' if not pk else 'Delivered to your shop or kitchen across Kerala, or FOB, CFR or CIF for export.'),
           ('How do I follow my order?', 'Every order is tracked in 19 steps in our Alcanza Trade app, with dates and photos, until it reaches you.'),
           ('How fast do you reply?', 'Within one working day, on WhatsApp or email.')]
    steps = ''.join(f'<li><span>{i + 1:02d}</span><b>{h}</b><small>{t}</small></li>' for i, (h, t) in enumerate(STEPS))
    return f"""<section class="band pd-glance"><div class="wrap"><div class="pd-gl">
  <div><span class="ic">{ico('leaf' if not pk else 'box')}</span><b>Season</b><p>{x['season']}</p></div>
  <div><span class="ic">{ico('ship')}</span><b>Container load</b><p>{x['load']}</p></div>
  <div><span class="ic">{ico('check')}</span><b>Sample first</b><p>Checked against your sample before it ships.</p></div>
  <div><span class="ic">{ico('track')}</span><b>Tracked</b><p>19 steps with dates and photos in our Trade app.</p></div>
</div></div></section>
<section class="band"><div class="wrap pd-two">
  <div class="pd-box"><span class="kick">Specifications</span><h2>What we agree with you</h2><table class="pd-spec"><tbody>{''.join(f'<tr><th>{a}</th><td>{b}</td></tr>' for a, b in x['specs'])}</tbody></table><p class="pd-note">Exact limits are written into your contract and checked in the lab report.</p></div>
  <div class="pd-box"><span class="kick">Packing</span><h2>Packing options</h2><div class="pd-packs">{''.join(f'<div><b>{a}</b><p>{b}</p></div>' for a, b in x['packs'])}</div></div>
</div></section>
<section class="band pd-flow"><div class="wrap"><div class="sh row"><div><span class="kick">How to order</span><h2>From enquiry to delivery</h2></div><a class="btn red" href="./?product={q}{'&amp;type=local' if pk else ''}#contact">Start with a quote <span class="ar">→</span></a></div>
  <ol class="pd-steps">{steps}</ol></div></section>
{'' if pk else f'<section class="band"><div class="wrap pd-two"><div class="pd-box"><span class="kick">Documents</span><h2>Papers with every shipment</h2><ul class="pd-list">' + ''.join(f'<li>{ico("doc")}<span>{t}</span></li>' for t in EXPORT_DOCS) + '</ul></div><div class="pd-box"><span class="kick">Markets</span><h2>Where we ship</h2><ul class="pd-list">' + ''.join(f'<li>{ico("pin")}<span><b>{m}</b> · {t}</span></li>' for m, t in MK) + '<li>' + ico('pin') + '<span><b>Your market</b> · Ask us about other countries</span></li></ul></div></div></section>'}
<section class="band pd-faq"><div class="wrap"><div class="sh"><span class="kick">Questions</span><h2>Buying {d['name'].lower()}: common questions</h2></div>
  <div class="pd-qs">{''.join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a, b in faq)}</div></div></section>"""


def pd_body(d):
    q = urllib.parse.quote(d['name'])
    pk = d.get('kind') == 'Packaging'
    quote = f'./?product={q}{"&amp;type=local" if pk else ""}#contact'
    facts = ([('HS code', d['hs'])] if d['hs'] else []) + d['facts']
    gal = ''.join(f'<img loading="lazy" decoding="async" src="images/{i}.jpg" alt="{a}">' for i, a in d['gal'])
    grades = ''
    if d.get('grades'):
        grades = f'''<section class="band pd-gr"><div class="wrap"><div class="sh"><span class="kick">Grades</span><h2>Grades we supply</h2></div>
  <div class="pd-cards">{''.join(f'<div class="pd-card"><h3>{g}</h3><p>{t}</p></div>' for g, t in d['grades'])}</div></div></section>'''
    if d.get('sizes'):
        grades = f'''<section class="band pd-gr"><div class="wrap"><div class="sh"><span class="kick">Sizes</span><h2>Container sizes</h2></div>
  <div class="pd-cards sz">{''.join(f'<div class="pd-card"><h3>{c}</h3><p>{sh}, {oz} ({ml})</p></div>' for c, sh, oz, ml in SIZES)}</div></div></section>'''
    others = ''.join(f'<a class="pd-o" href="{PD_FILE(o)}"><img loading="lazy" decoding="async" src="images/{o["img"]}.jpg" alt=""><span>{o["name"]}</span></a>' for o in PD if o is not d)
    return f'''<section class="ptitle pd-title">
  <img src="images/{d['img']}.jpg" alt="" fetchpriority="high">
  <div class="wrap"><p class="crumb"><a href="./">Home</a> / <a href="./#products">Products</a> / {d['name']}</p><span class="pd-tag">{'Food packaging' if pk else 'HS ' + d['hs']}</span><h1>{d['name']}</h1><p class="lede">{d['lede']}</p>
  <div class="pd-cta"><a class="btn red" href="{quote}">Get a quote <span class="ar">→</span></a><a class="btn line" href="{WA}">WhatsApp us</a></div></div>
</section>
<section class="band"><div class="wrap pd-top">
  <div class="pd-media"><img class="pd-main" loading="eager" src="images/{d['img']}.jpg" alt="{d['alt']}"><div class="pd-thumbs">{gal}</div></div>
  <div class="pd-info"><span class="kick">About this product</span><h2>{d['name']} from Alcanza</h2>{''.join(f'<p>{x}</p>' for x in d['about'])}
    <dl class="pd-facts">{''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in facts)}</dl></div>
</div></section>
{grades}
{pd_extra(d)}
<section class="band pd-qc"><div class="wrap pd-two">
  <div class="pd-box"><span class="kick">Quality</span><h2>What we check before it ships</h2><ul class="pd-list">{''.join(f'<li>{ico("check")}<span>{c}</span></li>' for c in d['checks'])}</ul></div>
  <div class="pd-box"><span class="kick">{'Who buys it' if True else ''}</span><h2>Who we supply</h2><ul class="pd-list">{''.join(f'<li>{ico("check")}<span>{c}</span></li>' for c in d['uses'])}</ul>
  {'' if pk else '<p class="pd-note">Each export shipment comes with a commercial invoice, packing list, certificate of origin, phytosanitary certificate and lab report, and is tracked in 19 steps in our Alcanza Trade app.</p>'}</div>
</div></section>
<section class="cta"><div class="wrap">
  <h2>Ready to order {d['name'].lower()}?</h2>
  <a class="btn white" href="{quote}">Get a quote <span class="ar">→</span></a>
</div></section>
<section class="band pd-more"><div class="wrap"><div class="sh row"><div><span class="kick">More products</span><h2>Other products we supply</h2></div><a class="lk" href="./#products">All products <span class="ar">→</span></a></div>
  <div class="pd-others">{others}</div></div></section>'''


for d in PD:
    pages[PD_FILE(d)] = page('product', f"{d['name']} · Alcanza Global Exim", f"{d['name']} from Alcanza Global Exim LLP: {d['lede']}", pd_body(d))


for name, txt in pages.items():
    assert '{' + '{' not in txt
    open(os.path.join(ROOT, name), 'w').write(txt)
    print('wrote', name, len(txt), 'video' if HAS_VIDEO else 'photos')
