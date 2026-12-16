// Supabase Edge Function: website-enquiry
// Saves a website quote request to web_enquiries and sends two branded emails via Resend:
//  1. the enquiry to sales@ (cc the six co-founders), reply-to the visitor
//  2. an auto-reply to the visitor
// Secret needed: RESEND_API_KEY (Supabase > Edge Functions > Secrets). Without it the enquiry is still saved.
import "jsr:@supabase/functions-js/edge-runtime.d.ts";

const SITE = "https://alcanzaglobalexim.com";
const FROM = "Alcanza Global Exim <sales@alcanzaglobalexim.com>";
const TEAM_TO = ["sales@alcanzaglobalexim.com"];
// Shafeq (2026-12-16): all six co-founders on CC of every enquiry.
const TEAM_CC = ["shafeq.m", "abhimanyu.a", "joel.rk", "praveen.s", "ciril.j", "paul.pj"].map((x) => `${x}@alcanzaglobalexim.com`);
const WA = "918590848025";
const ORIGINS = [SITE, "https://www.alcanzaglobalexim.com", "https://shafeqmohammed.github.io", "http://localhost:8765"];
const PUBLISHABLE = "sb_publishable_xwAdXCqP2Vgznplox9yEQw_qysN7zcW";

const cors = (origin: string | null) => ({
  "Access-Control-Allow-Origin": origin && ORIGINS.includes(origin) ? origin : SITE,
  "Access-Control-Allow-Methods": "POST, OPTIONS",
  "Access-Control-Allow-Headers": "content-type, apikey, authorization, x-client-info",
  "Vary": "Origin",
});
const esc = (s: unknown) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]!));
const clip = (s: unknown, n: number) => String(s ?? "").trim().slice(0, n);

