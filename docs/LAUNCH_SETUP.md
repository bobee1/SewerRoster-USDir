# SewerRoster — launch setup list

Written 2026-12-23 (Step 7). These are the owner's steps; nothing here has been done yet.
Once steps 1 to 5 are done, send the `*.pages.dev` address and the preview check (Step 8) can start.

## 1. Domain (Spaceship)
- Buy **sewerroster.com** (the site is built for it: `base_url` in `src/site.json`). sewerroster.us is optional.
- If you only buy the .us, say so: `domain` and `base_url` in `src/site.json` change and the site is rebuilt, so canonicals and sitemaps point at the right address.

## 2. Add the domain to Cloudflare
- Cloudflare dashboard > Add a domain > sewerroster.com > Free plan.
- At Spaceship, replace the nameservers with the two Cloudflare gives you. It can take a few hours to switch.

## 3. Cloudflare Pages project
- Workers & Pages > Create > Pages > Connect to Git > pick **bobee1/SewerRoster-USDir** (Cloudflare's GitHub app needs access to it, as for the other bobee1 sites).
- Production branch: `main`. Framework preset: None. Build command: leave empty. Build output directory: `public`.
- The `functions/` folder (form handler) is picked up on its own. No environment variables are needed for the first deploy.
- The first deploy gives a `<project>.pages.dev` address. That address is sent `noindex` by `public/_headers`, so it can't compete with the real domain.

## 4. Resend (form emails)
- Resend > Domains > Add domain: sewerroster.com. Add the DNS records it shows in Cloudflare DNS (or use Resend's Cloudflare auto-setup), then Verify.
- Resend > API Keys > Create, with **sending access** only, for this domain.
- Cloudflare Pages project > Settings > Variables and Secrets (Production), add:
  - `RESEND_API_KEY` = the key (type **Secret**)
  - `LEAD_TO_EMAIL` = the inbox that should get quote, listing and contact requests
  - `LEAD_FROM_EMAIL` = `SewerRoster <forms@sewerroster.com>`
- Redeploy (Deployments > latest > Retry deployment) so the variables take effect. Until then the forms answer "This form is not set up yet".

## 5. Custom domain
- Pages project > Custom domains > Set up a domain: `sewerroster.com`, then also `www.sewerroster.com`.
- Send www to the bare domain with a Cloudflare redirect rule (301), so only one version is indexed.
- Optional: Pages project > Metrics > Web Analytics on. The site's security headers already allow Cloudflare's analytics script.

## Before the site is public (decisions, not setup)
- Operator name and legal effective date (`operator`, `legal_effective_date` in `src/site.json`); read the privacy policy and terms.
- Listing phones: keep company phones hidden (current setting) or show them.
- Call buyers and tracked numbers per city. Until a city has a number, the footer line "Calls to a city's SewerRoster number go to a partner network" can stay or be removed; no call button shows without a number.
- After launch: Google Search Console and Bing Webmaster Tools, submit `https://sewerroster.com/sitemap.xml`.

## Step 8 — what the preview check covers
- Every page type on desktop and phone widths: home, 4 state pages, 4 city pages, business pages (indexable and noindex), how we check listings, add your business, advertise, contact, legal pages, 404.
- City page service filter chips; links to sources open; no broken images.
- Headers on the live preview: `X-Robots-Tag: noindex` on pages.dev, security headers, `/home` and `/index.html` redirects, robots.txt and sitemaps.
- Forms: one test submission each for quote, listing and contact, checking that the email arrives at `LEAD_TO_EMAIL` (only with your OK, since it sends real email to your inbox).
- Anything that fails gets fixed, rebuilt, pushed and checked again.
