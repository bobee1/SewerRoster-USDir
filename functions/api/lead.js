// Cloudflare Pages Function: POST /api/lead
// Sends SewerRoster form submissions by email through Resend.
// Forms: "quote" (homeowner quote request), "listing" (add/claim/correct/remove a business), "contact".
// Environment variables (Cloudflare Pages > Settings > Variables):
//   RESEND_API_KEY  - Resend API key (secret)
//   LEAD_TO_EMAIL   - inbox that receives submissions
//   LEAD_FROM_EMAIL - verified sender, e.g. "SewerRoster <forms@sewerroster.com>"

const json = (body, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json' } });

const clean = (v, max) => String(v || '').replace(/[\u0000-\u001f\u007f]/g, ' ').trim().slice(0, max);
const PHONE = /^[0-9+().\-\s]{10,20}$/;
const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

// Plain HTML answer for browsers that post the form without JavaScript.
const page = (msg, status) =>
  new Response(
    '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' +
      '<meta name="robots" content="noindex"><title>SewerRoster</title><link rel="stylesheet" href="/css/site.css"></head>' +
      '<body><main class="wrap"><h1>' + (status < 300 ? 'Thanks' : 'Please try again') + '</h1><p>' +
      msg.replace(/[<>&]/g, '') + '</p><p><a href="/">Return to SewerRoster</a></p></main></body></html>',
    { status, headers: { 'Content-Type': 'text/html; charset=utf-8' } });

export async function onRequestPost({ request, env }) {
  const asJson = (request.headers.get('Content-Type') || '').includes('application/json');
  let d;
  try {
    d = asJson ? await request.json() : Object.fromEntries(await request.formData());
  } catch {
    return json({ error: 'Invalid request.' }, 400);
  }
  const out = await handle(d, env);
  if (asJson) return json(out.body, out.status);
  return page(out.body.ok ? 'We got your request.' : out.body.error, out.status);
}

async function handle(d, env) {
  const json = (body, status = 200) => ({ body, status });
  if (!d || typeof d !== 'object') return json({ error: 'Invalid request.' }, 400);
  if (d.company_site) return json({ ok: true }); // honeypot filled: silently drop

  const form = clean(d.form, 20);
  const pagePath = clean(d.page, 200);
  const submitted = new Date().toISOString();
  let subject;
  let lines;

  if (form === 'quote') {
    const name = clean(d.name, 80), phone = clean(d.phone, 30), zip = clean(d.zip, 10);
    if (!name || !PHONE.test(phone) || !/^\d{5}$/.test(zip)) {
      return json({ error: 'Please enter your name, a valid phone number and a 5-digit ZIP code.' }, 422);
    }
    if (d.consent !== 'yes' && d.consent !== 'on') {
      return json({ error: 'Please tick the consent box so a sewer pro can contact you.' }, 422);
    }
    subject = `Sewer quote request - ${clean(d.city, 60)} ${zip}`;
    lines = [`Name: ${name}`, `Phone: ${phone}`, `ZIP: ${zip}`, `City page: ${clean(d.city, 60)}`,
      `Consent to calls/texts: yes (${submitted})`, '', clean(d.message, 2000) || '(no message)'];
  } else if (form === 'listing') {
    const business = clean(d.business, 120), name = clean(d.name, 80), email = clean(d.email, 120);
    if (!business || !name || !EMAIL.test(email) || !clean(d.city_served, 80)) {
      return json({ error: 'Please enter the business name, your name, a valid email and the city you serve.' }, 422);
    }
    subject = `Listing request (${clean(d.request, 40)}) - ${business}`;
    lines = [`Request: ${clean(d.request, 40)}`, `Business: ${business}`, `Contact: ${name}`, `Email: ${email}`,
      `Phone: ${clean(d.phone, 30)}`, `Website: ${clean(d.website, 200)}`, `City served: ${clean(d.city_served, 80)}`,
      `License: ${clean(d.license, 60)}`, '', clean(d.message, 2000) || '(no details)'];
  } else if (form === 'contact') {
    const name = clean(d.name, 80), email = clean(d.email, 120), message = clean(d.message, 3000);
    if (!name || !EMAIL.test(email) || !message) {
      return json({ error: 'Please enter your name, a valid email and a message.' }, 422);
    }
    subject = `Contact form - ${name}`;
    lines = [`Name: ${name}`, `Email: ${email}`, '', message];
  } else {
    return json({ error: 'Invalid request.' }, 400);
  }

  if (!env.RESEND_API_KEY || !env.LEAD_TO_EMAIL || !env.LEAD_FROM_EMAIL) {
    return json({ error: 'This form is not set up yet. Please try again later.' }, 503);
  }
  const text = [`${subject} (${submitted})`, `Page: ${pagePath}`, ...lines].join('\n');
  const res = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { Authorization: `Bearer ${env.RESEND_API_KEY}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ from: env.LEAD_FROM_EMAIL, to: [env.LEAD_TO_EMAIL], subject, text }),
  });
  if (!res.ok) return json({ error: 'Could not send right now. Please try again later.' }, 502);
  return json({ ok: true });
}

export const onRequest = () => json({ error: 'Method not allowed.' }, 405);
