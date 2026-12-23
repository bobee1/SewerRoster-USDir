#!/usr/bin/env python3
"""SewerRoster static site generator (no dependencies, Python 3.9+).

Inputs
  src/site.json        brand, domain and site-wide switches
  src/states.json      states and their plumbing license boards
  src/cities.json      city registry: tracked number and local copy per city
  src/services.json    the services a listing can offer (fixed list)
  data/<st>/<city>.json  one file per city with every listing (see docs/DATA-FORMAT.md)
  src/pages/*.html     trust, legal and home pages (JSON front matter + HTML body)
  src/guides/*.html    guides (same format)

Output: public/  (committed; Cloudflare Pages serves it with no build command)

Run:  python3 build.py                 build the real site into public/
      python3 build.py --data DIR --cities FILE --out DIR   build from other data (tests use this)
"""
import argparse
import datetime as dt
import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"

SITE = json.loads((SRC / "site.json").read_text())
STATES = json.loads((SRC / "states.json").read_text())
CITIES = json.loads((SRC / "cities.json").read_text())
SERVICES = json.loads((SRC / "services.json").read_text())
SVC = {s["slug"]: s for s in SERVICES}
BASE = SITE["base_url"].rstrip("/")
BRAND = SITE["brand"]
TODAY = dt.date.today()

WARNINGS = []


def warn(msg):
    WARNINGS.append(msg)


def esc(s):
    return html.escape(str(s), quote=True)


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def words(h):
    return len(re.sub(r"<[^>]+>", " ", h).split())


def read_page(path):
    raw = path.read_text()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
    if not m:
        raise SystemExit(f"Missing front matter: {path}")
    meta = json.loads(m.group(1))
    meta["body"] = m.group(2)
    return meta


def tokens(text):
    rep = {"{{brand}}": BRAND, "{{domain}}": SITE["domain"], "{{base}}": BASE,
           "{{effective}}": SITE.get("legal_effective_date") or TODAY.strftime("%B %-d, %Y"),
           "{{operator}}": SITE.get("operator") or BRAND,
           "{{recheck_days}}": str(SITE["recheck_days"]),
           "{{min_listings}}": str(SITE["city_min_listings"])}
    for k, v in rep.items():
        text = text.replace(k, v)
    return text


# ---------------------------------------------------------------- data

REQUIRED = ["slug", "name", "area", "website", "services", "last_checked"]


def load_city(city, data_dir):
    path = data_dir / city["state"] / f"{city['slug']}.json"
    if not path.exists():
        return []
    raw = json.loads(path.read_text())
    out, seen = [], set()
    for i, x in enumerate(raw.get("listings", [])):
        where = f"{path.relative_to(path.parents[2]) if len(path.parents) > 2 else path} listing {i + 1}"
        miss = [k for k in REQUIRED if not x.get(k)]
        if miss:
            warn(f"{where}: missing {', '.join(miss)}; left out")
            continue
        if x["slug"] in seen:
            warn(f"{where}: duplicate slug {x['slug']}; left out")
            continue
        bad = [s for s in x["services"] if s not in SVC]
        if bad:
            warn(f"{where}: unknown services {bad}; left out")
            continue
        if not x["website"].startswith("https://") and not x["website"].startswith("http://"):
            warn(f"{where}: website must start with http(s)://; left out")
            continue
        try:
            checked = dt.date.fromisoformat(x["last_checked"])
        except ValueError:
            warn(f"{where}: last_checked must be YYYY-MM-DD; left out")
            continue
        age = (TODAY - checked).days
        if age > SITE["recheck_days"]:
            warn(f"STALE {where} ({x['name']}): last checked {age} days ago; recheck or remove")
        seen.add(x["slug"])
        x["_checked"] = checked
        out.append(x)
    # featured first (labeled), then specialists, then the rest, by name
    feat = [x for x in out if x.get("featured")][: SITE["max_featured"]]
    for x in out:
        if x.get("featured") and x not in feat:
            x["featured"] = False
            warn(f"{city['key']}: more than {SITE['max_featured']} featured listings; extras shown as normal")
    out.sort(key=lambda x: (not x.get("featured"), not x.get("specialist"), x["name"].lower()))
    return out



