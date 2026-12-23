# SewerRoster — Build Status

Sewer-line-only directory of checked local companies. Brand **SewerRoster**, domain **sewerroster.com** (plus .us pointing to it), not bought yet.
Repo: github.com/bobee1/SewerRoster-USDir. Plan: "Sewer line repair directory: build plan" (Claude doc).
Full step log: [RECORD_REGISTER.md](RECORD_REGISTER.md).

Last updated: 2026-12-23 (Step 3 — Indianapolis finished, page live in the build)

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

## Done — Step 3: Indianapolis finished (2026-12-23)
- **20 listings now pass** and the Indianapolis city page, the Indiana state page and the business pages are built (32 pages, 25 indexable). 12 added: Pristine Plumbing (PC11700088), NuFlow Indy (CO51800021), Peterman Brothers (CO51300006), Hope Plumbing (CO52000020), John Fowler Plumbing (CO51700016), Godby (CO30500031), Paul Henderson Plumbing (CO52500085, north and west sides), Petree & Sons (CO52200014), Grateful Plumber (PC11100095), Indiana Flow (CO52600012), Hamm & Sons (CO10000101), 317 Plumber (CO52500003).
- **Phone rule clarified:** name and address must match across the license record, website and map listing. Phones often differ because companies use call-tracking numbers on their sites (NuFlow, Pristine, Carter's), and phones are hidden on the site anyway, so a phone difference alone no longer holds a listing back.
- **6 business pages are noindex** because their sites name fewer than 3 sewer services (John Fowler, Godby, Petree & Sons, Grateful Plumber, Indiana Flow, Hamm & Sons). They still appear on the city page.
- **317 Plumber note:** its site shows "CO5200003"; the state record is 317 PLUMBER, CO52500003, Active, Fishers. We list the state's number.
- **Failed in this round:** Mr. Plumber by Metzler & Hallam (CO50800249 Expired), Carlisle Plumbing (CO89100183 Expired), Mister Quik (no sewer service named), Steg and Weilhammer (no sewer service named), English Excavating (website down), Gurney J. Bush, Prime Plumbing & Drains, Gold's Sewer Line Indy and Sewer Line Savers (no license found on the state board).
- **Checks:** real build PASS 0 issues (32 pages); test fixtures PASS.

## Done — Step 2: Indianapolis listings and city copy (2026-12-22/23) — partial
- **8 listings pass every check** and are in `data/in/indianapolis.json`: L.D. Smith Plumbing & Drains (CO51100012), Acme Plumbing, Drain & Septic (CO89100169), ExpertPipe Indy (CO52500055, north side only), Zoom Drain Indianapolis (PC12400246), Carter's My Plumber (CO88900054), ARS/Rescue Rooter (CO50600004), Roto-Rooter Indianapolis (CO30400008), Summers Plumbing Heating & Cooling (CO52400002). Each: license Active on the Indiana Plumbing Commission search, sewer work named on the company's own site, serves the city, name and address match the map listing. Hand-written summaries (50+ words), no ratings or reviews.
- **The Indianapolis page stays hidden** because the rule is 20+ listings. Nothing for Indianapolis is built or linked yet.
- **City copy written** in `src/cities.json`: intro, cost range (Angi Indianapolis cost guide), sewer lateral owner and permit office (Citizens Energy Group pages), 5 FAQs. Every fact has an in-text link to its source.
- **Held, close to passing:** NuFlow Indy (CO51800021 active, but the phone on its site differs from its map listing); Pristine Plumbing (PC11700088 active, site checked but its web address was not recorded, recheck).
- **Failed:** Benjamin Franklin Plumbing (license on its site shows Expired); Service Experts (Indiana corporation license Expired); The Drainman (no website).
- **License not found on the state board** (left out until a number is found): Sewer Line Savers, Gold's Sewer Line Indy, Drain Busters Indy, Pipe Solutions (Bedford), Mr. Rooter of Greater Indianapolis, RooterMan, 1-800-Plumber of Indianapolis, 317 Plumber (number on site doesn't match the state format), Prime Plumbing & Drains.
- **Licensed but website or sewer page not confirmed yet:** English Excavating & Plumbing (CO81060685), Peterman (CO51300006), Mister Quik (CO50900281), Indiana Flow (CO52600012), Hope Plumbing, Midwest Plumbing, Weilhammer, Starks, Sullivan & Poore, The Plumbing Company and about 20 other active Indianapolis plumbing corporations.
- **Generator fixes:** business page titles now shorten to fit 70 characters; Plumber schema uses the city and ZIP from the company's own address (e.g. Carmel, Plainfield) instead of always the listing city.
- **Checks:** real build PASS 0 issues (10 pages). Preview build with the Indianapolis page forced live (threshold set to 8 in a scratch copy only): PASS 0 issues (20 pages). Test fixtures PASS.

## Not checked yet
- The pages have not been looked at in a browser yet (no browser in the build workspace). First visual check once a Cloudflare Pages preview exists.

## Waiting on the owner
- Buy sewerroster.com and sewerroster.us on Spaceship.
- Connect the repo to Cloudflare Pages (output directory `public`, no build command) and add the three Resend variables.
- Decide whether listing cards show company phone numbers.
- Operator name and effective date for the legal pages (`operator`, `legal_effective_date` in `src/site.json`); review the privacy policy and terms before launch.
- Confirm call buyers for each launch city before its tracked number goes live.

## Next step (proposed)
**Step 4 — Denver listings:** same method on the Colorado State Plumbing Board records (20+ checked companies plus Denver city copy). Then Phoenix (city only) and Las Vegas.
Indianapolis recheck due by 2027-03-22 (90 days).
