# SewerRoster — Build Status

Sewer-line-only directory of checked local companies. Brand **SewerRoster**, domain **sewerroster.com** (plus .us pointing to it), not bought yet.
Repo: github.com/bobee1/SewerRoster-USDir. Plan: "Sewer line repair directory: build plan" (Claude doc).
Full step log: [RECORD_REGISTER.md](RECORD_REGISTER.md).

Last updated: 2026-12-22 (Step 1 — site skeleton)

## Done — Step 1: site skeleton (2026-12-22)
- **Generator** `build.py` (Python, no dependencies, same approach as PipeMend: output committed to `public/`, Cloudflare Pages needs no build command). Pages are built from one data file per city, `data/<state>/<city>.json`.
- **Page templates:** home, state, city (headline with count and year, call box, service filter, listing cards, cost, sewer lateral owner, permits, FAQ, nearby cities, quote form), business page (facts table, last-checked date, nearby alternatives, claim link), guide and guides hub.
- **Trust and legal pages:** About, How we check listings, Add or claim your business, Advertise, Contact, Privacy policy, Terms of use, Disclaimer, 404.
- **Rules built in:**
  - A city page goes live only with 20+ valid listings and an intro; until then nothing for that city is built or linked.
  - Business pages are indexed only with a 50+ word hand-written summary, a license number and 3+ services; thin ones are noindex.
  - Sewer specialists sort first; up to 3 featured spots per city, always labeled "Featured".
  - The call box and quote form appear only once a city has a tracked number, always with the line that calls go to a partner network, not to the listed companies.
  - Company phone numbers are hidden (`show_company_phones: false`) until the owner decides.
  - No ratings or reviews from other sites. Listings older than 90 days fail the audit.
- **Schema:** WebSite and Organization (home), ItemList of Plumber + BreadcrumbList + FAQPage (city), Plumber with license identifier (business), Article (guides).
- **SEO plumbing:** canonical tags, one sitemap per state plus a site sitemap under `sitemap.xml`, robots.txt, pages.dev kept noindex in `_headers`, security headers.
- **Forms:** `functions/api/lead.js` handles quote, listing and contact forms through Resend (needs `RESEND_API_KEY`, `LEAD_TO_EMAIL`, `LEAD_FROM_EMAIL`).
- **Checks:** `scripts/audit.py` (links, one H1, unique titles and descriptions, lengths, JSON-LD, sitemap vs noindex, hidden phones, routing note, featured labels, stale listings). Real build: PASS 0 issues (10 pages). Test build from `tests/fixtures` (one fake Denver page, 22 test listings): PASS 0 issues (34 pages).
- **Launch cities registered:** Indianapolis IN, Denver CO, Phoenix AZ (city only), Las Vegas NV — all with 0 listings, so the live site is the home, trust and legal pages only.

## Not checked yet
- The pages have not been looked at in a browser yet (no browser in the build workspace). First visual check once a Cloudflare Pages preview exists.

## Waiting on the owner
- Buy sewerroster.com and sewerroster.us on Spaceship.
- Connect the repo to Cloudflare Pages (output directory `public`, no build command) and add the three Resend variables.
- Decide whether listing cards show company phone numbers.
- Operator name and effective date for the legal pages (`operator`, `legal_effective_date` in `src/site.json`); review the privacy policy and terms before launch.
- Confirm call buyers for each launch city before its tracked number goes live.

## Next step (proposed)
**Step 2a — Indianapolis listings:** build `data/in/indianapolis.json` with 20–40 companies from the Indiana Plumbing Commission records, checked by hand against each company's website and map listing, plus the Indianapolis intro, cost range, sewer lateral and permit sections and FAQs. Then Denver, Phoenix and Las Vegas, one city per step.