def biz_desc(x, c):
    d = f"{x['name']} in {city_label(c)}: sewer services, license status and service area, last checked {x['_checked'].strftime('%b %-d, %Y')}."
    if len(d) > 160:
        d = f"{x['name']} in {city_label(c)}: sewer services, license status and service area."
    return d


def biz_title(name, c, limit=62):
    """Business page title short enough not to be cut off in search results."""
    for t in (f"{name}: Sewer Line Repair in {city_label(c)} | {BRAND}",
              f"{name}: Sewer Line Repair in {city_label(c)}",
              f"{name}: Sewer Repair, {city_label(c)}"):
        if len(t) <= limit:
            return t
    tail = f": Sewer Repair, {city_label(c)}"
    return name[: limit - len(tail) - 1].rstrip(" ,&-") + "\u2026" + tail


def split_address(addr, c):
    """'2400 Main St, Carmel, IN 46032' -> (street, locality, region, postal)."""
    parts = [p.strip() for p in addr.split(",")]
    m = re.match(r"^([A-Z]{2})\s*(\d{5})?$", parts[-1]) if len(parts) >= 3 else None
    if m:
        return ", ".join(parts[:-2]), parts[-2], m.group(1), m.group(2) or ""
    return addr, c["city"], STATES[c["state"]]["abbr"], ""

def city_live(city, listings):
    return len(listings) >= SITE["city_min_listings"] and bool(city.get("intro"))


def business_indexable(x):
    return (words(x.get("summary", "")) >= 50 and bool((x.get("license") or {}).get("number"))
            and len(x["services"]) >= 3)


def cpath(city):
    return f"/{city['state']}/{city['slug']}/"


def bpath(city, x):
    return f"{cpath(city)}{x['slug']}/"


def city_label(city):
    return f"{city['city']}, {STATES[city['state']]['abbr']}"


# ---------------------------------------------------------------- layout

ICON_PHONE = ('<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="currentColor">'
              '<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.6a1 1 0 0 1-.25 1z"/></svg>')

NAV = [("Cities", "/#cities"), ("Guides", "/guides/"), ("How we check listings", "/how-we-check-listings/"),
       ("Add your business", "/add-your-business/")]
FOOT_COMPANY = [("About", "/about/"), ("How we check listings", "/how-we-check-listings/"),
                ("Add or claim your business", "/add-your-business/"), ("Advertise", "/advertise/"),
                ("Contact", "/contact/")]
FOOT_LEGAL = [("Privacy policy", "/privacy-policy/"), ("Terms of use", "/terms/"), ("Disclaimer", "/disclaimer/")]


class Site:
    def __init__(self, data_dir, out_dir):
        self.data_dir, self.out = data_dir, out_dir
        self.pages = {}  # path -> dict(html, index, state)
        self.city_data = {}
        for c in CITIES:
            ls = load_city(c, data_dir)
            self.city_data[c["key"]] = (c, ls, city_live(c, ls))
        self.live = [v for v in self.city_data.values() if v[2]]
        self.live_states = sorted({c["state"] for c, _, _ in self.live})
        self.guides = []

    # ------------------------------------------------ shell
    def layout(self, path, title, desc, body, *, index=True, schema=None, crumbs=None, state=None):
        canon = BASE + path
        robots = "index,follow" if index else "noindex,follow"
        ld = list(schema or [])
        if crumbs:
            ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + p}
                for i, (n, p) in enumerate(crumbs)]})
        ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
        crumb_html = ""
        if crumbs:
            parts = [f'<a href="{p}">{esc(n)}</a>' for n, p in crumbs[:-1]] + [f'<span aria-current="page">{esc(crumbs[-1][0])}</span>']
            crumb_html = f'<nav class="crumbs" aria-label="Breadcrumb">{" / ".join(parts)}</nav>'
        nav = "".join(f'<li><a href="{p}">{esc(l)}</a></li>' for l, p in NAV if self.exists(p))
        city_links = "".join(f'<li><a href="{cpath(c)}">{esc(city_label(c))}</a></li>' for c, _, _ in sorted(self.live, key=lambda v: v[0]["city"]))
        cols = [("Company", FOOT_COMPANY), ("Legal", FOOT_LEGAL)]
        foot = "".join(f'<div><h2 class="f-title">{t}</h2><ul>{"".join(f"<li><a href={chr(34)}{p}{chr(34)}>{esc(l)}</a></li>" for l, p in ls if self.exists(p))}</ul></div>' for t, ls in cols)
        if city_links:
            foot = f'<div><h2 class="f-title">Cities</h2><ul>{city_links}</ul></div>' + foot
        page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta name="theme-color" content="{SITE['theme_color']}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/css/site.css">
{ld_html}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap h-row">
    <a class="logo" href="/" aria-label="{BRAND} home"><img src="/img/logo.svg" width="176" height="36" alt="{BRAND}"></a>
    <nav aria-label="Main"><ul class="nav">{nav}</ul></nav>
  </div>
