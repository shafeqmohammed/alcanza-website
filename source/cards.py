"""Digital visiting cards for the Alcanza team.

Run from the repo root:  python3 -I source/cards.py
Writes card/<slug>/index.html, card/<slug>/<slug>.vcf, card/<slug>/qr.svg and card/index.html.
The card/ folder is self-contained (relative links only), so it can be served as the
root of card.alcanzaglobalexim.com or as /card/ under the main site.
"""
import html, os, re, sys
from urllib.parse import quote

import segno  # pip install segno

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "card")
BASE = "https://card.alcanzaglobalexim.com"
SITE = "https://alcanzaglobalexim.com"
COMPANY = "Alcanza Global Exim LLP"
ADDRESS = ["Jesus Tower, TC 2/3990, First Floor", "Pullannivila, Thundathil P.O., Kariavattom",
           "Trivandrum, Kerala 695581, India"]
MAPS = "https://www.google.com/maps/search/?api=1&query=" + "Jesus+Tower+Kariavattom+Trivandrum+Kerala+695581"
CO_PHONE = "+91 85908 48025"  # company phone & WhatsApp (from Shafeq's live card, 2026-12-15)
CO_EMAIL = "sales@alcanzaglobalexim.com"

# Fill in title / phone / email for each person. Empty fields fall back to company contacts.
TEAM = [
    dict(slug="shafeq", name="Shafeq Mohammed", title="CEO & Co-Founder",
         phone="+91 89515 43410", email="shafeq.m@alcanzaglobalexim.com"),
    dict(slug="abhimanyu", name="Abhimanyu Ani", title="COO & Co-Founder", phone="+91 99465 60701", email="abhimanyu.a@alcanzaglobalexim.com"),
    dict(slug="joel", name="Joel Rajesh K", title="CFO & Co-Founder", phone="+91 76759 91956", email="joel.rk@alcanzaglobalexim.com"),
    dict(slug="praveen", name="Praveen S", title="CTO & Co-Founder", phone="+91 81138 62772", email="praveen.s@alcanzaglobalexim.com"),
    dict(slug="ciril", name="Ciril John", title="CCO & Co-Founder", phone="+973 3660 4950", email="ciril.j@alcanzaglobalexim.com"),
    dict(slug="paul", name="Paul P Joy", title="CLO & Co-Founder", phone="+91 94978 77604", email="paul.pj@alcanzaglobalexim.com"),
]

LOGO = open(os.path.join(ROOT, "source", "logo.svg")).read()
ICON = open(os.path.join(ROOT, "source", "icon.svg")).read()


def logo_white():
    s = LOGO.replace('fill="#14171f"', 'fill="#ffffff"')
    return re.sub(r'width="\d+" height="\d+"', 'class="logo" role="img" aria-label="Alcanza Global Exim"', s, count=1)


def digits(p):
    return re.sub(r"\D", "", p)


def initials(name):
    parts = [w for w in name.split() if len(w) > 1 or w.isalpha()]
    return (parts[0][0] + parts[-1][0]).upper() if len(parts) > 1 else parts[0][:2].upper()


def vcf(p, phone, email):
    first, *rest = p["name"].split()
    last = " ".join(rest)
    lines = ["BEGIN:VCARD", "VERSION:3.0", f"N:{last};{first};;;", f"FN:{p['name']}", f"ORG:{COMPANY}"]
    if p["title"]:
        lines.append(f"TITLE:{p['title']}")
    if p["phone"]:
        lines.append(f"TEL;TYPE=CELL,VOICE:{p['phone']}")
    lines += [f"TEL;TYPE=WORK,VOICE:{CO_PHONE}", f"EMAIL;TYPE=WORK:{email}",
              f"EMAIL;TYPE=INTERNET:{ALIAS[p['slug']]}@alcanzaglobalexim.com",
              f"URL:{SITE}", f"URL;TYPE=Card:{BASE}/{p['slug']}",
              "ADR;TYPE=WORK:;;" + ", ".join(ADDRESS[:2]).replace(",", "\\,") + ";Trivandrum;Kerala;695581;India",
              "END:VCARD", ""]
    return "\r\n".join(lines)


