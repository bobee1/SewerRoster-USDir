# SewerRoster — Build Status

Sewer-line-only directory of checked local companies. Brand **SewerRoster**, domain **sewerroster.com** (plus .us pointing to it), not bought yet.
Repo: github.com/bobee1/SewerRoster-USDir. Plan: "Sewer line repair directory: build plan" (Claude doc).
Full step log: [RECORD_REGISTER.md](RECORD_REGISTER.md).

Last updated: 2026-12-23 (Step 5 — Phoenix listings and city copy, page live in the build)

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

## Done — Step 5: Phoenix listings and city copy (2026-12-23)
- **22 listings pass** and the Phoenix city page, the Arizona state page and the business pages are built (whole site: 79 pages, 71 indexable; every Phoenix business page is indexable). In `data/az/phoenix.json`: Nu Flow Phoenix (ROC 297234), Custom Plumbing of Arizona (ROC 297514), Robins Plumbing (ROC 203677), Maloney Plumbing (ROC 315991), Warriors Plumbing & Rooter (ROC 352091), Patriotic Plumbing & Rooter (ROC 339467), Zippity Split (ROC 324954), Mesa Plumbing (ROC 203402), Roto-Rooter Phoenix (ROC 326496, A-12 sewers), Rooter Hero Phoenix (ROC 275291), George Brazil (ROC 262385), Peerless Plumbing & NuDrain Phoenix (ROC 176988), Trident Plumbing & Drain (ROC 331536), Gold Star Plumbing & Drain (ROC 327327), Wyman Plumbing & Mechanical (ROC 309216), Simon's Plumbing (ROC 323513), Reliant Plumbing & Rooter (ROC 353346), Mr. Rooter of Phoenix (ROC 364619), Parker & Sons (ROC 152654), Fast Layne Plumbing (ROC 342362), ASAP Plumbing (ROC 295527), Zest Plumbing & Drain (ROC 310821).
- **License source for Arizona:** the Registrar of Contractors (ROC) contractor search at azroc.my.site.com, searched by license number or name. Plumbing classes accepted: CR-37, R-37R, CR-77, and A-12 (sewers, drains and pipe laying). roc.az.gov showed a "verify you are human" check, so it was not used; the azroc search page had no check.
- **Address rule for Arizona:** like Colorado, the ROC record gives a mailing city and ZIP only. The street address is matched between the website and the map listing; where the site shows no address (Robins, Parker & Sons), the license ZIP had to match the map ZIP. Several licenses show a different mailing city (Nu Flow: Gilbert; Roto-Rooter and ASAP: Tempe; Zest: Scottsdale 85254; Rooter Hero: California); this is noted in their summaries.
- **Suburb-based companies** that serve Phoenix are listed with their own address and area (Tempe, Mesa, Scottsdale). Phoenix stays city only.
- **City copy** in `src/cities.json`: intro, cost (Angi Phoenix guide, updated Sep 2025: $1,078 to $4,671, average $2,874, about $250 permits, $95 tap fee, $150 MCDOT right-of-way permit), lateral owner and overflow numbers (City of Phoenix sewer issues page: owner maintains the line from house to main, city repairs only within the right-of-way under City Code 28-5; Water Services 602-262-6691 / 602-261-8000; sewer cleaning FAQ on cleanouts, grease and roots), permits (Phoenix "Work exempt from permit" list: replacing sewer or drain piping needs a permit; residential permits page), 5 FAQs. Every fact has an in-text link to its source, plus the internal link to how we check listings.
- **Failed in this round:** Pink Plumbing & Sewer (license address in Surprise, map in Phoenix, site has no address), Elite Rooter (an earlier license was revoked), Proforce Plumbing (no license on site; license ZIP and map address differ), Arizona Pipelining (no license on site), Benjamin Franklin (no sewer service named), The Plumber (no Phoenix service, no license), Desert Water (drain cleaning only, not Phoenix itself), Cure All and EZ Flow (no address or license), Pipe Masters (no license on site), Mr. Sunshine (site unreachable), Drainiology (site empty). Alex & Bros Plumbing (Peoria, ROC 339088 Active) was checked but not listed, because its Phoenix service was not confirmed. Trenchless lead-generation sites were skipped.
- **Checks:** real build PASS 0 issues (79 pages, 71 indexable); test fixtures PASS.