function shell(title: string, body: string, pre: string) {
  return `<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${esc(title)}</title></head>
<body style="margin:0;padding:0;background:#F4F2EE;font-family:Inter,Segoe UI,Helvetica,Arial,sans-serif;color:#14171F">
<span style="display:none;max-height:0;overflow:hidden;opacity:0">${esc(pre)}</span>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#F4F2EE;padding:28px 12px"><tr><td align="center">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;background:#ffffff;border-radius:16px;overflow:hidden;box-shadow:0 10px 30px rgba(20,23,31,.08)">
<tr><td style="background:#14171F;padding:22px 28px;border-bottom:4px solid #E63323"><a href="${SITE}"><img src="${SITE}/assets/email-logo-white.png" width="168" alt="Alcanza Global Exim" style="display:block;border:0;width:168px;height:auto"></a></td></tr>
<tr><td style="padding:30px 28px 8px">${body}</td></tr>
<tr><td style="padding:20px 28px 26px;border-top:1px solid #EEE9E2;font-size:12.5px;line-height:1.6;color:#5B6070">
<b style="color:#14171F">Alcanza Global Exim LLP</b><br>Dubai, UAE &middot; Jesus Tower, TC 2/3990, First Floor, Pullannivila, Thundathil P.O., Kariavattom, Trivandrum, Kerala 695581<br>
<a href="mailto:sales@alcanzaglobalexim.com" style="color:#C8281A;text-decoration:none">sales@alcanzaglobalexim.com</a> &middot; <a href="https://wa.me/${WA}" style="color:#C8281A;text-decoration:none">WhatsApp +91 85908 48025</a> &middot; <a href="${SITE}" style="color:#C8281A;text-decoration:none">alcanzaglobalexim.com</a>
</td></tr></table>
<p style="font-size:11px;color:#9AA0AE;margin:14px 0 0">&copy; ${new Date().getFullYear()} Alcanza Global Exim LLP. All rights reserved.</p>
</td></tr></table></body></html>`;
}
const rows = (pairs: [string, string][]) =>
  `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border:1px solid #EEE9E2;border-radius:12px;border-collapse:separate;overflow:hidden;margin:6px 0 22px">${
    pairs.filter(([, v]) => v).map(([k, v], i) =>
      `<tr><td style="padding:11px 16px;font-size:13px;color:#5B6070;width:38%;${i ? "border-top:1px solid #EEE9E2;" : ""}">${esc(k)}</td><td style="padding:11px 16px;font-size:14px;font-weight:600;color:#14171F;${i ? "border-top:1px solid #EEE9E2;" : ""}">${esc(v).replace(/\n/g, "<br>")}</td></tr>`).join("")
  }</table>`;
const button = (href: string, label: string, bg = "#E63323") =>
  `<a href="${href}" style="display:inline-block;background:${bg};color:#ffffff;text-decoration:none;font-weight:700;font-size:14px;padding:13px 22px;border-radius:999px;margin:0 8px 8px 0">${label}</a>`;

async function resend(key: string, payload: Record<string, unknown>) {
  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!r.ok) throw new Error(`resend ${r.status}: ${(await r.text()).slice(0, 300)}`);
  return r.json();
}

Deno.serve(async (req) => {
  const origin = req.headers.get("origin");
  const h = { ...cors(origin), "Content-Type": "application/json" };
  if (req.method === "OPTIONS") return new Response("ok", { headers: h });
  if (req.method !== "POST") return new Response(JSON.stringify({ error: "POST only" }), { status: 405, headers: h });
  if (origin && !ORIGINS.includes(origin)) return new Response(JSON.stringify({ error: "origin" }), { status: 403, headers: h });

  let b: Record<string, unknown>;
  try { b = await req.json(); } catch { return new Response(JSON.stringify({ error: "bad json" }), { status: 400, headers: h }); }
  if (b.website) return new Response(JSON.stringify({ saved: true, emailed: true }), { headers: h }); // honeypot

  const v = {
    type: clip(b.type, 20) === "Kerala supply" ? "Kerala supply" : "Export",
    name: clip(b.name, 120), company: clip(b.company, 160), country: clip(b.country, 80),
    email: clip(b.email, 160), phone: clip(b.phone, 40), product: clip(b.product, 160),
    quantity: clip(b.quantity, 80), incoterm: clip(b.incoterm, 10), port: clip(b.port, 120), message: clip(b.message, 3900),
  };
  const emailOk = !v.email || /^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(v.email);
  if (v.name.length < 2 || v.country.length < 2 || v.product.length < 2 || (!v.email && !v.phone) || !emailOk) {
    return new Response(JSON.stringify({ error: "invalid" }), { status: 422, headers: h });
  }
  const local = v.type !== "Export";

  // 1. save
  let saved = false;
  try {
    const url = Deno.env.get("SUPABASE_URL")!;
    const key = Deno.env.get("SUPABASE_ANON_KEY") || PUBLISHABLE;
    const r = await fetch(`${url}/rest/v1/web_enquiries`, {
      method: "POST",
      headers: { apikey: key, Authorization: `Bearer ${key}`, "Content-Type": "application/json", Prefer: "return=minimal" },
      body: JSON.stringify({
        name: v.name, company: v.company || null, country: v.country, email: v.email || null, phone: v.phone || null,
        product: v.product, quantity: v.quantity || null, incoterm: local ? null : v.incoterm || null, port: local ? null : v.port || null,
        message: `[${v.type}] ${v.message}`.trim(), page: clip(b.page, 120) || "/#contact",
      }),
    });
    saved = r.ok;
    if (!r.ok) console.error("save", r.status, await r.text());
  } catch (e) { console.error("save", e); }

  // 2. emails
  const key = Deno.env.get("RESEND_API_KEY");
  let emailed = false, replied = false;
  if (key) {
    const first = v.name.split(" ")[0];
    const details: [string, string][] = [
      ["Type", local ? "Supply in Kerala" : "Export"], ["Name", v.name], ["Company or shop", v.company], ["Country or city", v.country],
      ["Phone / WhatsApp", v.phone], ["Email", v.email], ["Product", v.product], ["Quantity", v.quantity],
      ["Delivery terms", local ? "" : v.incoterm], ["Destination port", local ? "" : v.port], ["Requirements", v.message],
    ];
    const waTo = v.phone.replace(/\D/g, "");
    const team = shell(`New enquiry: ${v.product}`, `