SVG = {
    "call": '<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/>',
    "wa": '<path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.15l-.3-.18-3 .78.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.25-.12-1.5-.73-1.72-.82-.23-.08-.4-.12-.56.13-.17.25-.65.82-.8.98-.14.17-.3.19-.54.06a6.7 6.7 0 0 1-3.34-2.92c-.25-.43.25-.4.72-1.34.08-.16.04-.3-.02-.43l-.76-1.83c-.2-.48-.4-.41-.56-.42h-.47a.9.9 0 0 0-.66.31 2.8 2.8 0 0 0-.86 2.07 4.8 4.8 0 0 0 1 2.56 11 11 0 0 0 4.2 3.7c1.56.68 2.17.73 2.95.62.48-.07 1.5-.61 1.7-1.2.21-.59.21-1.1.15-1.2-.06-.1-.23-.17-.48-.29z"/>',
    "mail": '<path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm1 2.2V17h16V7.2l-8 5.3zM5.4 7l6.6 4.4L18.6 7z"/>',
    "web": '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm6.9 6h-3a15.6 15.6 0 0 0-1.3-3.9A8 8 0 0 1 18.9 8zM12 4c.8 1.2 1.5 2.5 1.9 4h-3.8c.4-1.5 1.1-2.8 1.9-4zM4.3 14a8.2 8.2 0 0 1 0-4h3.4a16.5 16.5 0 0 0 0 4zm.8 2h3a15.6 15.6 0 0 0 1.3 3.9A8 8 0 0 1 5.1 16zm3-8h-3a8 8 0 0 1 4.3-3.9A15.6 15.6 0 0 0 8.1 8zM12 20c-.8-1.2-1.5-2.5-1.9-4h3.8c-.4 1.5-1.1 2.8-1.9 4zm2.3-6H9.7a14.7 14.7 0 0 1 0-4h4.6a14.7 14.7 0 0 1 0 4zm.3 5.9c.6-1.2 1-2.5 1.3-3.9h3a8 8 0 0 1-4.3 3.9zM16.3 14a16.5 16.5 0 0 0 0-4h3.4a8.2 8.2 0 0 1 0 4z"/>',
    "pin": '<path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/>',
    "save": '<path d="M15 12a4 4 0 1 0-4-4 4 4 0 0 0 4 4zm-9-2V7H4v3H1v2h3v3h2v-3h3v-2zm9 4c-2.7 0-8 1.3-8 4v2h16v-2c0-2.7-5.3-4-8-4z"/>',
    "share": '<path d="M18 16.1a3 3 0 0 0-2 .8l-7.1-4.2a3.3 3.3 0 0 0 0-1.4L15.9 7.2A3 3 0 1 0 15 5a3.3 3.3 0 0 0 .1.7L8 9.8a3 3 0 1 0 0 4.4l7.1 4.2a2.8 2.8 0 0 0-.1.6 3 3 0 1 0 3-2.9z"/>',
}


def ic(k):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{SVG[k]}</svg>'