## Done — Step 4: Denver listings and city copy (2026-12-23)
- **21 listings pass** and the Denver city page, the Colorado state page and the business pages are built (whole site: 55 pages, 47 indexable). In `data/co/denver.json`: Sewer Experts (PC.0004218), Simply Sewers (PC.0004050), Sewer Lines Only (PC.0004762), Zoom Drain of Denver South (PC.0004957), King Rooter & Plumbing (PC.0002789), Roto-Rooter Denver (PC.0001044), Applewood (PC.0000828), Bell (PC.0000634), Brothers (PC.0000650), Kemble Brothers (PC.0001775), Garvin's (PC.0003967), Priority Plumbing and Heating (PC.0003626), bluefrog of Denver (PC.0004517), Payless Rooter (PC.0002478), Afford-A-Rooter (PC.0002110), Drain Terrier (PC.0004277), Mr. Rooter of Denver (PC.0004886), Plumbline Services (PC.0001039), RooterGuy (PC.0002101), Pipe It Up (PC.0003758), Superior Mile High Plumbing (PC.0004234).
- **License source for Colorado:** DORA's plumbing contractor (PC) records, read from the state's own open data copy on data.colorado.gov (dataset 7s5z-vewr, updated nightly by DORA). The DORA lookup page asks for a typed code on every search, so the open data was the practical way to check 30+ names. Every listing is Active through 2027-02-28.
- **Address rule for Colorado:** the state record gives only a mailing city and ZIP, not a street address. So the street address is matched between the company website and its map listing, and the license must match the company name with an Active status. Where the site shows no street address (Plumbline, RooterGuy, Superior Mile High), the license ZIP had to match the map listing's ZIP.
- **Name notes:** Mr. Rooter of Denver's license is held as "Mr. Rooter Plumbing of Northern Colorado" at the same Aurora ZIP as its office; Sewer Lines Only's license (SLOCO LLC) shows an out-of-state mailing address; Roto-Rooter's is held by Roto-Rooter Services Company. All three are noted in their summaries.
- **1 business page is noindex** (Kemble Brothers: its site names only 2 sewer services). It still shows on the city page.
- **City copy** in `src/cities.json`: intro, cost (Angi Denver guide: $2,922 to $7,201, average $5,029, $50 to $250 per foot), lateral owner and backup line (Denver Wastewater FAQ: city owns mains only; owner owns tap and service line; backups (303) 446-3400), permits (Denver right-of-way licenses page and the city's Aug 29, 2024 requirements for PW repairs and SUDP work), 5 FAQs. Every fact has an in-text link to its source, plus the internal link to how we check listings.
- **Failed in this round:** Denver Drain Experts (website expired), Mile High Drain (website down), Denver Sewer Pros (no license found; site footer names another company), Go Direct Services (license name and address don't match the site), Drain Right and Master Drains (no street address anywhere), Lakewood Plumbing (no Denver service named), Rooter 66 (doesn't name Denver itself), Hurricane Drain (site name and license name differ), EZ Sewer & Plumbing (site has no address; map address and license ZIP differ). No state license found for Triple S Sanitary Sewer, Douglas Sewer Lines, Apex Underground, Ed's Sewer and Water Repair, All Sewer and Plumbing Services, Denver Pipeline Solutions, Sewer Lines Plus.
- **Checks:** real build PASS 0 issues (55 pages, 47 indexable); test fixtures PASS.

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
**Step 6 — Las Vegas:** same method on the Nevada State Contractors Board records (20+ checked companies plus Las Vegas city copy). That fills the last launch city.
Rechecks due (90 days): Indianapolis by 2027-03-22, Denver and Phoenix by 2027-03-23.
