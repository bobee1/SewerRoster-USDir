# SewerRoster (sewerroster.com)

Static directory of checked sewer line repair companies, city by city.

- Build status and what comes next: [STATUS.md](STATUS.md)
- Step-by-step log: [RECORD_REGISTER.md](RECORD_REGISTER.md)
- Listing data format: [docs/DATA-FORMAT.md](docs/DATA-FORMAT.md)

## Build
```
python3 build.py           # reads src/ and data/, writes public/
python3 scripts/audit.py   # must print "PASS: 0 issues"
sh tests/run.sh            # also builds and checks a test site from tests/fixtures
```
No dependencies beyond Python 3.9+.

Cloudflare Pages: build output directory `public`, no build command (output is committed, as on the other sites).
`functions/api/lead.js` handles the quote, listing and contact forms (needs `RESEND_API_KEY`, `LEAD_TO_EMAIL`, `LEAD_FROM_EMAIL`).
Launch steps (domain, Cloudflare Pages, Resend): see `docs/LAUNCH_SETUP.md`. Tests: `sh tests/run.sh` (needs Python 3 and Node 18+).

## Layout
```
build.py               generator
src/site.json          brand, domain, switches (min listings per city, recheck days, show company phones)
src/cities.json        city registry: tracked number and local copy per city
src/states.json        states and license boards
src/services.json      fixed list of sewer services
src/pages/             home, trust and legal pages
src/guides/            guides (none yet)
data/<st>/<city>.json  listings, one file per city
functions/api/lead.js  form handler (Resend)
scripts/audit.py       site checks
tests/                 fixture data for test builds
public/                built site (committed)
```