CSS = """
:root{--ink:#14171F;--red:#E63323;--red2:#C8281A;--paper:#F4F2EE;--mute:#5B6070;--line:#E3E0DA}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#0B0D12;color:var(--ink);font:400 16px/1.5 Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;min-height:100vh;display:flex;justify-content:center}
a{color:inherit;text-decoration:none}
.card{width:100%;max-width:440px;background:var(--paper);min-height:100vh;display:flex;flex-direction:column}
@media(min-width:480px){body{padding:32px 0;align-items:flex-start}.card{min-height:0;border-radius:24px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.5)}}
.hero{position:relative;background:var(--ink);color:#fff;padding:28px 24px 72px;overflow:hidden}
.hero::after{content:"";position:absolute;right:-40px;top:-30px;width:90px;height:260px;background:var(--red);transform:skewX(-22deg);opacity:.95}
.logo{position:relative;z-index:1;width:150px;height:auto;display:block}
.av{position:relative;z-index:1;margin:-52px auto 0;width:104px;height:104px;border-radius:50%;background:var(--ink);border:4px solid var(--paper);display:grid;place-items:center;color:#fff;font:800 36px/1 Montserrat,sans-serif;letter-spacing:.02em;overflow:hidden}
.av img{width:100%;height:100%;object-fit:cover}
.who{text-align:center;padding:14px 24px 6px}
h1{font:800 26px/1.15 Montserrat,sans-serif;margin:0 0 6px;letter-spacing:-.01em}
.role{font:700 13px/1.3 Montserrat,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--red2);margin:0 0 4px}
.co{color:var(--mute);margin:0;font-size:15px}
.acts{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;padding:18px 20px 6px}
.act{display:flex;flex-direction:column;align-items:center;gap:6px;font:600 12px/1 Montserrat,sans-serif;color:var(--ink)}
.act span.b{width:56px;height:56px;border-radius:50%;background:#fff;border:1px solid var(--line);display:grid;place-items:center;transition:transform .15s,background .15s}
.act svg{width:24px;height:24px;fill:var(--ink)}
.act:hover span.b,.act:active span.b{background:var(--ink);transform:translateY(-2px)}.act:hover svg,.act:active svg{fill:#fff}
.act.wa svg{fill:#1FA855}
.save{margin:16px 20px 4px;display:flex;align-items:center;justify-content:center;gap:10px;min-height:54px;border-radius:999px;background:var(--red);color:#fff;font:700 16px/1 Montserrat,sans-serif;border:0;cursor:pointer}
.save:hover{background:var(--red2)}.save svg{width:22px;height:22px;fill:#fff}
.list{margin:16px 20px 0;background:#fff;border-radius:18px;border:1px solid var(--line);overflow:hidden}
.row{display:flex;gap:14px;align-items:flex-start;padding:14px 16px;border-top:1px solid var(--line)}
.row:first-child{border-top:0}
.row svg{flex:none;width:20px;height:20px;fill:var(--red);margin-top:2px}
.row small{display:block;font:700 11px/1.2 Montserrat,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--mute);margin-bottom:3px}
.row div{min-width:0;overflow-wrap:anywhere;font-size:15px}
.qr{margin:16px 20px 0;background:#fff;border-radius:18px;border:1px solid var(--line);padding:18px;display:flex;gap:16px;align-items:center}
.qr img{width:112px;height:112px;flex:none}
.qr b{display:block;font:700 15px/1.3 Montserrat,sans-serif;margin-bottom:4px}
.qr p{margin:0 0 10px;color:var(--mute);font-size:14px}
.sh{display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:0 16px;border-radius:999px;background:var(--ink);color:#fff;font:700 13px/1 Montserrat,sans-serif;border:0;cursor:pointer}
.sh svg{width:16px;height:16px;fill:#fff}
.foot{margin-top:auto;padding:22px 20px 26px;text-align:center;font-size:13px;color:var(--mute)}
.foot a{font-weight:600;color:var(--ink)}
.toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:var(--ink);color:#fff;padding:10px 18px;border-radius:999px;font-size:14px;opacity:0;transition:opacity .2s;pointer-events:none}
.toast.on{opacity:1}
.team{list-style:none;margin:16px 20px 0;padding:0;background:#fff;border-radius:18px;border:1px solid var(--line);overflow:hidden}
.team li a{display:flex;align-items:center;gap:14px;padding:12px 16px;border-top:1px solid var(--line)}
.team li:first-child a{border-top:0}
.team .mini{width:44px;height:44px;border-radius:50%;background:var(--ink);color:#fff;display:grid;place-items:center;font:800 15px/1 Montserrat,sans-serif;flex:none}
.team b{display:block;font:700 16px/1.2 Montserrat,sans-serif}.team span.t{color:var(--mute);font-size:14px}
"""

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#14171F">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="profile">
<link rel="icon" href="{rel}icon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Montserrat:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{rel}card.css">
</head>
"""


ALIAS = dict(shafeq="ceo", abhimanyu="coo", joel="cfo", praveen="cto", ciril="cco", paul="clo")


def page(p):
    e = html.escape
    phone = p["phone"] or CO_PHONE
    email = p["email"] or CO_EMAIL
    office = ALIAS[p["slug"]] + "@alcanzaglobalexim.com"
    url = f"{BASE}/{p['slug']}"
    role = p["title"]
    desc = f"{p['name']}{', ' + role if role else ''} at {COMPANY}. Call, WhatsApp, email or save the contact."
    photo = f'<img src="photo.jpg" alt="{e(p["name"])}">' if os.path.exists(os.path.join(OUT, p["slug"], "photo.jpg")) else e(initials(p["name"]))
    wa_text = f"Hello {p['name'].split()[0]}, I got your card from Alcanza Global Exim."
    wa = f"https://wa.me/{digits(phone)}?text=" + re.sub(r" ", "%20", wa_text).replace(",", "%2C")
    share_wa = "https://wa.me/?text=" + quote(f"{p['name']}, {COMPANY}: {url}")
    out = HEAD.format(title=e(f"{p['name']} | {COMPANY}"), desc=e(desc), url=url, rel="../")
    out += f"""<body>
