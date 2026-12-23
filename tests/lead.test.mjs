// Tests the form handler (functions/api/lead.js) with a fake Resend call.
// Run: node tests/lead.test.mjs   (Node 18+; no packages needed)
import { readFileSync, writeFileSync, mkdtempSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
const here = dirname(fileURLToPath(import.meta.url));
const dir = mkdtempSync(join(tmpdir(), 'lead-'));
writeFileSync(join(dir, 'lead.mjs'), readFileSync(join(here, '../functions/api/lead.js')));
const { onRequestPost, onRequest } = await import(join(dir, 'lead.mjs'));

let sent = [];
globalThis.fetch = async (url, opts) => { sent.push({ url, body: JSON.parse(opts.body) }); return new Response('{}', { status: 200 }); };
const ENV = { RESEND_API_KEY: 'test', LEAD_TO_EMAIL: 'to@example.com', LEAD_FROM_EMAIL: 'SewerRoster <forms@example.com>' };
const jreq = (d) => new Request('https://x/api/lead', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(d) });
const freq = (d) => new Request('https://x/api/lead', { method: 'POST', body: new URLSearchParams(d) });
let fails = 0;
const check = (name, ok) => { console.log((ok ? 'ok   ' : 'FAIL ') + name); if (!ok) fails++; };

const quote = { form: 'quote', name: 'Test Person', phone: '702-555-0100', zip: '89101', city: 'Las Vegas', consent: 'yes', page: '/nv/las-vegas/' };
let r = await onRequestPost({ request: jreq(quote), env: ENV });
check('quote (JSON) sends one email', r.status === 200 && sent.length === 1 && sent[0].body.to[0] === 'to@example.com');
r = await onRequestPost({ request: jreq({ ...quote, consent: '' }), env: ENV });
check('quote without consent is refused', r.status === 422);
r = await onRequestPost({ request: jreq({ ...quote, zip: '891' }), env: ENV });
check('bad ZIP is refused', r.status === 422);
sent = [];
r = await onRequestPost({ request: jreq({ ...quote, company_site: 'spam' }), env: ENV });
check('honeypot is dropped quietly', r.status === 200 && sent.length === 0);
r = await onRequestPost({ request: jreq({ form: 'listing', business: 'B', name: 'N', email: 'a@b.co', city_served: 'Denver', request: 'add' }), env: ENV });
check('listing form sends', r.status === 200 && sent.length === 1);
r = await onRequestPost({ request: jreq({ form: 'contact', name: 'N', email: 'a@b.co', message: 'Hi' }), env: ENV });
check('contact form sends', r.status === 200 && sent.length === 2);
r = await onRequestPost({ request: jreq({ form: 'contact', name: 'N', email: 'a@b.co', message: 'Hi' }), env: {} });
check('missing Resend settings gives 503', r.status === 503);
r = await onRequestPost({ request: freq({ ...quote, consent: 'on' }), env: ENV });
check('form post without JavaScript gets an HTML thank-you', r.status === 200 && (await r.text()).includes('We got your request'));
r = await onRequestPost({ request: freq({ form: 'contact', name: '', email: 'x', message: '' }), env: ENV });
check('form post without JavaScript shows the error', r.status === 422 && (await r.text()).includes('valid email'));
r = await onRequestPost({ request: jreq({ form: 'other' }), env: ENV });
check('unknown form is refused', r.status === 400);
check('GET is refused', onRequest().status === 405);
if (fails) { console.log(fails + ' failed'); process.exit(1); }
console.log('PASS: form handler');
