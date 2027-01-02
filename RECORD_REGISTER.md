# SewerRoster — Record Register

A dated log of every step. Newest entries at the bottom. Status: Done / In progress / Planned.

| # | Date | Step | Task | Status | Notes |
| --- | --- | --- | --- | --- | --- |
| 1 | 2026-12-14 | Plan | Micro-niche picked: sewer line repair | Done | Claude doc "Urgent micro-niche shortlist for the local directory" |
| 2 | 2026-12-19 | Plan | Page-one check in Phoenix, Tulsa, Sarasota | Done | Claude doc "Sewer line repair city check"; directories hold 2 of 9 spots in Tulsa and Sarasota |
| 3 | 2026-12-22 | Plan | Build plan written; city volumes pulled from Semrush | Done | Claude doc "Sewer line repair directory: build plan"; wave 1 = Indianapolis, Denver, Phoenix, Las Vegas |
| 4 | 2026-12-22 | Plan | Name check for SewerRoster (Google, USPTO) | Done | No business or trademark using it; .com and .us open on Spaceship |
| 5 | 2026-12-22 | 1 | Owner created repo and added anjam775 as collaborator | Done | github.com/bobee1/SewerRoster-USDir (empty) |
| 6 | 2026-12-22 | 1 | Read build plan and PipeMend repo for conventions | Done | Python generator, committed `public/`, Resend form function, pages.dev noindex |
| 7 | 2026-12-22 | 1 | Config and data files | Done | `src/site.json`, `src/states.json`, `src/cities.json` (4 launch cities), `src/services.json` (8 services), empty `data/<st>/<city>.json` |
| 8 | 2026-12-22 | 1 | Generator `build.py` | Done | Home, state, city, business, guide pages; listing validation; live/noindex rules; sitemaps per state |
| 9 | 2026-12-22 | 1 | Trust and legal pages | Done | About, How we check listings, Add your business, Advertise, Contact, Privacy, Terms, Disclaimer, 404 |
| 10 | 2026-12-22 | 1 | Design, logo, favicon, CSS, JS (service filter, forms) | Done | Navy #12263f, green #0b6b58, amber #f2b134 call button |
| 11 | 2026-12-22 | 1 | Form handler `functions/api/lead.js` | Done | Quote, listing and contact forms via Resend; honeypot; consent required on quotes |
| 12 | 2026-12-22 | 1 | Site checker `scripts/audit.py` and test fixtures | Done | Real build PASS 0 issues (10 pages); test build PASS 0 issues (34 pages) |
| 13 | 2026-12-22 | 1 | README, data format doc, STATUS.md, register; committed and pushed | Done | Branch `main` |
| 14 | 2026-12-22 | 2 | Indianapolis research: Google Maps (4 searches), IN Plumbing Commission (Indianapolis active corporations, 3 pages, plus name and number lookups), company websites | Done | About 30 candidates |
| 15 | 2026-12-23 | 2 | `data/in/indianapolis.json`: 8 listings passing all five checks | Done | Page hidden until 20; 2 held, 3 failed, 9 without a license found |
| 16 | 2026-12-23 | 2 | Indianapolis city copy in `src/cities.json` (intro, cost, lateral owner, permits, 5 FAQs) with source links | Done | Citizens Energy Group, Indiana PLA search, Angi cost guide |
| 17 | 2026-12-23 | 2 | `build.py`: business titles fit 70 chars; schema address uses company's own city and ZIP | Done | Real build PASS (10 pages); forced-live preview PASS (20 pages); fixtures PASS |
| 18 | 2026-12-23 | 2 | STATUS.md and register updated; committed and pushed | Done | Next: finish Indianapolis to 20, or start Denver |
| 19 | 2026-12-23 | 3 | Indianapolis: 12 more companies checked (map listings, websites, IN Plumbing Commission) | Done | 20 listings total; city page live in the build |
| 20 | 2026-12-23 | 3 | Phone-match rule clarified: name and address must match; call-tracking phone differences noted, not disqualifying | Done | Phones stay hidden on the site |
| 21 | 2026-12-23 | 3 | Build and checks | Done | Real build PASS (32 pages, 25 indexable); fixtures PASS |
| 22 | 2026-12-23 | 3 | STATUS.md and register updated; committed and pushed | Done | Next: Denver listings |
| 23 | 2026-12-23 | 4 | Denver: about 35 companies found on maps; Colorado PC license records read from the state's open data (DORA dataset on data.colorado.gov) | Done | DORA lookup page needs a typed code per search; open data used instead |
| 24 | 2026-12-23 | 4 | Denver: websites checked for sewer services, Denver service and address | Done | 21 pass; 9 failed; 7 with no state license found |
| 25 | 2026-12-23 | 4 | Colorado address rule: street address matched website vs map; license matched by name, Active status and ZIP where the site has no address | Done | State record has mailing city/ZIP only |
| 26 | 2026-12-23 | 4 | `data/co/denver.json` (21 listings) and Denver city copy (intro, cost, lateral owner, permits, 5 FAQs) with source links | Done | Denver Wastewater FAQ, Denver ROW licenses page, Denver PW/SUDP requirements (Aug 29, 2024), Angi Denver guide, DORA lookup |
| 27 | 2026-12-23 | 4 | Build and checks | Done | Real build PASS (55 pages, 47 indexable); fixtures PASS; Kemble Brothers page noindex (2 services) |
| 28 | 2026-12-23 | 4 | STATUS.md and register updated; committed and pushed | Done | Next: Phoenix (city only) |
| 29 | 2026-12-23 | 5 | Phoenix: about 40 companies found on maps; licenses checked on the Arizona ROC contractor search (azroc.my.site.com) | Done | roc.az.gov showed a human check, left untouched; azroc search needed none |
| 30 | 2026-12-23 | 5 | Phoenix: websites checked for sewer services, Phoenix service and address | Done | 22 pass; 12 failed; Alex & Bros not listed (Phoenix service not confirmed) |
| 31 | 2026-12-23 | 5 | Arizona address rule: street address matched website vs map; license matched by name/DBA, Active status and ZIP where the site has no address | Done | ROC record has mailing city/ZIP only |
| 32 | 2026-12-23 | 5 | `data/az/phoenix.json` (22 listings) and Phoenix city copy (intro, cost, lateral owner, permits, 5 FAQs) with source links | Done | City of Phoenix sewer issues page and sewer cleaning FAQ, Phoenix work-exempt-from-permit list, residential permits page, Angi Phoenix guide, ROC search |
| 33 | 2026-12-23 | 5 | Build and checks | Done | Real build PASS (79 pages, 71 indexable); fixtures PASS |
| 34 | 2026-12-23 | 5 | STATUS.md and register updated; committed and pushed | Done | Next: Las Vegas |
| 35 | 2026-12-23 | 6 | Las Vegas: about 45 companies found on maps; licenses checked on the NSCB license search (app.nvcontractorsboard.com), License Details page | Done | Automatic browser check page passed by itself; nothing clicked |
| 36 | 2026-12-23 | 6 | Las Vegas: websites checked for sewer services, Las Vegas service and address | Done | 21 pass; about 22 failed or not confirmed |
| 37 | 2026-12-23 | 6 | Nevada address rule: street address matched against the license physical address and the website or map | Done | Zoom Drain map address differs (site and license agree); listed at the license address |
| 38 | 2026-12-23 | 6 | `data/nv/las-vegas.json` (21 listings) and Las Vegas city copy (intro, cost, lateral owner, permits, 5 FAQs) with source links | Done | City of Las Vegas sewer back-up post and sewer line warranty page, "When Do I Need a Permit?" guide, Angi national guide, NSCB search |
| 39 | 2026-12-23 | 6 | Build and checks | Done | Real build PASS (102 pages, 90 indexable); fixtures PASS; all 4 launch cities live |
| 40 | 2026-12-23 | 6 | STATUS.md and register updated; committed and pushed | Done | Next: preview check after Cloudflare setup, or next wave of cities |
| 41 | 2026-12-23 | 7 | Launch setup list `docs/LAUNCH_SETUP.md` (Spaceship, Cloudflare, Pages, Resend, custom domain, open decisions, Step 8 check list) | Done | Owner's steps; nothing set up yet |
| 42 | 2026-12-23 | 7 | `functions/api/lead.js`: accepts normal form posts without JavaScript and answers with a short page | Done | JavaScript posts unchanged (JSON) |
| 43 | 2026-12-23 | 7 | Form handler test `tests/lead.test.mjs` added to `tests/run.sh` | Done | 11 of 11 pass; fake Resend call, nothing sent |
| 44 | 2026-12-23 | 7 | Build and checks; README points to the setup list | Done | Real build PASS (102 pages, 90 indexable); fixtures PASS |
| 45 | 2026-12-23 | 7 | STATUS.md and register updated; committed and pushed | Done | Next: Step 8 preview check once the pages.dev address exists |
| 46 | 2026-12-23 | 8 | Next city picked from the city check page: Chicago (710 searches a month), wave 2 | Done | Owner chose "next city" while the Cloudflare setup waits |
| 47 | 2026-12-23 | 8 | Chicago: about 60 companies found on maps; licenses checked on the City of Chicago licensed plumbing contractor list (Department of Buildings) | Done | Chicago licenses its own plumbing contractors; list current as of Dec 22, 10 PM |
| 48 | 2026-12-23 | 8 | Chicago: websites checked for sewer services, Chicago service and address | Done | 20 pass; about 40 failed or not confirmed |
| 49 | 2026-12-23 | 8 | `data/il/chicago.json` (20 listings), Chicago city copy with source links, Illinois in `src/states.json` with `license_check` | Done | Angi Chicago guide, Private Drain Program, DOB sewer permits, drain layer and plumbing contractor license pages |
| 50 | 2026-12-23 | 8 | `build.py`: state page wording uses `license_check` when a state has one | Done | Only Illinois uses it |
| 51 | 2026-12-23 | 8 | Build and checks | Done | Real build PASS (124 pages, 107 indexable); fixtures PASS; form handler PASS |
| 52 | 2026-12-23 | 8 | STATUS.md and register updated; committed and pushed | Done | Next: preview check once the pages.dev address exists, or Atlanta |
| 53 | 2026-12-23 | Research | Semrush connector checked: same trial account as the website (26,160 units after a 10-unit test) | Done | Owner chose the connector this once to spend the trial's API units |
| 54 | 2026-12-23 | Research | City volumes for 50 more metros (3 phrasings) plus 20 borough and state-name variants | Done | `docs/research/semrush-2026-12-23/city_volumes_50_metros.csv`; top: San Diego, Seattle, Salt Lake City, Portland; Madison unconfirmed |
| 55 | 2026-12-23 | Research | Guide keyword ideas (cost, trenchless, lining, bursting, camera, scope, lateral, responsibility, questions, related) | Done | `guide_*.csv`; picks in `docs/KEYWORD_RESEARCH.md` |
| 56 | 2026-12-23 | Research | Rival directories' top 50 sewer keywords: Angi, HomeAdvisor, Yelp, Thumbtack, HomeGuide, Fixr | Done | `comp_*.csv`; Angi strongest, Thumbtack and HomeGuide city pages beatable |
| 57 | 2026-12-23 | Research | Summary `docs/KEYWORD_RESEARCH.md`; STATUS.md and register updated; committed and pushed | Done | 13,460 units spent, 12,710 left. No site pages changed. Next: owner picks the next cities and guides |
| 58 | 2026-12-23 | Research | Page one (Semrush US results, top 10) for the top 10 new cities | Done | `serp_top10_new_cities.csv`; Pittsburgh has no directory, Reddit or Facebook in 8 of 10 |
| 59 | 2026-12-23 | Research | Four more phrasings for 30 cities (in [city], [city] first, with state, trenchless) | Done | `extra_phrasings_30_cities.csv`, `city_totals_30_cities.csv`; Houston and Dallas move up |
| 60 | 2026-12-23 | Research | KEYWORD_RESEARCH.md sections 4 and 5; STATUS.md and register updated; committed and pushed | Done | 2,080 units spent, 10,630 left. No site pages changed |
| 61 | 2026-12-23 | 9 | Owner picked Atlanta; about 60 Atlanta-area sewer companies found on maps and the web | Done | |
| 62 | 2026-12-23 | 9 | Georgia license lookup: verify.sos.ga.gov human check blocked the cloud browser; owner connected Chrome; plumber licenses found on GOALS licensee search | Done | Georgia licenses master plumbers as individuals; rule recorded in STATUS.md |
| 63 | 2026-12-23 | 9 | 23 MP numbers from company sites checked in GOALS: 20 active, 3 lapsed or inactive | Done | 16 companies pass all checks |
| 64 | 2026-12-23 | 9 | `data/ga/atlanta.json` (16 listings), Atlanta city copy, Georgia state entry | Done | Atlanta not live until 20 listings |
| 65 | 2026-12-23 | 9 | Build, audit, fixtures and form handler tests | PASS | 124 pages, 107 indexable, 0 issues |
| 66 | 2026-12-23 | 9 | STATUS.md and register updated; committed and pushed | Done | Next: finish Atlanta (4 more), or Houston, San Diego or Dallas, or the preview check |
| 67 | 2026-12-23 | Research | Picked 500 keywords (300 city phrasings, 200 guide and service terms) and re-checked 400 with 12-month trends | Done | `validated_500_batch*.csv`; 100 smaller-city rows reuse the first pull |
| 68 | 2026-12-23 | Research | Keyword workbook `docs/SewerRoster_keywords_2026-12-23.xlsx` (7 sheets) | Done | For use after the Semrush trial ends; no formulas |
| 69 | 2026-12-23 | Research | Semrush project SewerRoster with Position Tracking (US, desktop) | Done | API add charges units per keyword; 100 added, gathering stuck at 0; Site Audit not run (site not live) |
| 70 | 2026-12-23 | Research | KEYWORD_RESEARCH.md section 6, unit totals corrected; STATUS.md and register; committed and pushed | Done | Page-one checks were billed at 50 units a row; 2,650 units left |
| 67 | 2026-12-23 | 10 | Owner picked finish Atlanta; about 30 more metro companies checked for MP numbers on their sites | Done | |
| 68 | 2026-12-23 | 10 | 9 more MP numbers checked in GOALS through the owner's Chrome: 8 active, 1 lapsed | Done | 5 companies pass all checks |
| 69 | 2026-12-23 | 10 | 5 listings added to `data/ga/atlanta.json` (21 total); Atlanta page live | Done | 5 thin pages stay noindex |
| 70 | 2026-12-23 | 10 | Build, audit, fixtures and form handler tests | PASS | 147 pages, 125 indexable, 0 issues; 6 of 6 cities live |
| 71 | 2026-12-23 | 10 | STATUS.md and register updated; committed and pushed | Done | Next: Houston, San Diego or Dallas, or the preview check |
| 72 | 2026-12-23 | Research | Semrush Site Audit run on the owner's live sites: Pestorix 643 pages, PipeMend 148, SootMend 143, Roofstead 19 | Done | 5-project and 2-crawler trial limits; other sites not covered |
| 73 | 2026-12-23 | Research | Issues read on the Semrush website; broken-link lists pulled by API for PipeMend and SootMend | Done | LocalBusiness schema missing address on all 4 sites (762 errors) |
| 74 | 2026-12-23 | Research | `docs/SiteAudit_2026-12-23.xlsx` saved (summary, issues, broken links, fix plan); STATUS.md updated; pushed | Done | No site changes; fixes wait for the owner |
| 75 | 2026-12-23 | 11 | Houston candidates found on map listings across Houston, Katy, Sugar Land, Pearland, Pasadena, Humble, Spring | Done | About 45 companies looked at |
| 76 | 2026-12-23 | 11 | TSBPE Responsible Master Plumber list (9,432 rows) read in the owner's Chrome; state search refused the research browser | Done | Texas rule: company name on the RMP list as Current; site number must match |
| 77 | 2026-12-23 | 11 | Company sites checked for sewer work, Houston service area, address and license number | Done | 20 pass; 7 noindex for thin services; failures listed in STATUS.md |
| 78 | 2026-12-23 | 11 | `data/tx/houston.json`, Houston city copy (cost, sewer line owner, permits, 5 FAQs with source links), Texas state entry | Done | Houston page live |
| 79 | 2026-12-23 | 11 | Build, audit and tests | Done | 169 pages, 140 indexable, 0 issues; tests PASS |
| 80 | 2026-12-23 | 11 | STATUS.md and register updated; committed and pushed | Done | Next: San Diego, Dallas or Seattle, or the preview check |
| 81 | 2026-12-23 | 12 | Live preview on sewerroster.pages.dev checked on desktop and phone | Done | Nothing broken; pages were plain text with no visuals |
| 82 | 2026-12-23 | 12 | SEO check of all 169 pages and 47 source links | Done | No broken links or orphans; titles, year and rule text fixed (99054e9) |
| 83 | 2026-12-23 | 12 | Redesign draft built on branch `redesign` with own SVG art, icons, cards, FAQ accordions, share image | Done | Preview at redesign.sewerroster.pages.dev; 0 issues; tests pass |
| 84 | 2026-12-23 | 12 | STATUS.md and register updated; pushed | Done | Waiting for the owner's OK to merge the redesign |
| 85 | 2026-12-23 | 13 | 4 free photos picked on Pexels; credited, alt text, lazy-loaded from images.pexels.com; CSP updated | Done | Build box can't download from Pexels |
| 86 | 2026-12-23 | 13 | Phone menu button added | Done | Shows under 860px, no JavaScript |
| 87 | 2026-12-23 | 13 | Redesign merged into main and checked live on sewerroster.pages.dev (desktop and phone) | Done | 169 pages, 0 issues; tests pass |
| 88 | 2026-12-23 | 13 | STATUS.md and register updated; pushed | Done | Next: San Diego, Dallas or Seattle |
| 89 | 2026-12-24 | 14 | Owner asked for a more designed, less text-heavy site | Noted | Next city on hold |
| 90 | 2026-12-24 | 14 | Design v2 built on branch redesign-v2 (photo heroes, finder, city photo cards, warning signs, repair options, cost charts, new fonts) | Preview | redesign-v2.sewerroster.pages.dev |
| 91 | 2026-12-24 | 14 | 8 more Pexels photos (7 cities, home hero), credited | Done | Hotlinked from images.pexels.com |
| 92 | 2026-12-24 | 14 | Preview checked on desktop and phone; screenshots sent | Done | 169 pages, 0 issues |
| 93 | 2026-12-24 | 14 | Waiting for owner: apply design v2 or ask for changes | Closed | Owner said apply it |
| 94 | 2026-12-24 | 14 | Design v2 merged into main and checked live on sewerroster.pages.dev | Done | Next: San Diego, Dallas or Seattle |
| 95 | 2026-12-24 | 14 | Polish pass built on branch polish (hero drawing card, headline highlight, centered city cards, color accents, footer city finder, back-to-top) | Preview | polish.sewerroster.pages.dev |
| 96 | 2026-12-24 | 14 | Waiting for owner: apply the polish pass or ask for changes | Closed | Owner said apply it |
| 97 | 2026-12-24 | 14 | Polish pass merged into main and live on sewerroster.pages.dev | Done | Next: San Diego, Dallas or Seattle |
| 98 | 2026-12-24 | 14 | Polish pass undone at the owner's request; design v2 (5dee76d) back live (commit 76766cf) | Done | Polish kept on branch polish |
| 99 | 2026-12-24 | 15 | Owner picked San Diego as the next city | Closed | |
| 100 | 2026-12-24 | 15 | California license check set up: CSLB license check (status, class, business name, complaint disclosure) | Done | Rule: license number shown on the company's own site |
| 101 | 2026-12-24 | 15 | San Diego: 21 companies checked and listed; city copy from City of San Diego, Development Services, HomeGuide and Angi | Done | Live at /ca/san-diego/ |
| 102 | 2026-12-24 | 15 | Left out: E-Drains (pending discipline), Rooter Hero, Elite Rooter (complaint disclosure), Roto-Rooter (pending citation), Pipe Dream (B-2 only) | Open | Owner to say whether complaint-disclosure companies may be listed |
| 103 | 2026-12-24 | 16 | Owner picked Dallas as the next city | Closed | |
| 104 | 2026-12-24 | 16 | Texas license check: board site and public search refused the cloud browser; owner opened Chrome; Responsible Master Plumber list read there | Done | All 21 Current |
| 105 | 2026-12-24 | 16 | Dallas: 21 companies checked and listed; city copy from Dallas City Code 49-24, City of Dallas permit brochure, Angi and HomeGuide | Done | Live at /tx/dallas/ |
| 106 | 2026-12-24 | 16 | Left out Public Service Plumbers and 1-855-MegaPro: board list shows their license under another company name | Done | Can be added if the owner confirms the link |
| 107 | 2026-12-24 | 17 | Owner picked Seattle as the next city | Closed | |
| 108 | 2026-12-24 | 17 | Washington check set up: L&I contractor registration data (data.wa.gov m8qx-ubtq), read in the cloud browser | Done | Site number must match when shown |
| 109 | 2026-12-24 | 17 | Seattle: 20 companies checked and listed; city copy from Seattle Public Utilities and Angi | Done | Live at /wa/seattle/ |
| 110 | 2026-12-24 | 18 | Owner picked Salt Lake City; Utah DOPL lookup needs a reCAPTCHA picture check per search, failed three times in the cloud browser; no open data | On hold | Owner then picked Portland |
| 111 | 2026-12-24 | 18 | Owner picked Portland as the next city | Closed | |
| 112 | 2026-12-24 | 18 | Oregon check set up: Building Codes Division active license data (data.oregon.gov vhbr-cuaq), plumbing contractor licenses, read in the cloud browser | Done | Site number must match when shown |
| 113 | 2026-12-24 | 18 | Portland: 20 companies checked and listed; city copy from City of Portland, Environmental Services and Angi | Done | Live at /or/portland/ |
| 114 | 2026-12-24 | 19 | Owner picked Sacramento as the next city | Closed | |
| 115 | 2026-12-24 | 19 | Every Sacramento license read live on the CSLB detail page; stored copies can be stale (Rapid First showed active in a copy but is canceled) | Done | Read CSLB live for California cities |
| 116 | 2026-12-24 | 19 | Sacramento: 21 companies checked and listed; city copy from SacSewer, City of Sacramento, Sacramento County and Angi | Done | Live at /ca/sacramento/ |
| 117 | 2026-12-24 | 20 | Owner picked Los Angeles as the next city | Closed | |
| 118 | 2026-12-24 | 20 | Every Los Angeles license read live on the CSLB detail page; C-42 (sanitation system) accepted alongside C-36 and A | Done | Sewer Pros (pending discipline) and Rapid Plumbing (no such license) left out |
| 119 | 2026-12-24 | 20 | Los Angeles: 20 companies checked and listed; city copy from LA Sanitation, Bureau of Engineering and Angi | Done | Live at /ca/los-angeles/ |
| 120 | 2026-12-25 | 21 | Owner picked San Antonio as the next city | Closed | |
| 121 | 2026-12-25 | 21 | TSBPE RMP list read in the owner's Chrome (first load showed an error page until the owner opened the site); 23 of 24 numbers Current | Done | A & A Sewer Contractors 18787 not on the list |
| 122 | 2026-12-25 | 21 | San Antonio: 22 companies checked and listed; city copy from SAWS, City of San Antonio DSD, HomeGuide and Angi | Done | Live at /tx/san-antonio/ |
| 123 | 2026-12-25 | 22 | Owner picked Charlotte as the next city | Closed | |
| 124 | 2026-12-25 | 22 | North Carolina rule added: company name or trade name on the NC plumbing board license search with an active Plumbing Contractor classification; number must match where the site shows one | Done | Board search works in the cloud browser |
| 125 | 2026-12-25 | 22 | Charlotte: 21 companies checked and listed; city copy from Charlotte Water, Mecklenburg County Code Enforcement and Angi | Done | Live at /nc/charlotte/; Winn's license to 12/31/2026, recheck in January |
| 126 | 2026-12-25 | 23 | Owner picked San Jose as the next city | Closed | |
| 127 | 2026-12-25 | 23 | San Jose CSLB checks: 21 pass; left out Mike Counsil, Rooter Solutions, Rooter Hero, United HVAC (complaint disclosure or discipline), Drain Doctor (address mismatch) and brands with no license number on their site | Done | All read live on cslb.ca.gov on 2026-12-25 |
| 128 | 2026-12-25 | 23 | San Jose: 21 companies checked and listed; city copy from City of San José DOT sewers page, sewer backup page, sewer projects permit page and Angi national guide | Done | Live at /ca/san-jose/ |
| 129 | 2026-12-25 | 24 | Owner picked Raleigh as the next city | Closed | |
| 130 | 2026-12-25 | 24 | Raleigh NC board checks: 22 pass; Certified Plumbing (Garner) left out over banned wording in its name; Sola and Benjamin Plumbing left out (no sewer services) | Done | All read in the cloud browser on 2026-12-25; 3 licenses run to 12/31/2026 |
| 131 | 2026-12-25 | 24 | Raleigh: 21 companies checked and listed; city copy from Raleigh Water Know Your Pipes and sewer FAQ, City of Raleigh residential permit guide and Angi Raleigh cost page | Done | Live at /nc/raleigh/ |
| 132 | 2026-12-25 | 25 | Owner picked Durham as the next city | Closed | |
| 133 | 2026-12-25 | 25 | Durham NC board checks: 20 pass; Streamline and Acme left out (license numbers on their sites are not the company's), Thor's left out (no sewer services) | Done | All read in the cloud browser on 2026-12-25; 4 licenses run to 12/31/2026 |
| 134 | 2026-12-25 | 25 | Durham: 20 companies checked and listed; city copy from City of Durham sewer backups page, City-County Building and Safety and Angi national guide | Done | Live at /nc/durham/ |
| 135 | 2026-12-25 | 26 | Owner picked Greensboro as the next city | Closed | |
| 136 | 2026-12-25 | 26 | Greensboro NC board checks: 20 pass; Zoom Drain left out (site number held under another company name), Owens and Eller left out (no license found under their names) | Done | All read in the cloud browser on 2026-12-25; 1 license runs to 12/31/2026 |
| 137 | 2026-12-25 | 26 | Greensboro: 20 companies checked and listed; city copy from Greensboro Water Resources, its sewer backup policy, building permits FAQ and Angi national guide | Done | Live at /nc/greensboro/; default photo |
| 138 | 2026-12-25 | 27 | Owner picked Winston-Salem as the next city | Closed | |
| 139 | 2026-12-25 | 27 | Winston-Salem NC board checks: 20 pass; Forsyth Septic & Rooter left out (no plumbing license under its name), Benjamin Franklin East Winston-Salem left out (one site number is an individual's license) | Done | All read in the cloud browser on 2026-12-25 |
| 140 | 2026-12-25 | 27 | Winston-Salem: 20 companies checked and listed; city copy from City of Winston-Salem backup and overflow pages, Inspections Division and Angi national guide | Done | Live at /nc/winston-salem/; default photo |
| 141 | 2026-12-25 | 28 | Owner picked Wilmington NC as the next city | Closed | |
| 142 | 2026-12-25 | 28 | Wilmington NC board checks: 14 pass; Roto-Rooter Wilmington left out (site license number not on the board), Coastal Sewer and Drain left out (no license under its name); about 12 more left out because the map listing hides the street address | Done | All read in the cloud browser on 2026-12-25 |
| 143 | 2026-12-25 | 28 | Wilmington: 14 companies and city copy (CFPUA backup page and welcome book, City of Wilmington building permits page, Angi national guide) in place; page not live until 20 | Closed | Owner picked board addresses (row 144) |
| 144 | 2026-12-25 | 29 | Owner chose to use NC board addresses for Wilmington companies whose map listing hides the street address | Closed | |
| 145 | 2026-12-25 | 29 | Wilmington: 6 more pass (Coastal Care, Edgewater, Vantage, Mr. Rooter Wilmington and Brunswick, Milam, Seaside); Sewer & Drain Medic, Trenchless Pipe Restoration and Original Cape Fear Rooter have no license under their names | Done | All read in the cloud browser on 2026-12-25 |
| 146 | 2026-12-25 | 29 | Wilmington page live with 20 companies; 21 cities, 475 pages, 0 issues | Done | Live at /nc/wilmington/; default photo |
| 147 | 2026-12-25 | 30 | Owner picked Fresno CA as the next city | Closed | |
| 148 | 2026-12-25 | 30 | Fresno: 18 companies pass the CSLB check (license on site, current and active, no complaint or discipline); Lee's Air Plumbing & Heating left out (pending citation); Stedman's and General Drain left out (site and map addresses differ) | Done | All read in the cloud browser on 2026-12-25 |
| 149 | 2026-12-25 | 30 | Fresno city copy (City of Fresno property owner sewer page and responsibility document, Building and Safety, FAASTER, Angi national guide) in place; page not live until 20 | Closed | Owner picked board addresses (row 150) |
| 150 | 2026-12-25 | 31 | Owner chose to use CSLB board addresses for Fresno companies with no street address on their site or map listing | Closed | |
| 151 | 2026-12-25 | 31 | Fresno: Clovis Plumbing Services (board address) and Leedway Plumbing pass; Yang's Drain left out (PO Box only) | Done | Read in the cloud browser on 2026-12-25 |
| 152 | 2026-12-25 | 31 | Fresno page live with 20 companies; 22 cities, 496 pages, 0 issues | Done | Live at /ca/fresno/; default photo |
| 153 | 2026-12-25 | 32 | Bakersfield: 9 companies pass the CSLB check with a street address that fits (Roto-Rooter x2, Forward Bound, Cisneros Brothers, Superior Septic, Stan's, Tommy's, Liberty, America's Best) | Done | All read in the cloud browser on 2026-12-25 |
| 154 | 2026-12-25 | 32 | Bakersfield left out: A-1 (pending discipline), Rescue Hero (complaint), Do It Right (disciplinary bond, complaint), All Pro and Gametime (license under another name) | Done | |
| 155 | 2026-12-25 | 32 | Bakersfield city copy (Municipal Code 14.12.195 and 14.12.160, Development Services, Angi) in place; page not live until 20; Ron's, Top Grade, A3, Louie's need a board address | Closed | Owner picked board addresses + nearby towns (row 156) |
| 156 | 2026-12-26 | 33 | Owner chose CSLB board addresses for Bakersfield and a search of nearby Kern County towns | Closed | |
| 157 | 2026-12-26 | 33 | Bakersfield: Ron's Speedy Rooter, Top Grade, A3 and Louie's (Tehachapi) added at board addresses; 13 listings | Done | CSLB read 2026-12-25/26 |
| 158 | 2026-12-26 | 33 | Nearby towns searched; no new company shows a license on its own site and serves Bakersfield; page stays hidden at 13 | Closed | Owner chose to go live with 13 (row 159) |
| 159 | 2026-12-26 | 34 | Owner chose to take Bakersfield live with 13 and add more companies later | Closed | |
| 160 | 2026-12-26 | 34 | Per-city `min_listings` added to the build; Bakersfield set to 13; home page no longer promises 20 per city; Roto-Rooter names shortened | Done | |
| 161 | 2026-12-26 | 34 | Bakersfield page live with 13 companies; 23 cities, 510 pages, 0 issues | Done | Top up toward 20 later |
| 162 | 2026-12-26 | 35 | Owner picked Fayetteville NC as the next city | Closed | |
| 163 | 2026-12-26 | 35 | Fayetteville: 18 companies pass the NC plumbing board check (detail panels read 2026-12-26) | Done | |
| 164 | 2026-12-26 | 35 | Fayetteville city copy: PWC sewer lateral brochure, city and county permits, Angi cost | Done | |
| 165 | 2026-12-26 | 35 | Fayetteville page hidden at 18; Proflow and Affordable Plumbing clean but no street address on site or map | Closed | Owner chose board addresses (row 166) |
| 166 | 2026-12-26 | 36 | Owner chose board addresses for Proflow and Affordable Plumbing | Closed | |
| 167 | 2026-12-26 | 36 | Fayetteville page live with 20 companies; 24 cities, 531 pages, 0 issues | Done | |
| 168 | 2026-12-26 | 37 | Owner picked Austin TX as the next city | Closed | |
| 169 | 2026-12-26 | 37 | Austin: 21 companies show a license number on their site; TSBPE RMP list read in the owner's Chrome; 20 pass | Done | Zoom Drain of Central Texas left out |
| 170 | 2026-12-26 | 37 | Austin city copy: Austin Water Private Lateral Program, Development Services permits, Angi cost | Done | |
| 171 | 2026-12-26 | 37 | Austin page live with 20 companies; 25 cities, 552 pages, 0 issues | Done | |
| 172 | 2026-12-26 | 38 | Owner chose to top up Bakersfield | Closed | |
| 173 | 2026-12-26 | 38 | Bakersfield: The Plumbing Doc, Hometown Plumbing Sewer & Drain and Titan Plumbing added (CSLB read 2026-12-26); 16 listings | Done | Hometown license runs to 12/31/2026 |
| 174 | 2026-12-26 | 39 | Owner picked Fort Worth | Closed | |
| 175 | 2026-12-26 | 39 | Fort Worth: 20 companies passed the TSBPE RMP check (CSV read in the owner's Chrome 2026-12-26); about 25 others left out | Done | Service Squad left out on a street-name difference |
| 176 | 2026-12-26 | 39 | Fort Worth page live with 20 companies; 26 cities, 576 pages, 0 issues | Done | |
| 177 | 2026-12-27 | 40 | Owner picked El Paso | Closed | |
| 178 | 2026-12-27 | 40 | El Paso: only 7 companies passed the TSBPE RMP check (CSV read in the owner's Chrome 2026-12-27); most sites show no license number | Closed | Owner chose to go live with 7 |
| 179 | 2026-12-27 | 41 | El Paso page live with 7 companies (owner's choice, below the 20 rule); 27 cities, 584 pages, 0 issues | Done | Top up later |
| 180 | 2026-12-27 | 42 | Owner picked Arlington TX | Closed | |
| 181 | 2026-12-27 | 42 | Arlington: 20 companies passed the TSBPE RMP check (CSV read in the owner's Chrome 2026-12-27), 8 new and 12 rechecked from Fort Worth | Done | |
| 182 | 2026-12-27 | 42 | Arlington page live with 20 companies; 28 cities, 605 pages, 0 issues | Done | |
| 183 | 2026-12-27 | 43 | Owner picked Plano TX | Closed | |
| 184 | 2026-12-27 | 43 | Plano: 20 companies passed the TSBPE RMP check (CSV read in the owner's Chrome 2026-12-27), 11 new and 9 rechecked from Dallas | Done | Evolution and At-Ease sites redirect to unrelated domains |
| 185 | 2026-12-27 | 43 | Plano page live with 20 companies; 29 cities, 626 pages, 0 issues | Done | |
| 186 | 2026-12-27 | 44 | Owner picked Irving TX | Closed | |
| 187 | 2026-12-27 | 44 | Irving: 20 companies passed the TSBPE RMP check (CSV read in the owner's Chrome 2026-12-27), 4 new and 16 rechecked from Dallas, Arlington and Plano | Done | Tribeca Plumbing's site carries unrelated gambling text; left out |
| 188 | 2026-12-27 | 44 | Irving page live with 20 companies; 30 cities, 647 pages, 0 issues | Done | |
| 189 | 2026-12-27 | 45 | Owner picked Garland TX | Closed | |
| 190 | 2026-12-27 | 45 | Garland: 21 companies passed the TSBPE RMP check (CSV read in the owner's Chrome 2026-12-27), 10 new and 11 rechecked from Dallas, Plano and Irving | Done | |
| 191 | 2026-12-27 | 45 | Garland page live with 21 companies; 31 cities, 669 pages, 0 issues | Done | |
| 192 | 2026-12-27 | 46 | Owner picked Frisco TX | Closed | |
| 193 | 2026-12-27 | 46 | Frisco: 20 companies passed the TSBPE RMP check (CSV read in the owner's Chrome 2026-12-27), 7 new and 13 rechecked from Dallas, Plano, Irving and Garland | Done | Legacy Plumbing's license is under Ace Hardware Home Services; left out |
| 194 | 2026-12-27 | 46 | Frisco page live with 20 companies; 32 cities, 690 pages, 0 issues | Done | |
| 195 | 2026-12-27 | 47 | Owner picked McKinney TX | Closed | |
| 196 | 2026-12-27 | 47 | Owner's Chrome was unreachable at 16:44Z; owner reopened it at 17:16Z | Closed | |
| 197 | 2026-12-27 | 47 | McKinney: 22 companies passed the TSBPE RMP check (CSV read in the owner's Chrome 2026-12-27), 5 new and 17 rechecked from earlier cities | Done | |
| 198 | 2026-12-27 | 47 | McKinney page live with 22 companies; 33 cities, 713 pages, 0 issues | Done | |
| 199 | 2026-12-28 | 48 | Owner picked Corpus Christi TX | Closed | |
| 200 | 2026-12-28 | 48 | Corpus Christi: only 10 companies passed the TSBPE RMP check (CSV read in the owner's Chrome 2026-12-28) | Done | Roto-Rooter's license is under Star Republic Plumbing LLC; left out |
| 201 | 2026-12-28 | 48 | Owner chose to go live with 10 (min_listings 10); Corpus Christi added to the top-up list | Closed | |
| 202 | 2026-12-28 | 48 | Corpus Christi page live with 10 companies; 34 cities, 724 pages, 0 issues | Done | |
| 203 | 2026-12-28 | 49 | Owner picked Denton TX | Closed | |
| 204 | 2026-12-28 | 49 | Denton: 20 companies passed site, map and TSBPE RMP checks (CSV read in the owner's Chrome 2026-12-28); 13 new, 7 rechecked from earlier DFW cities | Done | Strittmatter's license is under Frymire Home Services; left out |
| 205 | 2026-12-28 | 49 | Denton page live with 20 companies; 35 cities, 745 pages, 0 issues | Done | Recheck by 2027-03-28 |
| 206 | 2026-12-28 | 50 | Owner picked Lubbock TX | Closed | |
| 207 | 2026-12-28 | 50 | Lubbock: only 15 companies passed the TSBPE RMP check (CSV read in the owner's Chrome 2026-12-28; 66 other Lubbock-area RMPs reviewed) | Done | Donnie Holland's site shows Earl's license number; left out |
| 208 | 2026-12-28 | 50 | Owner chose to go live with 15 (min_listings 15); Lubbock added to the top-up list | Closed | |
| 209 | 2026-12-28 | 50 | Lubbock page live with 15 companies; 36 cities, 761 pages, 0 issues | Done | Recheck by 2027-03-28 |
| 210 | 2026-12-28 | 51 | Owner picked Killeen TX | Closed | |
| 211 | 2026-12-28 | 51 | Killeen: only 8 companies passed the TSBPE RMP check (CSV read in the owner's Chrome 2026-12-28; about 58 other area RMPs reviewed) | Done | Humble Roots' site number is expired under another name; left out |
| 212 | 2026-12-28 | 51 | Owner chose to go live with 8 (min_listings 8); Killeen added to the top-up list | Closed | |
| 213 | 2026-12-28 | 51 | Killeen page live with 8 companies; 37 cities, 770 pages, 0 issues | Done | Recheck by 2027-03-28 |
| 214 | 2026-12-28 | 52 | Owner picked Tucson AZ | Closed | |
| 215 | 2026-12-28 | 52 | Tucson: 20 companies passed the Arizona ROC check (cloud browser 2026-12-28; Active plumbing class under own, legal or DBA name) | Done | Parker & Sons, Pioneer, Tucson Plumbing and Drain, Jobe & Sons and others left out |
| 216 | 2026-12-28 | 52 | Tucson page live with 20 companies; 38 cities, 791 pages, 0 issues | Done | Recheck by 2027-03-28 |
| 217 | 2026-12-29 | 53 | Owner picked Mesa AZ | Closed | |
| 218 | 2026-12-29 | 53 | Mesa: 20 companies passed the Arizona ROC check (cloud browser 2026-12-29; 9 first checked for Phoenix) | Done | Master Rooter, American Plumbing & Rooter and others left out |
| 219 | 2026-12-29 | 53 | Mesa page live with 20 companies; 39 cities, 812 pages, 0 issues | Done | Recheck by 2027-03-29 |
| 220 | 2026-12-29 | 54 | Owner picked Chandler AZ | Closed | |
| 221 | 2026-12-29 | 54 | Chandler: 21 companies passed the Arizona ROC check (cloud browser 2026-12-29; 18 first checked for Mesa or Phoenix) | Done | ABC, EZ Flow, American Plumbing & Rooter and Peerless left out |
| 222 | 2026-12-29 | 54 | Chandler page live with 21 companies; 40 cities, 834 pages, 0 issues | Done | Recheck by 2027-03-29 |
| 223 | 2026-12-29 | 55 | Owner picked Gilbert AZ | Closed | |
| 224 | 2026-12-29 | 55 | Gilbert: 21 companies passed the Arizona ROC check (cloud browser 2026-12-29; 20 first checked for Mesa, Chandler or Phoenix) | Done | Town pages don't say where the owner's sewer line ends; page says so |
| 225 | 2026-12-29 | 55 | Gilbert page live with 21 companies; 41 cities, 856 pages, 0 issues | Done | Recheck by 2027-03-29 |
| 226 | 2026-12-29 | 56 | Owner picked Tempe AZ | Closed | |
| 227 | 2026-12-29 | 56 | Tempe: 21 companies passed (all first checked for Mesa, Chandler or Phoenix; Robins rechecked in ROC 2026-12-29) | Done | City page doesn't say where the owner's sewer line ends; page says so |
| 228 | 2026-12-29 | 56 | ASAP Plumbing's R-62 license 327189 shows Suspended; left out of Tempe and taken off Phoenix (now 21) | Done | Same rule as Pioneer in Tucson |
| 229 | 2026-12-29 | 56 | Tempe page live with 21 companies; 42 cities, 877 pages, 0 issues | Done | Recheck by 2027-03-29 |
| 230 | 2026-12-29 | 57 | Owner picked Scottsdale AZ | Closed | |
| 231 | 2026-12-29 | 57 | Scottsdale: 28 companies passed, 2 with Scottsdale offices (Zest, Roto-Rooter Scottsdale) | Done | 7 Phoenix-page licenses rechecked in ROC |
| 232 | 2026-12-29 | 57 | Fast Layne Plumbing's CR-39 license 355998 shows Suspended; left out of Scottsdale | Open | Still on Phoenix page; owner to decide |
| 233 | 2026-12-29 | 57 | Scottsdale page live with 28 companies; 43 cities, 906 pages, 0 issues | Done | Recheck by 2027-03-29 |
| 234 | 2026-12-29 | 58 | Owner picked Colorado Springs CO | Closed | |
| 235 | 2026-12-29 | 58 | Colorado Springs: only 16 of ~50 passed; owner said "Go live with 16" | Closed | Joins top-up list |
| 236 | 2026-12-29 | 58 | Colorado Springs page live with 16 companies; 44 cities, 923 pages, 0 issues | Done | Recheck by 2027-03-29 |
| 237 | 2026-12-29 | 59 | Owner picked Glendale AZ | Closed | |
| 238 | 2026-12-29 | 59 | Glendale: 23 companies passed, Roto-Rooter with a Glendale office | Done | City page doesn't give the sewer split; page says so |
| 239 | 2026-12-29 | 59 | Glendale page live with 23 companies; 45 cities, 947 pages, 0 issues | Done | Recheck by 2027-03-29 |
| 240 | 2026-12-29 | 60 | Owner picked Kansas City MO | Closed | |
| 241 | 2026-12-29 | 60 | Kansas City: city licenses plumbing contractors; 17 of ~45 passed in CompassKC | Closed | Owner said "Go live with 17" on 2026-12-30; joins top-up list |
| 242 | 2026-12-30 | 60 | Kansas City MO page live with 17 companies; 46 cities, 966 pages, 0 issues | Done | Recheck by 2027-03-30 |
| 243 | 2026-12-30 | 61 | Owner picked Columbus OH | Closed | |
| 244 | 2026-12-30 | 61 | Columbus: 20 passed, 19 in City of Columbus BZS contractor records, 1 by OCILB license (Transit & Flow, under Uter Plumbing LLC, noted) | Closed | |
| 245 | 2026-12-30 | 61 | Columbus OH page live with 20 companies; 47 cities, 988 pages, 0 issues | Done | Recheck by 2027-03-30 |
| 246 | 2026-12-30 | 62 | Owner picked Cincinnati OH | Closed | |
| 247 | 2026-12-30 | 62 | Cincinnati: 20 passed, all by active OCILB plumbing license under their own names; 7 left out for licenses under other names | Closed | |
| 248 | 2026-12-30 | 62 | Cincinnati OH page live with 20 companies; 48 cities, 1009 pages, 0 issues | Done | Recheck by 2027-03-30 |
| 249 | 2026-12-30 | 63 | Owner picked Cleveland OH | Closed | |
| 250 | 2026-12-30 | 63 | Cleveland: 18 passed (~60 checked), all by active OCILB plumbing license under their own names; owner said go live with 18 | Closed | Top-up list |
| 251 | 2026-12-30 | 63 | Cleveland OH page live with 18 companies; 49 cities, 1028 pages, 0 issues | Done | Recheck by 2027-03-30; W.F. Hann and WyattWorks renewals by Feb 2027 |
| 252 | 2026-12-30 | 64 | Owner picked Aurora CO | Closed | |
| 253 | 2026-12-30 | 64 | Aurora: 15 passed (~60 checked), all Active Colorado PC records with no board cases; owner said go live with 15 | Closed | Top-up list |
| 254 | 2026-12-30 | 64 | Aurora CO page live with 15 companies; 50 cities, 1044 pages, 0 issues | Done | Recheck by 2027-03-30 |
| 255 | 2026-12-30 | 64 | Board cases found on 8 Denver and 3 Colorado Springs listings (earlier checks missed the case fields) | Closed | Owner: keep them for now; review at the 90-day recheck |
| 256 | 2026-12-31 | 65 | Owner picked Louisville KY | Closed | |
| 257 | 2026-12-31 | 65 | Louisville: 20 passed (~70 checked), each with an active Kentucky DHBC master plumber license under its own DBA name; Kentucky added to states | Closed | |
| 258 | 2026-12-31 | 65 | Louisville KY page live with 20 companies; 51 cities, 1066 pages, 0 issues | Done | Recheck by 2027-03-31 |
| 259 | 2026-12-31 | 66 | Owner picked Lexington KY | Closed | |
| 260 | 2026-12-31 | 66 | Lexington: 17 passed (~55 checked), each with an active Kentucky DHBC master plumber license under its own DBA name; owner said go live with 17 | Closed | Top-up list |
| 261 | 2026-12-31 | 66 | Lexington KY page live with 17 companies; 52 cities, 1084 pages, 0 issues | Done | Recheck by 2027-03-31; Elite Performance license (M8167) in early-January recheck |
| 262 | 2026-12-31 | 67 | Owner picked Toledo OH | Closed | |
| 263 | 2026-12-31 | 67 | Toledo: 9 passed (~90 checked; most sewer cleaners hold no OCILB plumbing license); owner said go live with 9 | Closed | Top-up list; city sewer contractor licenses not checked |
| 264 | 2026-12-31 | 67 | Toledo OH page live with 9 companies; 53 cities, 1094 pages, 0 issues | Done | Recheck by 2027-03-31 |
| 265 | 2026-12-31 | 68 | Owner picked Overland Park KS | Closed | |
| 266 | 2026-12-31 | 68 | Overland Park: owner said go live with 16; recount found 15 (~40 checked), each an active Johnson County DP plumbing contractor under its own name; Kansas added to states | Closed | Top-up list; county lookup shows no expiry or discipline |
| 267 | 2026-12-31 | 68 | Overland Park KS page live with 15 companies; 54 cities, 1111 pages, 0 issues | Done | Recheck by 2027-03-31 |
| 268 | 2026-12-31 | 69 | Owner picked Wichita KS; MABCD lookup shows only number and status (no holder, class, expiry or discipline), 3 of ~35 partly checked | Closed | Owner: keep Wichita on hold until other cities are covered |
| 269 | 2026-12-31 | 69 | Owner picked Olathe KS; 23 passed, each an active Johnson County DP plumbing contractor under its own name naming Olathe | Closed | |
| 270 | 2026-12-31 | 69 | Olathe KS page live with 23 companies; 55 cities, 1135 pages, 0 issues | Done | Recheck by 2027-03-31 |
| 271 | 2026-12-31 | 70 | Owner picked Shawnee KS; 24 passed, each an active Johnson County DP plumbing contractor under its own name naming Shawnee | Closed | |
| 272 | 2026-12-31 | 70 | Shawnee KS page live with 24 companies; 56 cities, 1160 pages, 0 issues | Done | Recheck by 2027-03-31 |
| 273 | 2026-12-31 | 71 | Owner picked Lenexa KS; 23 passed, each an active Johnson County DP plumbing contractor under its own name naming Lenexa | Closed | |
| 274 | 2026-12-31 | 71 | Lenexa KS page live with 23 companies; 57 cities, 1184 pages, 0 issues | Done | Recheck by 2027-03-31 |
| 275 | 2027-01-01 | 72 | Owner picked Leawood KS; 25 passed, each an active Johnson County DP plumbing contractor under its own name naming Leawood | Closed | |
| 276 | 2027-01-01 | 72 | Leawood KS page live with 25 companies; 58 cities, 1210 pages, 0 issues | Done | Recheck by 2027-04-01 |
| 277 | 2027-01-01 | 73 | Owner picked Omaha NE; Omaha's license portal can't tie most licenses to a company (1 of 5 matched); owner put Omaha on hold | On hold | 36 candidates saved in task notes |
| 278 | 2027-01-01 | 73 | Owner picked Des Moines IA; 15 passed (Iowa PMSB contractor license in the owner's Chrome, map match); 9 more checked on request, none passed; owner said go live with 15 | Closed | Top-up list |
| 279 | 2027-01-01 | 73 | Des Moines IA page live with 15 companies; Iowa added; 59 cities, 1227 pages, 0 issues | Done | Recheck by 2027-04-01 |
| 280 | 2027-01-01 | 74 | Owner picked Cedar Rapids IA; 10 passed (Iowa PMSB contractor license in the owner's Chrome, map match); owner said go live with 10 | Closed | Top-up list |
| 281 | 2027-01-01 | 74 | Cedar Rapids IA page live with 10 companies; 60 cities, 1238 pages, 0 issues | Done | Recheck by 2027-04-01 |
| 282 | 2027-01-02 | 75 | Owner picked Davenport IA; 6 of 10 passed (Iowa PMSB contractor license in the owner's Chrome, map match); owner said go live with 6 | Closed | Top-up list |
| 283 | 2027-01-02 | 75 | Davenport IA page live with 6 companies; 61 cities, 1245 pages, 0 issues | Done | Recheck by 2027-04-02 |
| 284 | 2027-01-02 | 76 | Owner picked Sioux City IA; about 30 names, 5 license-checked, 2 passed (Iowa PMSB in the owner's Chrome); owner said skip Sioux City | Closed | No page built |
| 285 | 2027-01-02 | 77 | Owner: site live on sewerroster.com; asked for pages.dev noindex, sitemap check, GA4 G-JF109YRMRX, IndexNow | Closed | — |
| 286 | 2027-01-02 | 77 | pages.dev noindex and .com indexable confirmed live; sitemap index OK (17 files, 1038 URLs); GA4 on every page (live domain only); IndexNow key + workflow, 1038 URLs sent HTTP 200 | Done | Step 78 layout/speed/images next |
| 287 | 2027-01-02 | 78 | Owner: "Start the fixes" (mobile/tablet layout, speed, same photo on many city cards) | Closed | — |
| 288 | 2027-01-02 | 78 | 26 new city photos (44 of 61), drawn cards for 17; homepage 12 cards + cities by state, 8 chips, short cost chart; footer by state; WebP photos, CSS/JS year cache; no sideways scroll at 320 to 1024 px; live checked | Done | Step 79 crawl next (owner to OK) |
| 289 | 2027-01-02 | 79 | Owner: "Start the crawl" | Closed | — |
| 290 | 2027-01-02 | 79 | Crawl: no broken internal links; duplicate title fixed; live 404/redirects/sitemaps/GA4 OK; weekly outside-link check added; 12 moved or broken source and company links fixed; 3 company sites show a certificate warning (Mile High Drain, Redline, Proflow) | Open | Owner to decide on the 3 |
| 291 | 2027-01-02 | 79 | Owner: "Take them off"; Mile High Drain (Aurora 14), Redline Plumbing (Las Vegas 20), Proflow (Fayetteville 19) removed, old pages redirect to the city page; 1242 pages | Done | Re-add when their sites work |