</header>
<main id="main" class="wrap">
{crumb_html}
{body}
</main>
<footer class="site-footer">
  <div class="wrap f-grid">
    <div class="f-brand"><img src="/img/logo-reversed.svg" width="176" height="36" alt="{BRAND}" loading="lazy">
      <p>{esc(SITE['tagline'])}. Listings are checked by hand against public records and each company's own website.</p></div>
    {foot}
  </div>
  <div class="wrap f-legal"><p>&copy; {TODAY.year} {esc(SITE.get('operator') or BRAND)}. {BRAND} is an independent directory. Calls to a city's {BRAND} number go to a partner network of local sewer pros, not to the companies listed.</p></div>
</footer>
<script src="/js/site.js" defer></script>
</body>
</html>
"""
        self.pages[path] = {"html": page, "index": index, "state": state}

    def exists(self, path):
        p = path.split("#")[0]
        if p == "/" or p in self.planned:
            return True
        return False

    # ------------------------------------------------ components
    def call_box(self, city):
        if not city.get("tracked_phone_e164"):
            return ""
        return (f'<aside class="call-box" aria-label="Call about sewer line repair in {esc(city["city"])}">'
                f'<p class="call-lead">Need a sewer pro in {esc(city["city"])} now?</p>'
                f'<a class="btn btn-call" href="tel:{esc(city["tracked_phone_e164"])}" data-city="{esc(city["key"])}">{ICON_PHONE}'
                f'<span>Call {esc(city["tracked_phone_display"])}</span></a>'
                f'<p class="call-note">Calls to this number go to a partner network of local sewer pros, not to the companies listed on this page.</p></aside>')

    def listing_card(self, city, x, link=True):
        svcs = "".join(f'<li>{esc(SVC[s]["label"])}</li>' for s in x["services"])
        tags = []
        if x.get("featured"):
            tags.append('<span class="tag tag-featured">Featured</span>')
        if x.get("specialist"):
            tags.append('<span class="tag">Sewer specialist</span>')
        if x.get("emergency_24_7"):
            tags.append('<span class="tag">24/7 (company says)</span>')
        lic = x.get("license") or {}
        lic_html = (f'<p class="lic">License {esc(lic["number"])}: {esc(lic.get("status", "status not checked"))}</p>'
                    if lic.get("number") else "")
        phone = ""
        if SITE["show_company_phones"] and x.get("phone"):
            phone = f'<p class="biz-phone">{esc(x["phone"])}</p>'
        name = f'<a href="{bpath(city, x)}">{esc(x["name"])}</a>' if link else esc(x["name"])
        filt = " ".join(x["services"] + (["emergency"] if x.get("emergency_24_7") else []))
        return (f'<article class="listing{" is-featured" if x.get("featured") else ""}" data-services="{esc(filt)}">'
                f'<h3>{name}</h3><div class="tags">{"".join(tags)}</div>'
                f'<p class="area">{esc(x["area"])}</p><ul class="svc">{svcs}</ul>{lic_html}{phone}'
                f'<p class="checked">Last checked {x["_checked"].strftime("%b %-d, %Y")}</p>'
                f'<p><a class="site-link" href="{esc(x["website"])}" rel="nofollow noopener" target="_blank">Company website</a></p></article>')

    def filters(self):
        chips = [(s["slug"], s["label"]) for s in SERVICES if s["filter"]] + [("emergency", "24/7")]
        btns = "".join(f'<button type="button" class="chip" data-filter="{k}" aria-pressed="false">{esc(l)}</button>' for k, l in chips)
        return (f'<div class="filters" role="group" aria-label="Filter by service" hidden>'
                f'<button type="button" class="chip" data-filter="" aria-pressed="true">All</button>{btns}</div>'
                f'<p class="filter-count" aria-live="polite"></p>')

    def form(self, kind, city=None):
        hidden = f'<input type="hidden" name="form" value="{kind}">'
        if city:
            hidden += f'<input type="hidden" name="city" value="{esc(city_label(city))}">'
        hp = ('<div class="hp" aria-hidden="true"><label>Company site<input name="company_site" tabindex="-1" autocomplete="off"></label></div>')
        if kind == "quote":
            fields = ('<label>Your name<input name="name" autocomplete="name" required></label>'
                      '<label>Phone<input name="phone" type="tel" autocomplete="tel" required></label>'
                      '<label>ZIP code<input name="zip" inputmode="numeric" pattern="[0-9]{5}" required></label>'
                      '<label>What is going on? (optional)<textarea name="message" rows="3"></textarea></label>'
                      f'<label class="check"><input type="checkbox" name="consent" value="yes" required> '
                      f'I agree that {BRAND} and its partner sewer pros may call or text me at this number about my request, '
                      f'including by automated means. Consent is not a condition of any purchase.</label>')
            btn = "Get quotes"
        elif kind == "listing":
            fields = ('<label>Business name<input name="business" required></label>'
                      '<label>Your name<input name="name" autocomplete="name" required></label>'
                      '<label>Email<input name="email" type="email" autocomplete="email" required></label>'
                      '<label>Phone<input name="phone" type="tel" autocomplete="tel"></label>'
                      '<label>Website<input name="website" type="url" placeholder="https://"></label>'
                      '<label>City you serve<input name="city_served" required></label>'
                      '<label>License number (optional)<input name="license"></label>'
                      '<label>Add, claim, correct or remove?<select name="request"><option>Add my business</option>'
                      '<option>Claim my listing</option><option>Correct my listing</option><option>Remove my listing</option></select></label>'
                      '<label>Details (optional)<textarea name="message" rows="3"></textarea></label>')
            btn = "Send request"
        else:
            fields = ('<label>Your name<input name="name" autocomplete="name" required></label>'
                      '<label>Email<input name="email" type="email" autocomplete="email" required></label>'
                      '<label>Message<textarea name="message" rows="4" required></textarea></label>')
            btn = "Send message"
        return (f'<form class="lead-form" method="post" action="/api/lead" novalidate>{hidden}{hp}{fields}'
                f'<button class="btn btn-primary" type="submit">{btn}</button><p class="form-status" role="status"></p></form>')

    # ------------------------------------------------ pages
    def plan(self):
        """Work out every path first so links only point at pages that exist."""
        self.planned = set()
        self.static = [read_page(p) | {"_file": p} for p in sorted((SRC / "pages").glob("*.html"))]
        for m in self.static:
            self.planned.add(m["path"])
        self.guides = [read_page(p) | {"_file": p} for p in sorted((SRC / "guides").glob("*.html"))]
        for g in self.guides:
            g["path"] = f"/guides/{g.get('slug') or g['_file'].stem}/"
            self.planned.add(g["path"])
        if self.guides:
            self.planned.add("/guides/")
        for st in self.live_states:
            self.planned.add(f"/{st}/")
        for c, ls, _ in self.live:
            self.planned.add(cpath(c))
            for x in ls:
                self.planned.add(bpath(c, x))

    def build_static(self):
        for m in self.static:
            body = tokens(m["body"])
            body = body.replace("{{city_list}}", self.city_list())
            body = body.replace("{{form_listing}}", self.form("listing"))
            body = body.replace("{{form_contact}}", self.form("contact"))
            body = body.replace("{{guide_list}}", self.guide_list())
            schema = []
            if m["path"] == "/":
                schema = [{"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": BASE + "/"},
                          {"@context": "https://schema.org", "@type": "Organization", "name": BRAND, "url": BASE + "/",
                           "logo": BASE + "/img/logo.svg"}]
            crumbs = None if m["path"] in ("/", "/404.html") else [("Home", "/"), (m.get("crumb", m["h1"]), m["path"])]
            self.layout(m["path"], tokens(m["title"]), tokens(m["description"]),
                        f'<h1>{esc(tokens(m["h1"]))}</h1>\n{body}', index=m.get("index", True), schema=schema, crumbs=crumbs)

    def city_list(self):
        if self.live:
            items = "".join(f'<li><a href="{cpath(c)}">{esc(city_label(c))}</a> <span class="count">{len(ls)} companies</span></li>'
                            for c, ls, _ in sorted(self.live, key=lambda v: v[0]["city"]))
            return f'<ul class="city-list">{items}</ul>'
        names = [city_label(self.city_data[k][0]) for k in SITE["launch_cities"] if k in self.city_data]
        return (f'<p>We are checking listings in {esc(", ".join(names[:-1]))} and {esc(names[-1])} first. '
                f'A city page opens once it has at least {SITE["city_min_listings"]} checked companies.</p>')

    def guide_list(self):
        if not self.guides:
            return ""
        lis = "".join(f'<li><a href="{g["path"]}">{esc(g["h1"])}</a></li>' for g in self.guides)
        return f'<ul class="guide-list">{lis}</ul>'

    def build_states(self):
        for st in self.live_states:
            s = STATES[st]
            cities = [(c, ls) for c, ls, _ in self.live if c["state"] == st]
            items = "".join(f'<li><a href="{cpath(c)}">Sewer line repair in {esc(c["city"])}</a> <span class="count">{len(ls)} checked companies</span></li>' for c, ls in cities)
            body = (f'<h1>Sewer Line Repair Companies in {esc(s["name"])}</h1>'
                    f'<p class="lead">{BRAND} lists sewer line repair companies in these {esc(s["name"])} cities. '
                    f'Each listing is checked against {esc(s.get("license_check") or ("the " + s["license_board"] + " where the state licenses plumbers"))}, and against the company\'s own website.</p>'
                    f'<h2>Cities we cover in {esc(s["name"])}</h2><ul class="city-list">{items}</ul>')
            self.layout(f"/{st}/", f"Sewer Line Repair in {s['name']}: Cities We Cover | {BRAND}",
                        f"Checked sewer line repair companies in {s['name']}, listed city by city with license status and services.",
                        body, crumbs=[("Home", "/"), (s["name"], f"/{st}/")], state=st)

    def build_cities(self):
        year = SITE.get("title_year") or str(TODAY.year)
        for c, ls, _ in self.live:
            s = STATES[c["state"]]
            n = len(ls)
            label = city_label(c)
            path = cpath(c)
            cards = "".join(self.listing_card(c, x) for x in ls)
            sections = []
            if c.get("cost_range"):
                sections.append(f'<h2>What sewer line repair costs in {esc(c["city"])}</h2>{c["cost_range"]}')
            if c.get("lateral_owner"):
                sections.append(f'<h2>Who owns the sewer line in {esc(c["city"])}</h2>{c["lateral_owner"]}')
            if c.get("permit_office"):
                sections.append(f'<h2>Permits for sewer work in {esc(c["city"])}</h2>{c["permit_office"]}')
            faq = c.get("faq") or []
            if faq:
                sections.append('<h2 id="faq">Frequently asked questions</h2><div class="faq">' +
                                "".join(f'<h3>{esc(f["q"])}</h3><p>{f["a"]}</p>' for f in faq) + "</div>")
            near = [self.city_data[k] for k in c.get("nearby", []) if k in self.city_data and self.city_data[k][2]]
            if near:
                sections.append("<h2>Nearby cities</h2><ul class=\"city-list\">" +
                                "".join(f'<li><a href="{cpath(nc)}">{esc(city_label(nc))}</a></li>' for nc, _, _ in near) + "</ul>")
            if self.guides:
                sections.append("<h2>Guides</h2>" + self.guide_list())
            quote = ""
            if c.get("tracked_phone_e164"):
                quote = (f'<h2 id="quotes">Get quotes from sewer pros in {esc(c["city"])}</h2>'
                         f'<p>Tell us what is going on and a partner sewer pro who covers {esc(c["city"])} will call you back.</p>{self.form("quote", c)}')
            body = (f'<h1>Sewer Line Repair in {esc(label)}: {n} Checked Companies ({year})</h1>'
                    f'<div class="lead">{c["intro"]}</div>{self.call_box(c)}'
                    f'<h2 id="companies">{n} sewer line repair companies in {esc(c["city"])}</h2>'
                    f'<p class="small-note">Sewer specialists are listed first. Every company was checked by hand; '
                    f'see <a href="/how-we-check-listings/">how we check listings</a>. Featured spots are paid and always labeled.</p>'
                    f'{self.filters()}<div class="listings">{cards}</div>{quote}{"".join(sections)}')
            schema = [{"@context": "https://schema.org", "@type": "ItemList",
                       "name": f"Sewer line repair companies in {label}", "numberOfItems": n,
                       "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": self.plumber_ld(c, x)} for i, x in enumerate(ls)]}]
            if faq:
                schema.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                    {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", f["a"])}} for f in faq]})
            self.layout(path, f"Sewer Line Repair in {label}: {n} Checked Companies ({year})",
                        f"{n} sewer line repair companies in {label}, checked by hand: services, license status and trenchless, camera and jetting options.",
                        body, schema=schema, crumbs=[("Home", "/"), (s["name"], f"/{c['state']}/"), (c["city"], path)], state=c["state"])
            for x in ls:
                self.build_business(c, x, ls)

    def plumber_ld(self, c, x):
        d = {"@type": "Plumber", "name": x["name"], "url": x["website"],
             "areaServed": {"@type": "City", "name": city_label(c)}}
        if x.get("street_address"):
            street, locality, region, postal = split_address(x["street_address"], c)
            d["address"] = {"@type": "PostalAddress", "streetAddress": street, "addressLocality": locality,
                            "addressRegion": region, "addressCountry": "US"}
            if postal:
                d["address"]["postalCode"] = postal
        lic = x.get("license") or {}
        if lic.get("number"):
            d["identifier"] = {"@type": "PropertyValue", "name": "Plumbing license", "value": lic["number"]}
        return d

    def build_business(self, c, x, ls):
        s = STATES[c["state"]]
        path = bpath(c, x)
        lic = x.get("license") or {}
        rows = [("Area", esc(x["area"])), ("Services", esc(", ".join(SVC[v]["label"] for v in x["services"])))]
        if lic.get("number"):
            rows.append(("License", f'{esc(lic["number"])} ({esc(lic.get("status", "status not checked"))}, {esc(s["license_board"])})'))
        if x.get("hours"):
            rows.append(("Hours", esc(x["hours"])))
        rows.append(("24/7 service", "Yes, according to the company" if x.get("emergency_24_7") else "Not stated by the company"))
        if SITE["show_company_phones"] and x.get("phone"):
            rows.append(("Phone", esc(x["phone"])))
        rows.append(("Website", f'<a href="{esc(x["website"])}" rel="nofollow noopener" target="_blank">{esc(re.sub(r"^https?://(www[.])?", "", x["website"]).rstrip("/"))}</a>'))
        rows.append(("Last checked", x["_checked"].strftime("%B %-d, %Y")))
        table = "".join(f"<tr><th scope=\"row\">{k}</th><td>{v}</td></tr>" for k, v in rows)
        others = [o for o in ls if o is not x][:4]
        alt = "".join(self.listing_card(c, o) for o in others)
        featured = '<p class="small-note"><span class="tag tag-featured">Featured</span> This company pays for a featured spot.</p>' if x.get("featured") else ""
        body = (f'<h1>{esc(x["name"])}: Sewer Line Repair in {esc(c["city"])}</h1>{featured}'
                f'{("<div class=" + chr(34) + "lead" + chr(34) + ">" + x["summary"] + "</div>") if x.get("summary") else ""}'
                f'<table class="facts">{table}</table>{self.call_box(c)}'
                + (f'<h2>Other sewer line repair companies in {esc(c["city"])}</h2><div class="listings">{alt}</div>' if alt else "")
                + f'<p><a href="{cpath(c)}">See all {len(ls)} companies in {esc(c["city"])}</a></p>'
                f'<h2>Is this your business?</h2><p>Claim this listing to correct details or add what we are missing. '
                f'It is free. <a href="/add-your-business/">Claim or correct this listing</a>.</p>')
        ld = dict(self.plumber_ld(c, x), **{"@context": "https://schema.org"})
        self.layout(path, biz_title(x["name"], c),
                    biz_desc(x, c),
                    body, index=business_indexable(x), schema=[ld],
                    crumbs=[("Home", "/"), (s["name"], f"/{c['state']}/"), (c["city"], cpath(c)), (x["name"], path)], state=c["state"])

    def build_guides(self):
        if not self.guides:
            return
        for g in self.guides:
            body = tokens(g["body"]).replace("{{city_links}}", self.city_list())
            ld = {"@context": "https://schema.org", "@type": "Article", "headline": g["h1"],
                  "author": {"@type": "Organization", "name": BRAND}, "dateModified": g.get("updated", TODAY.isoformat())}
            self.layout(g["path"], g["title"], g["description"], f'<h1>{esc(g["h1"])}</h1>\n{body}', schema=[ld],
                        crumbs=[("Home", "/"), ("Guides", "/guides/"), (g["h1"], g["path"])])
        self.layout("/guides/", f"Sewer Line Guides for Homeowners | {BRAND}",
                    "Plain answers to common sewer line questions: repair cost, trenchless options, warning signs and who pays.",
                    f"<h1>Sewer line guides</h1>{self.guide_list()}", crumbs=[("Home", "/"), ("Guides", "/guides/")])

    # ------------------------------------------------ write
    def write(self):
        if self.out.exists():
            shutil.rmtree(self.out)
        self.out.mkdir(parents=True)
        for path, p in self.pages.items():
            f = self.out / (path.lstrip("/") if path.endswith(".html") else path.lstrip("/") + "index.html")
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(p["html"])
        shutil.copytree(SRC / "static", self.out, dirs_exist_ok=True)
        (self.out / "css").mkdir(exist_ok=True)
        shutil.copy(SRC / "css" / "site.css", self.out / "css" / "site.css")
        (self.out / "js").mkdir(exist_ok=True)
        shutil.copy(SRC / "js" / "site.js", self.out / "js" / "site.js")
        self.write_sitemaps()

    def write_sitemaps(self):
        groups = {"site": []}
        for path, p in sorted(self.pages.items()):
            if not p["index"] or path.endswith(".html"):
                continue
            groups.setdefault(p["state"] or "site", []).append(path)
        names = []
        for g, paths in groups.items():
            if not paths:
                continue
            urls = "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{TODAY.isoformat()}</lastmod></url>" for u in paths)
            name = f"sitemap-{g}.xml"
            (self.out / name).write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                          f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
            names.append(name)
        idx = "".join(f"<sitemap><loc>{BASE}/{n}</loc></sitemap>" for n in names)
        (self.out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                              f'<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{idx}</sitemapindex>\n')
        (self.out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /api/\n\nSitemap: {BASE}/sitemap.xml\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=str(ROOT / "data"))
    ap.add_argument("--out", default=str(ROOT / "public"))
    ap.add_argument("--cities", default=str(SRC / "cities.json"))
    a = ap.parse_args()
    global CITIES
    CITIES = json.loads(Path(a.cities).read_text())
    site = Site(Path(a.data), Path(a.out))
    site.plan()
    site.build_static()
    site.build_states()
    site.build_cities()
    site.build_guides()
    site.write()
    total = sum(len(ls) for _, ls, _ in site.city_data.values())
    print(f"Built {len(site.pages)} pages into {a.out}")
    print(f"Cities live: {len(site.live)} of {len(CITIES)}; listings loaded: {total}")
    for c, ls, live in site.city_data.values():
        print(f"  {c['key']}: {len(ls)} listings, {'LIVE' if live else 'not live (needs ' + str(SITE['city_min_listings']) + '+ listings and intro)'}")
    for w in WARNINGS:
        print("WARNING:", w)
    return 0


if __name__ == "__main__":
    sys.exit(main())