<p style="margin:0 0 6px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:#C8281A">New website enquiry &middot; ${local ? "Kerala supply" : "Export"}</p>
<h1 style="margin:0 0 6px;font-size:22px;line-height:1.3">${esc(v.product)}${v.quantity ? ` &middot; ${esc(v.quantity)}` : ""}</h1>
<p style="margin:0 0 18px;font-size:14.5px;color:#5B6070">From ${esc(v.name)}${v.company ? `, ${esc(v.company)}` : ""} (${esc(v.country)}). Reply within one working day, as promised on the website.</p>
${rows(details)}
<div>${v.email ? button(`mailto:${encodeURIComponent(v.email)}?subject=${encodeURIComponent(`Your enquiry: ${v.product}`)}`, "Reply by email") : ""}${waTo.length >= 7 ? button(`https://wa.me/${waTo}`, "Open WhatsApp chat", "#14171F") : ""}</div>
<p style="font-size:12.5px;color:#9AA0AE;margin:10px 0 0">${saved ? "Saved in Trade Desk under Website enquiries." : "Note: this enquiry could not be saved to Trade Desk, so please add it by hand."}</p>`,
      `${v.name} asked about ${v.product}`);
    try {
      await resend(key, { from: FROM, to: TEAM_TO, cc: TEAM_CC, reply_to: v.email || undefined, subject: `New ${local ? "Kerala supply" : "export"} enquiry: ${v.product} from ${v.name}`, html: team });
      emailed = true;
    } catch (e) { console.error("team mail", e); }

    if (v.email) {
      const reply = shell("Thank you for contacting Alcanza Global Exim", `
<h1 style="margin:0 0 10px;font-size:24px;line-height:1.3">Thank you, ${esc(first)}.</h1>
<p style="margin:0 0 14px;font-size:15px;line-height:1.65;color:#3A3F4B">Thank you for contacting <b>Alcanza Global Exim</b>. We have received your request, and one of our representatives will contact you shortly, within one working day, with a price, terms and lead time.</p>
<p style="margin:0 0 6px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:#C8281A">Your request</p>
${rows([["Product", v.product], ["Quantity", v.quantity], ["Type", local ? "Supply in Kerala" : "Export"], ["Country or city", v.country], ["Delivery terms", local ? "" : v.incoterm], ["Destination port", local ? "" : v.port]])}
<p style="margin:0 0 6px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:#C8281A">What happens next</p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:6px 0 22px">
${[["1", "Today", "We review your product, grade and quantity."], ["2", "Within one working day", "You get a price, terms and lead time."], ["3", "After you confirm", "Your order is tracked step by step in our Alcanza Trade app, with photos and documents."]]
  .map(([n, t, d]) => `<tr><td width="34" valign="top" style="padding:6px 0"><div style="width:24px;height:24px;border-radius:12px;background:#E63323;color:#fff;font-size:12px;font-weight:700;line-height:24px;text-align:center">${n}</div></td><td style="padding:6px 0;font-size:14px;line-height:1.5"><b>${t}</b><br><span style="color:#5B6070">${d}</span></td></tr>`).join("")}
</table>
<div>${button(`https://wa.me/${WA}?text=${encodeURIComponent(`Hello Alcanza, I sent a quote request for ${v.product}. My name is ${v.name}.`)}`, "Chat with us on WhatsApp")}${button(SITE, "Visit our website", "#14171F")}</div>
<p style="margin:14px 0 0;font-size:14px;color:#3A3F4B">Warm regards,<br><b>The Alcanza Global Exim team</b></p>`,
        "We received your request. A representative will contact you shortly.");
      try {
        await resend(key, { from: FROM, to: [v.email], reply_to: "sales@alcanzaglobalexim.com", subject: "Thank you for contacting Alcanza Global Exim", html: reply });
        replied = true;
      } catch (e) { console.error("auto-reply", e); }
    }
  }
  return new Response(JSON.stringify({ saved, emailed, replied }), { status: saved || emailed ? 200 : 502, headers: h });
});