<main class="card">
  <header class="hero"><a href="{SITE}" aria-label="Alcanza Global Exim website">{logo_white()}</a></header>
  <div class="av">{photo}</div>
  <section class="who">
    <h1>{e(p['name'])}</h1>
    {f'<p class="role">{e(role)}</p>' if role else ''}
    <p class="co">{COMPANY}</p>
  </section>
  <nav class="acts" aria-label="Contact {e(p['name'])}">
    <a class="act" href="tel:+{digits(phone)}"><span class="b">{ic('call')}</span>Call</a>
    <a class="act wa" href="{wa}"><span class="b">{ic('wa')}</span>WhatsApp</a>
    <a class="act" href="mailto:{email}"><span class="b">{ic('mail')}</span>Email</a>
    <a class="act" href="{SITE}"><span class="b">{ic('web')}</span>Website</a>
  </nav>
  <a class="save" href="{url}/{p['slug']}.vcf" download="{p['slug']}-alcanza.vcf">{ic('save')}Save contact</a>
  <section class="list">
    {f'<a class="row" href="tel:+{digits(phone)}">' + ic('call') + f'<div><small>Mobile</small>{e(phone)}</div></a>' if p["phone"] else ''}
    <a class="row" href="mailto:{email}">{ic('mail')}<div><small>Email</small>{e(email)}</div></a>
    <a class="row" href="mailto:{office}">{ic('mail')}<div><small>Office email</small>{office}</div></a>
    <a class="row" href="tel:+{digits(CO_PHONE)}">{ic('wa')}<div><small>Company phone &amp; WhatsApp</small>{CO_PHONE}</div></a>
    <a class="row" href="{SITE}">{ic('web')}<div><small>Website</small>alcanzaglobalexim.com</div></a>
    <a class="row" href="{MAPS}">{ic('pin')}<div><small>Office</small>{'<br>'.join(e(a) for a in ADDRESS)}</div></a>
  </section>
  <section class="qr">
    <img src="qr.svg" alt="QR code for this card">
    <div><b>Share this card</b><p>Scan the code, or send the link on WhatsApp.</p>
    <a class="sh" href="{share_wa}" data-url="{url}" data-name="{e(p['name'])}">{ic('share')}Share</a></div>
  </section>
  <footer class="foot">Export &middot; Import &middot; Distribution<br><a href="{SITE}">alcanzaglobalexim.com</a></footer>
</main>
<div class="toast" role="status"></div>
<script>
document.querySelector('.sh').addEventListener('click',async e=>{{
  // Phone share sheet where supported; otherwise the link opens WhatsApp with the card link.
  if(!navigator.share)return;
  e.preventDefault();
  const b=e.currentTarget,u=b.dataset.url,t=b.dataset.name+' | Alcanza Global Exim';
  try{{await navigator.share({{title:t,text:t,url:u}});}}catch(err){{if(err&&err.name!=='AbortError')location.href=b.href;}}
}});
</script>
</body>
</html>
"""
    return out, vcf(p, phone, email)


def team_page():
    e = html.escape
    rows = "\n".join(
        f'    <li><a href="{p["slug"]}/"><span class="mini">{e(initials(p["name"]))}</span>'
        f'<span><b>{e(p["name"])}</b><span class="t">{e(p["title"] or "Alcanza Global Exim")}</span></span></a></li>'
        for p in TEAM)
    out = HEAD.format(title="Team | Alcanza Global Exim LLP", desc="Digital visiting cards for the Alcanza Global Exim team.",
                      url=BASE + "/", rel="")
    out += f"""<body>
<main class="card">
  <header class="hero"><a href="{SITE}" aria-label="Alcanza Global Exim website">{logo_white()}</a></header>
  <section class="who" style="padding-top:22px"><h1>Our team</h1><p class="co">{COMPANY}</p></section>
  <ul class="team">
{rows}
  </ul>
  <footer class="foot">Export &middot; Import &middot; Distribution<br><a href="{SITE}">alcanzaglobalexim.com</a></footer>
</main>
</body>
</html>
"""
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "card.css"), "w").write(CSS.strip() + "\n")
    open(os.path.join(OUT, "icon.svg"), "w").write(ICON)
    open(os.path.join(OUT, "index.html"), "w").write(team_page())
    for p in TEAM:
        d = os.path.join(OUT, p["slug"])
        os.makedirs(d, exist_ok=True)
        h, v = page(p)
        open(os.path.join(d, "index.html"), "w").write(h)
        with open(os.path.join(d, p["slug"] + ".vcf"), "w", newline="") as f:
            f.write(v)
        given = os.path.join(ROOT, "source", "qr", p["slug"] + ".svg")  # QR codes Shafeq supplied
        if os.path.exists(given):
            open(os.path.join(d, "qr.svg"), "w").write(open(given).read())
        else:
            segno.make(f"{BASE}/{p['slug']}", error="m").save(os.path.join(d, "qr.svg"), border=2, dark="#000000")
    print("wrote", len(TEAM), "cards to", OUT)


if __name__ == "__main__":
    sys.exit(main())
