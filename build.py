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
import zlib
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from art import (icon, SERVICE_INFO, HERO_ART, owner_art, SKYLINE, photo, pex, bg_img, card_img, credit,  # noqa: E402
                 city_photo, city_media, CITY_PHOTOS, HOME_BG, SYMPTOMS, OPTIONS, DIG_WORDS)
SRC = ROOT / "src"

SITE = json.loads((SRC / "site.json").read_text())


def _ver(*parts):
    import hashlib
    return hashlib.sha1(b"".join((SRC / x).read_bytes() for x in parts)).hexdigest()[:10]


ASSET_V = {"css": _ver("css/site.css"), "js": _ver("js/site.js"), "ga": _ver("js/ga.js")}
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
    m = re.match(r"^(.*?)\s*\(([^()]+)\)$", name)
    if m:  # keep a location in brackets, so two branches of one company get different titles
        paren = f" ({m.group(2)})"
        room = limit - len(tail) - len(paren) - 1
        if room >= 12:
            return m.group(1)[:room].rstrip(" ,&-") + "\u2026" + paren + tail
    return name[: limit - len(tail) - 1].rstrip(" ,&-") + "\u2026" + tail


def split_address(addr, c):
    """'2400 Main St, Carmel, IN 46032' -> (street, locality, region, postal)."""
    parts = [p.strip() for p in addr.split(",")]
    m = re.match(r"^([A-Z]{2})\s*(\d{5})?$", parts[-1]) if len(parts) >= 3 else None
    if m:
        return ", ".join(parts[:-2]), parts[-2], m.group(1), m.group(2) or ""
    return addr, c["city"], STATES[c["state"]]["abbr"], ""

def city_live(city, listings):
    # A city can set its own lower bar (owner's call, e.g. Bakersfield at 13 while more are checked).
    return len(listings) >= city.get("min_listings", SITE["city_min_listings"]) and bool(city.get("intro"))


def business_indexable(x):
    return (words(x.get("summary", "")) >= 50 and bool((x.get("license") or {}).get("number"))
            and len(x["services"]) >= 3)


def sec(html, cls=""):
    return f'<section class="sec {cls}"><div class="wrap">{html}</div></section>'


def head(title_html, lead="", crumbs="", art="", extra="", cls="", bg="", bg_credit=""):
    """Page hero band: breadcrumbs, H1, lead, optional art on the right, optional photo background."""
    txt = f'<div class="hero-txt">{crumbs}{title_html}{lead}{extra}</div>'
    a = f'<div class="hero-art">{art}</div>' if art else ""
    b = (f'<div class="hero-bg">{bg}</div><p class="hero-credit">{bg_credit}</p>') if bg else ""
    return (f'<section class="hero {cls}{" has-art" if art else ""}{" has-bg" if bg else ""}">{b}'
            f'<div class="wrap hero-grid">{txt}{a}</div></section>')


def sec_head(title, lead="", hid="", ic="", left=False):
    i = f'<span class="sh-ic">{icon(ic, 24)}</span>' if ic else ""
    idattr = f' id="{hid}"' if hid else ""
    return (f'<div class="sec-head{" sh-left" if left else ""}">{i}<h2{idattr} class="sec-title">{esc(title)}</h2>'
            f'{"<p class=" + chr(34) + "sec-lead" + chr(34) + ">" + lead + "</p>" if lead else ""}</div>')


def symptoms_sec(city=""):
    where = f" in {esc(city)}" if city else ""
    cards = "".join(f'<li class="rv"><span class="sy-ic">{icon(i, 28)}</span><h3>{t}</h3><p>{d}</p>'
                    f'<a class="sy-next" href="/#svc-{s}">{icon("arrow", 15)}<span>{nxt}</span></a></li>' for i, t, d, s, nxt in SYMPTOMS)
    return sec(sec_head(f"Signs your sewer line needs work{where}", "Spot one of these? Each card says what it usually points to and the first step most pros take.", "signs", "question")
               + f'<ul class="symptoms">{cards}</ul>')


def options_sec():
    cards = ""
    for s, name, dig, best in OPTIONS:
        dots = "".join(f'<i class="{"on" if k < dig else ""}"></i>' for k in range(3))
        cards += (f'<li id="svc-{s}" class="rv opt s-{s}"><span class="svc-ic">{icon(s, 28)}</span><h3>{name}</h3>'
                  f'<p class="dig" aria-label="{DIG_WORDS[dig]}"><span class="dots" aria-hidden="true">{dots}</span>{DIG_WORDS[dig]}</p>'
                  f'<p><b>Good for:</b> {best}</p><p class="opt-what">{esc(SERVICE_INFO[s])}</p></li>')
    for s in ("camera", "cleaning", "trenchless"):
        cards += (f'<li id="svc-{s}" class="rv opt opt-mini s-{s}"><span class="svc-ic">{icon(s, 24)}</span><h3>{esc(SVC[s]["label"])}</h3>'
                  f'<p class="opt-what">{esc(SERVICE_INFO[s])}</p></li>')
    return sec(sec_head("Repair options, side by side", "How much of your yard each method opens up, and when pros use it.", "options", "repair")
               + f'<ul class="options">{cards}</ul>', "band-soft")


def cost_meter(c):
    b = c.get("cost_bar")
    if not b:
        return ""
    span = b["high"] - b["low"]
    pa = (b["avg"] - b["low"]) / span * 100 if span else 50
    src = (f'<a href="{esc(b["url"])}" rel="nofollow noopener" target="_blank">{esc(b["source"])}</a>' if b.get("url") else esc(b["source"]))
    return (f'<div class="meter"><ul class="m-nums"><li><small>Low end</small><b>${b["low"]:,}</b></li>'
            f'<li class="m-avg"><small>Average</small><b>${b["avg"]:,}</b></li><li><small>High end</small><b>${b["high"]:,}</b></li></ul>'
            f'<svg class="m-bar" viewBox="0 0 100 14" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="mg" x1="0" x2="1">'
            f'<stop offset="0" stop-color="#18a07f"/><stop offset=".55" stop-color="#f5b82e"/><stop offset="1" stop-color="#e2683c"/></linearGradient></defs>'
            f'<rect x="0" y="4" width="100" height="6" rx="3" fill="url(#mg)"/><rect class="m-tick" x="{pa - .6:.1f}" y="0" width="1.2" height="14"/></svg>'
            f'<p class="small-note">Source: {src}.</p></div>')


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
    def layout(self, path, title, desc, body, *, index=True, schema=None, crumbs=None, state=None, hero=None, h1=None):
        """hero: full hero html; or h1: plain heading text for a simple page band (crumbs go inside it)."""
        canon = BASE + path
        robots = "index,follow" if index else "noindex,follow"
        ld = list(schema or [])
        if crumbs:
            ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + p}
                for i, (n, p) in enumerate(crumbs)]})
        ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
        crumb_html = self.crumbs(crumbs)
        if hero is None and h1 is not None:
            hero = head(f"<h1>{esc(h1)}</h1>", crumbs=crumb_html, cls="hero-slim")
        elif hero is not None:
            hero = hero.replace("{{crumbs}}", crumb_html)
        nav = "".join(f'<li><a href="{p}">{esc(l)}</a></li>' for l, p in NAV if self.exists(p))
        live_states = sorted({c["state"] for c, _, _ in self.live}, key=lambda st: STATES[st]["name"])
        city_links = "".join(f'<li><a href="/{st}/">{esc(STATES[st]["name"])}</a></li>' for st in live_states if self.exists(f"/{st}/"))
        if city_links:
            city_links += f'<li><a href="/#cities">All {len(self.live)} cities</a></li>'
        cols = [("Company", FOOT_COMPANY), ("Legal", FOOT_LEGAL)]
        foot = "".join(f'<div><h2 class="f-title">{t}</h2><ul>{"".join(f"<li><a href={chr(34)}{p}{chr(34)}>{esc(l)}</a></li>" for l, p in ls if self.exists(p))}</ul></div>' for t, ls in cols)
        if city_links:
            foot = f'<div><h2 class="f-title">Cities by state</h2><ul>{city_links}</ul></div>' + foot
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
<meta property="og:image" content="{BASE}/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{SITE['theme_color']}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://images.pexels.com">
<link rel="preload" href="/fonts/jakarta.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/site.css?v={ASSET_V['css']}">
<script src="/js/ga.js?v={ASSET_V['ga']}" async></script>
{ld_html}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap h-row">
    <a class="logo" href="/" aria-label="{BRAND} home"><img src="/img/logo.svg" width="176" height="36" alt="{BRAND}"></a>
    <nav aria-label="Main"><ul class="nav">{nav}</ul></nav>
    <a class="btn btn-primary btn-sm h-cta" href="/#cities">{icon("search", 18)}<span>Find a company</span></a>
    <details class="m-menu"><summary aria-label="Open menu">{icon("list", 22)}<span>Menu</span></summary>
      <nav aria-label="Mobile"><ul>{nav}<li><a href="/#cities">Find a company</a></li></ul></nav></details>
  </div>
</header>
<main id="main">
{hero or ""}
{body}
</main>
<footer class="site-footer">
  <div class="wrap f-grid">
    <div class="f-brand"><img src="/img/logo-reversed.svg" width="176" height="36" alt="{BRAND}">
      <p>{esc(SITE['tagline'])}. Listings are checked by hand against public records and each company's own website.</p>
      <ul class="f-trust"><li>{icon("shield", 18)}License checked</li><li>{icon("nostar", 18)}No paid reviews</li><li>{icon("refresh", 18)}Rechecked every {SITE['recheck_days']} days</li></ul></div>
    {foot}
  </div>
  <div class="wrap f-legal"><p>&copy; {TODAY.year} {esc(SITE.get('operator') or BRAND)}. {BRAND} is an independent directory. Calls to a city's {BRAND} number go to a partner network of local sewer pros, not to the companies listed.</p></div>
</footer>
<script src="/js/site.js?v={ASSET_V['js']}" defer></script>
</body>
</html>
"""
        self.pages[path] = {"html": page, "index": index, "state": state}

    def crumbs(self, crumbs):
        if not crumbs:
            return ""
        parts = [f'<a href="{p}">{esc(n)}</a>' for n, p in crumbs[:-1]] + [f'<span aria-current="page">{esc(crumbs[-1][0])}</span>']
        return f'<nav class="crumbs" aria-label="Breadcrumb">{" <span class=sep>/</span> ".join(parts)}</nav>'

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
        svcs = "".join(f'<li class="s-{s}">{icon(s, 15)}{esc(SVC[s]["label"])}</li>' for s in x["services"])
        tags = []
        if x.get("featured"):
            tags.append('<span class="tag tag-featured">Featured</span>')
        if x.get("specialist"):
            tags.append('<span class="tag">Sewer specialist</span>')
        if x.get("emergency_24_7"):
            tags.append(f'<span class="tag tag-247">{icon("bolt", 14)}24/7 (company says)</span>')
        lic = x.get("license") or {}
        lic_html = (f'<p class="lic">{icon("badge", 18)}<span>License {esc(lic["number"])}: <b>{esc(lic.get("status", "status not checked"))}</b></span></p>'
                    if lic.get("number") else "")
        phone = ""
        if SITE["show_company_phones"] and x.get("phone"):
            phone = f'<p class="biz-phone">{esc(x["phone"])}</p>'
        name = f'<a href="{bpath(city, x)}">{esc(x["name"])}</a>' if link else esc(x["name"])
        filt = " ".join(x["services"] + (["emergency"] if x.get("emergency_24_7") else []))
        more = (f'<a class="btn btn-ghost btn-sm" href="{bpath(city, x)}">Details{icon("arrow", 16)}</a>' if link else "")
        hue = zlib.crc32(x["name"].encode()) % 6
        return (f'<article class="listing{" is-featured" if x.get("featured") else ""}" data-services="{esc(filt)}">'
                f'<div class="l-top"><span class="l-badge h{hue}" aria-hidden="true">{esc(x["name"][:1].upper())}</span>'
                f'<div class="l-name"><h3>{name}</h3><p class="area">{icon("pin", 15)}<span>{esc(x["area"])}</span></p></div></div>'
                f'{("<div class=" + chr(34) + "tags" + chr(34) + ">" + "".join(tags) + "</div>") if tags else ""}{lic_html}{phone}'
                f'<ul class="svc">{svcs}</ul>'
                f'<div class="l-foot"><p class="checked">{icon("calendar", 15)}<span>Checked {x["_checked"].strftime("%b %-d, %Y")}</span></p>'
                f'<div class="l-actions">{more}<a class="site-link" href="{esc(x["website"])}" rel="nofollow noopener" target="_blank">Website{icon("ext", 15)}</a></div></div></article>')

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
            crumbs = None if m["path"] in ("/", "/404.html") else [("Home", "/"), (m.get("crumb", m["h1"]), m["path"])]
            if m["path"] == "/":
                schema = [{"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": BASE + "/"},
                          {"@context": "https://schema.org", "@type": "Organization", "name": BRAND, "url": BASE + "/",
                           "logo": BASE + "/img/logo.svg"}]
                self.layout("/", tokens(m["title"]), tokens(m["description"]), self.home_body(),
                            schema=schema, hero=self.home_hero(tokens(m["h1"])))
                continue
            self.layout(m["path"], tokens(m["title"]), tokens(m["description"]),
                        sec(f'<div class="prose">{body}</div>'), index=m.get("index", True), crumbs=crumbs, h1=tokens(m["h1"]))

    def trust_strip(self):
        items = [("shield", "License checked", "Against the state or city license record"),
                 ("list", "Sewer work named", "On the company's own website"),
                 ("pin", "Serves the city", "Named in its own service area"),
                 ("nostar", "No paid reviews", "We never copy ratings or reviews")]
        return '<ul class="trust">' + "".join(f'<li><span class="t-ic">{icon(i, 22)}</span><span><b>{t}</b>{d}</span></li>' for i, t, d in items) + "</ul>"

    def home_hero(self, h1):
        n = sum(len(ls) for _, ls, _ in self.live)
        chips = "".join(f'<li><a href="{cpath(c)}">{esc(c["city"])}</a></li>' for c, _, _ in self.featured()[:8])
        lead = (f'<p class="lead">Licensed sewer pros in {len(self.live)} cities, each one checked by hand. '
                f'No paid reviews, no guesswork.</p>')
        stats = (f'<ul class="hero-stats"><li><b data-count="{n}">{n}</b><span>checked companies</span></li>'
                 f'<li><b data-count="{len(self.live)}">{len(self.live)}</b><span>cities</span></li>'
                 f'<li><b>100%</b><span>license checked</span></li>'
                 f'<li><b data-count="{SITE["recheck_days"]}">{SITE["recheck_days"]}</b><span>day recheck cycle</span></li></ul>')
        extra = (f'{self.finder()}<ul class="quick-cities" aria-label="Cities"><li class="qc-label">Popular:</li>{chips}</ul>{stats}')
        return (head(f'<p class="eyebrow">{icon("badge", 18)}Sewer line repair directory</p><h1>{esc(h1)}</h1>', lead=lead, extra=extra,
                     cls="hero-home", bg=bg_img(HOME_BG, eager=True), bg_credit=credit(HOME_BG))
                + f'<div class="wrap trust-wrap">{self.trust_strip()}</div>')

    def home_body(self):
        steps = [("search", "License record", "Every company starts from a public license record: the state board, or the city where the city licenses plumbers."),
                 ("globe", "Own website", "The site has to be open and name sewer work: repair, replacement, trenchless, lining, camera or jetting."),
                 ("pin", "Map listing", "The name and street address on the site must match the company's map listing."),
                 ("city", "Serves the city", "The company has to name the city itself in its service area, not only a nearby suburb."),
                 ("refresh", f"Every {SITE['recheck_days']} days", "Listings are checked again on a schedule, and companies that no longer pass are removed.")]
        steps_html = '<ol class="steps">' + "".join(
            f'<li class="rv"><span class="step-n">{k + 1}</span><span class="step-ic">{icon(i, 26)}</span><h3>{t}</h3><p>{d}</p></li>' for k, (i, t, d) in enumerate(steps)) + "</ol>"
        top = sorted(self.featured(), key=lambda v: v[0]["city"])
        return (sec(sec_head("Pick your city", "Each city page lists the companies we checked, with local costs, permits and who owns the sewer line.", "cities", "city")
                    + self.city_list([(c, ls) for c, ls, _ in top]) + self.state_city_index()
                    + self.city_credits([c for c, _, _ in top]))
                + symptoms_sec()
                + options_sec()
                + self.cost_chart_sec()
                + sec(sec_head("How every listing is checked", "A company is listed only if it passes all five checks.", "", "shield") + steps_html
                      + f'<p class="center"><a class="btn btn-ghost" href="/how-we-check-listings/">Read the full method{icon("arrow", 16)}</a></p>', "band-dark")
                + sec(f'<div class="split split-photo rv"><div class="photo-stack">{photo("trench", caption="An open trench with new pipe on a gravel bed.", crop=(640, 512))}'
                      f'{photo("dug", cls="photo photo-float", caption="Old pipes dug up for replacement.", crop=(360, 240))}</div>'
                      f'<div>{sec_head("Which part of the sewer line is yours?", "", "", "house", left=True)}'
                      f'<p>In most cities you own the pipe from your house out toward the street, and the city owns the main under the street. '
                      f'Where the split falls changes from city to city, so each city page links to the local rule.</p>'
                      f'{owner_art("most cities")}</div></div>', "band-soft")
                + sec(f'<div class="cta-band has-photo rv">{photo("pro", cls="photo cta-photo", crop=(400, 320))}'
                      f'<div><p class="eyebrow eyebrow-light">For sewer companies</p><h2>Run a sewer company?</h2><p>Listings are free. Add, claim or correct your business at any time.</p>'
                      f'<p><a class="btn btn-call" href="/add-your-business/">{icon("plus", 18)}<span>Add your business</span></a></p></div></div>'))

    def featured(self):
        live = {c["key"]: v for v in self.live for c in [v[0]]}
        keys = [k for k in SITE.get("featured_cities", []) if k in live]
        keys += [c["key"] for c, _, _ in sorted(self.live, key=lambda v: -len(v[1])) if c["key"] not in keys and c["key"] in CITY_PHOTOS]
        return [live[k] for k in keys[:12]]

    def state_city_index(self):
        by = {}
        for c, ls, _ in self.live:
            by.setdefault(c["state"], []).append(c)
        def links(cs):
            return ", ".join('<a href="%s">%s</a>' % (cpath(c), esc(c["city"])) for c in sorted(cs, key=lambda c: c["city"]))
        rows = "".join(f'<li><a class="si-state" href="/{st}/">{esc(STATES[st]["name"])}</a><span>{links(cs)}</span></li>'
                       for st, cs in sorted(by.items(), key=lambda kv: STATES[kv[0]]["name"]))
        return f'<h3 class="si-head">All {len(self.live)} cities by state</h3><ul class="state-index">{rows}</ul>'

    def finder(self):
        opts = "".join(f'<option value="{cpath(c)}">{esc(city_label(c))}</option>' for c, _, _ in sorted(self.live, key=lambda v: v[0]["city"]))
        return (f'<form class="finder" action="/" method="get" data-finder><label class="sr-only" for="find-city">Your city</label>'
                f'<span class="f-ic">{icon("pin", 22)}</span><select id="find-city" name="city"><option value="">Choose your city</option>{opts}</select>'
                f'<button class="btn btn-call" type="submit">{icon("search", 18)}<span>Find companies</span></button></form>')

    def cost_chart_sec(self):
        allrows = [(c, c["cost_bar"]) for c, _, _ in self.live if c.get("cost_bar")]
        if not allrows:
            return ""
        rows = [r for r in allrows if "how-much-does-installing" in (r[1].get("url") or "")]
        nat = [r for r in allrows if r not in rows]
        if nat:
            b = nat[0][1]
            rows.append(({"city": "Other cities (U.S. average)", "national": True}, b))
        rows.sort(key=lambda r: r[1]["avg"])
        top = max(b["high"] for _, b in rows) * 1.05
        lis = ""
        for c, b in rows:
            x1, x2, xa = b["low"] / top * 100, b["high"] / top * 100, b["avg"] / top * 100
            name = (f'<span class="b-nat">{esc(c["city"])}</span>' if c.get("national") else f'<a href="{cpath(c)}#cost">{esc(c["city"])}</a>')
            lis += (f'<li>{name}'
                    f'<svg class="bar" viewBox="0 0 100 12" preserveAspectRatio="none" aria-hidden="true">'
                    f'<rect class="b-track" x="0" y="4" width="100" height="4" rx="2"/>'
                    f'<rect class="b-range" x="{x1:.1f}" y="2" width="{x2 - x1:.1f}" height="8" rx="4"/>'
                    f'<rect class="b-avg" x="{xa - .5:.1f}" y="0" width="1" height="12"/></svg>'
                    f'<span class="b-val"><b>${b["avg"]:,}</b> average<small>${b["low"]:,} to ${b["high"]:,}</small></span></li>')
        srcs = ", ".join(f'<a href="{esc(b["url"])}" rel="nofollow noopener" target="_blank">{esc(c["city"])}</a>' for c, b in rows if b.get("url") and not c.get("national"))
        return sec(f'<div class="split cost-split rv"><div>{sec_head("What a sewer line job costs", "Typical price ranges by city, from the low end to the high end, with the average marked.", "cost", "dollar", left=True)}'
                   f'<ul class="cost-chart">{lis}</ul><p class="small-note">Figures from Angi\'s sewer line cost guides: {srcs}. Other cities use <a href="https://www.angi.com/articles/things-know-replacing-your-sewer-line.htm" rel="nofollow noopener" target="_blank">Angi\'s national guide</a>. '
                   f'Your quote depends on depth, length and what sits on top of the pipe.</p></div>'
                   f'<div>{photo("suburb", cls="photo photo-tall", caption="Digging the yard is a big part of the cost.", crop=(560, 640))}</div></div>')

    def city_credits(self, cities):
        seen, parts = set(), []
        for c in cities:
            if c["key"] not in CITY_PHOTOS:
                continue
            p = city_photo(c["key"])
            if p[0] in seen:
                continue
            seen.add(p[0])
            parts.append(f'{esc(c["city"])} by <a href="https://www.pexels.com/photo/{p[2]}/" rel="nofollow noopener" target="_blank">{esc(p[1])}</a>')
        return f'<p class="photo-credits">City photos from Pexels: {"; ".join(parts)}.</p>' if parts else ""

    def city_list(self, cities=None, small=False):
        src = cities if cities is not None else [(c, ls) for c, ls, _ in sorted(self.live, key=lambda v: v[0]["city"])]
        if src:
            items = "".join(f'<li class="rv"><a class="city-card{" cc-small" if small else ""}" href="{cpath(c)}">{city_media(c["key"])}'
                            f'<span class="cc-body"><span class="cc-state">{esc(STATES[c["state"]]["name"])}</span><span class="cc-name">{esc(c["city"])}</span>'
                            f'<span class="cc-count">{icon("badge", 16)}{len(ls)} checked companies</span></span>'
                            f'<span class="cc-go" aria-hidden="true">{icon("arrow", 20)}</span></a></li>'
                            for c, ls in src)
            return f'<ul class="city-grid">{items}</ul>'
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
            n = sum(len(ls) for _, ls in cities)
            lead = (f'<p class="lead">{n} checked companies, each one matched against {esc(s.get("license_check") or ("the " + s["license_board"]))} '
                    f'and the company\'s own website.</p>')
            first = cities[0][0]
            hero = head(f'<h1>Sewer Line Repair Companies in {esc(s["name"])}</h1>', lead=lead, crumbs="{{crumbs}}",
                        bg=bg_img(city_photo(first["key"]), eager=True), bg_credit=credit(city_photo(first["key"])), cls="hero-city")
            body = (sec(sec_head(f"Cities we cover in {s['name']}", "", "", "city") + self.city_list(cities)
                        + self.city_credits([c for c, _ in cities]))
                    + sec(self.trust_strip(), "band-soft") + symptoms_sec())
            self.layout(f"/{st}/", f"Sewer Line Repair in {s['name']}: Cities We Cover | {BRAND}",
                        f"Checked sewer line repair companies in {s['name']}, listed city by city with license status and services.",
                        body, crumbs=[("Home", "/"), (s["name"], f"/{st}/")], state=st, hero=hero)

    def build_cities(self):
        year = SITE.get("title_year") or str(TODAY.year)
        for c, ls, _ in self.live:
            s = STATES[c["state"]]
            n = len(ls)
            label = city_label(c)
            path = cpath(c)
            cards = "".join(self.listing_card(c, x) for x in ls)
            n247 = sum(1 for x in ls if x.get("emergency_24_7"))
            ntr = sum(1 for x in ls if {"trenchless", "lining", "bursting"} & set(x["services"]))
            ncam = sum(1 for x in ls if "camera" in x["services"])
            stats = (f'<ul class="hero-stats"><li><b data-count="{n}">{n}</b><span>checked companies</span></li><li><b data-count="{ncam}">{ncam}</b><span>offer camera inspection</span></li>'
                     f'<li><b data-count="{ntr}">{ntr}</b><span>offer trenchless or lining</span></li><li><b data-count="{n247}">{n247}</b><span>say they work 24/7</span></li></ul>')
            ph = city_photo(c["key"])
            ctas = (f'<div class="hero-ctas"><a class="btn btn-call" href="#companies">{icon("list", 18)}<span>See the {n} companies</span></a>'
                    + (f'<a class="btn btn-line" href="#cost">{icon("dollar", 18)}<span>Typical cost</span></a>' if c.get("cost_range") else "") + "</div>")
            hero = head(f'<h1>Sewer Line Repair in {esc(label)}: {n} Checked Companies ({year})</h1>',
                        lead=f'<p class="lead">Licensed sewer pros who serve {esc(c["city"])}, checked by hand. Compare services, license status and 24/7 options.</p>',
                        crumbs="{{crumbs}}", extra=ctas + stats + self.call_box(c), cls="hero-city", bg=bg_img(ph, eager=True), bg_credit=credit(ph))
            checks = [("badge", f'License matched with the {esc(c.get("license_board") or s["license_board"])}'),
                      ("globe", "Sewer work named on the company's own website"),
                      ("pin", f'{esc(c["city"])} named in its own service area'),
                      ("refresh", f'Checked again every {SITE["recheck_days"]} days')]
            intro = sec(f'<div class="intro-grid rv"><div class="intro-txt"><p class="eyebrow">{icon("shield", 18)}How these listings were picked</p>{c["intro"]}</div>'
                        f'<ul class="checklist">' + "".join(f'<li>{icon(i, 20)}<span>{t}</span></li>' for i, t in checks) + "</ul></div>", "intro-band")
            sub = [("companies", "Companies")]
            info = ""
            if c.get("cost_range"):
                sub.append(("cost", "Cost"))
                info += sec(f'<div class="split cost-split rv"><div>{sec_head(f"What sewer line repair costs in {c["city"]}", "", "cost", "dollar", left=True)}'
                            f'{cost_meter(c)}<div class="src-text">{c["cost_range"]}</div></div>'
                            f'<div>{photo("suburb", cls="photo photo-tall", caption="Digging the yard is a big part of the cost of a sewer line job.", crop=(560, 640))}</div></div>', "band-soft")
            cards2 = ""
            if c.get("permit_office"):
                sub.append(("permits", "Permits"))
                cards2 += (f'<article id="permits" class="panel rv"><span class="p-ic">{icon("doc", 26)}</span>'
                           f'<h2>Permits for sewer work in {esc(c["city"])}</h2>{c["permit_office"]}</article>')
            if c.get("lateral_owner"):
                sub.append(("owner", "Who owns the line"))
                cards2 += (f'<article id="owner" class="panel panel-wide rv"><span class="p-ic">{icon("house", 26)}</span>'
                           f'<h2>Who owns the sewer line in {esc(c["city"])}</h2><div class="split"><div>{c["lateral_owner"]}</div><div>{owner_art(esc(c["city"]))}</div></div></article>')
            if cards2:
                info += sec(f'<div class="panels">{cards2}</div>')
            sub.append(("signs", "Warning signs"))
            faq = c.get("faq") or []
            faq_html = ""
            if faq:
                sub.append(("faq", "FAQ"))
                faq_html = sec(sec_head("Frequently asked questions", "", "faq", "question") + '<div class="faq">' +
                               "".join(f'<details class="rv"><summary>{icon("question", 20)}<span>{esc(f["q"])}</span>{icon("chevron", 18, "ic chev")}</summary><div class="faq-a">{f["a"]}</div></details>' for f in faq) + "</div>", "band-soft")
            near = [(nc, nls) for nc, nls, ok in (self.city_data[k] for k in c.get("nearby", []) if k in self.city_data) if ok]
            near_html = (sec(sec_head("Nearby cities", "", "", "city") + self.city_list(near, small=True) + self.city_credits([x for x, _ in near])) if near else "")
            quote = ""
            if c.get("tracked_phone_e164"):
                quote = sec(f'<h2 id="quotes" class="sec-title">Get quotes from sewer pros in {esc(c["city"])}</h2>'
                            f'<p>Tell us what is going on and a partner sewer pro who covers {esc(c["city"])} will call you back.</p>{self.form("quote", c)}', "band-soft")
            subnav = '<nav class="subnav" aria-label="On this page"><div class="wrap"><ul>' + "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t in sub) + "</ul></div></nav>"
            body = (subnav + intro
                    + sec(f'<div class="list-head"><div>{sec_head(f"{n} sewer line repair companies in {c["city"]}", "Sewer specialists are listed first. Featured spots are paid and always labeled.", "companies", "list", left=True)}</div></div>'
                          f'{self.filters()}<div class="listings">{cards}</div>')
                    + quote + info + symptoms_sec(c["city"]) + options_sec() + faq_html + near_html
                    + sec(f'<div class="cta-band rv"><div><p class="eyebrow eyebrow-light">For sewer companies</p><h2>Run a sewer company in {esc(c["city"])}?</h2><p>Listings are free. Add, claim or correct your business at any time.</p></div>'
                          f'<a class="btn btn-call" href="/add-your-business/">{icon("plus", 18)}<span>Add your business</span></a></div>'))
            schema = [{"@context": "https://schema.org", "@type": "ItemList",
                       "name": f"Sewer line repair companies in {label}", "numberOfItems": n,
                       "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": self.plumber_ld(c, x)} for i, x in enumerate(ls)]}]
            if faq:
                schema.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                    {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", f["a"])}} for f in faq]})
            self.layout(path, f"Sewer Line Repair in {label}: {n} Checked Companies ({year})",
                        f"{n} sewer line repair companies in {label}, checked by hand: services, license status and trenchless, camera and jetting options.",
                        body, schema=schema, crumbs=[("Home", "/"), (s["name"], f"/{c['state']}/"), (c["city"], path)], state=c["state"], hero=hero)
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
        rows = [("pin", "Area", esc(x["area"]))]
        if lic.get("number"):
            rows.append(("shield", "License", f'{esc(lic["number"])} ({esc(lic.get("status", "status not checked"))}, {esc(lic.get("board") or c.get("license_board") or s["license_board"])})'))
        if x.get("hours"):
            rows.append(("clock", "Hours", esc(x["hours"])))
        rows.append(("clock", "24/7 service", "Yes, according to the company" if x.get("emergency_24_7") else "Not stated by the company"))
        if SITE["show_company_phones"] and x.get("phone"):
            rows.append(("globe", "Phone", esc(x["phone"])))
        rows.append(("globe", "Website", f'<a href="{esc(x["website"])}" rel="nofollow noopener" target="_blank">{esc(re.sub(r"^https?://(www[.])?", "", x["website"]).rstrip("/"))}</a>'))
        rows.append(("calendar", "Last checked", x["_checked"].strftime("%B %-d, %Y")))
        table = "".join(f'<tr><th scope="row">{icon(i, 18)}<span>{k}</span></th><td>{v}</td></tr>' for i, k, v in rows)
        others = [o for o in ls if o is not x][:3]
        alt = "".join(self.listing_card(c, o) for o in others)
        featured = '<p class="small-note"><span class="tag tag-featured">Featured</span> This company pays for a featured spot.</p>' if x.get("featured") else ""
        tiles = [("badge", "License", esc(lic.get("status", "not checked")) if lic.get("number") else "Not listed"),
                 ("list", "Sewer services", str(len(x["services"]))),
                 ("bolt", "24/7", "Company says yes" if x.get("emergency_24_7") else "Not stated"),
                 ("calendar", "Last checked", x["_checked"].strftime("%b %-d, %Y"))]
        tiles_html = '<ul class="tiles">' + "".join(f'<li><span class="t-ic">{icon(i, 22)}</span><span><small>{k}</small><b>{v}</b></span></li>' for i, k, v in tiles) + "</ul>"
        ctas = (f'<div class="hero-ctas"><a class="btn btn-call" href="{esc(x["website"])}" rel="nofollow noopener" target="_blank">{icon("ext", 18)}<span>Visit website</span></a>'
                f'<a class="btn btn-line" href="{cpath(c)}">All {len(ls)} in {esc(c["city"])}</a></div>')
        hue = zlib.crc32(x["name"].encode()) % 6
        ph = city_photo(c["key"])
        hero = head(f'<div class="biz-id"><span class="l-badge l-badge-xl h{hue}" aria-hidden="true">{esc(x["name"][:1].upper())}</span>'
                    f'<div><h1>{esc(x["name"])}: Sewer Line Repair in {esc(c["city"])}</h1>'
                    f'<p class="hero-area">{icon("pin", 18)}<span>{esc(x["area"])}</span></p></div></div>', crumbs="{{crumbs}}",
                    extra=ctas, cls="hero-biz", bg=bg_img(ph), bg_credit=credit(ph))
        svc = '<ul class="svc-tiles">' + "".join(f'<li class="s-{v}"><span class="svc-ic">{icon(v, 24)}</span><b>{esc(SVC[v]["label"])}</b><span>{esc(SERVICE_INFO[v])}</span></li>' for v in x["services"]) + "</ul>"
        ask = ["Is the permit in the written quote?", "Will you run a camera before and after the work?",
               "Which method do you suggest, and why?", "Who restores the yard, driveway or sidewalk?", "What warranty comes with the work?"]
        ask_html = ('<aside class="ask-card"><h2>Questions to ask before you hire</h2><ul class="checklist">'
                    + "".join(f'<li>{icon("check", 20)}<span>{q}</span></li>' for q in ask) + "</ul></aside>")
        main = (f'{featured}{tiles_html}<h2 class="sec-title">About {esc(x["name"])}</h2>'
                f'{("<div class=" + chr(34) + "prose" + chr(34) + ">" + x["summary"] + "</div>") if x.get("summary") else ""}'
                f'<h2 class="sec-title">Sewer services it names</h2>{svc}')
        side = f'<aside class="facts-card"><h2>Listing facts</h2><table class="facts">{table}</table></aside>{self.call_box(c)}{ask_html}'
        body = (sec(f'<div class="biz-grid"><div>{main}</div><div class="biz-side">{side}</div></div>')
                + (sec(sec_head(f"Other sewer line repair companies in {c['city']}", "", "", "list") + f'<div class="listings">{alt}</div>'
                       f'<p class="center"><a class="btn btn-ghost" href="{cpath(c)}">See all {len(ls)} companies in {esc(c["city"])}{icon("arrow", 16)}</a></p>', "band-soft") if alt else "")
                + sec(f'<div class="cta-band"><div><p class="eyebrow eyebrow-light">Is this your business?</p><h2>Claim this listing</h2><p>Correct details or add what we are missing. It is free.</p></div>'
                      f'<a class="btn btn-call" href="/add-your-business/">{icon("plus", 18)}<span>Claim or correct this listing</span></a></div>'))
        ld = dict(self.plumber_ld(c, x), **{"@context": "https://schema.org"})
        self.layout(path, biz_title(x["name"], c), biz_desc(x, c),
                    body, index=business_indexable(x), schema=[ld],
                    crumbs=[("Home", "/"), (s["name"], f"/{c['state']}/"), (c["city"], cpath(c)), (x["name"], path)], state=c["state"], hero=hero)

    def build_guides(self):
        if not self.guides:
            return
        for g in self.guides:
            body = tokens(g["body"]).replace("{{city_links}}", self.city_list())
            ld = {"@context": "https://schema.org", "@type": "Article", "headline": g["h1"],
                  "author": {"@type": "Organization", "name": BRAND}, "dateModified": g.get("updated", TODAY.isoformat())}
            self.layout(g["path"], g["title"], g["description"], sec(f'<div class="prose">{body}</div>'), schema=[ld],
                        crumbs=[("Home", "/"), ("Guides", "/guides/"), (g["h1"], g["path"])], h1=g["h1"])
        self.layout("/guides/", f"Sewer Line Guides for Homeowners | {BRAND}",
                    "Plain answers to common sewer line questions: repair cost, trenchless options, warning signs and who pays.",
                    sec(self.guide_list()), crumbs=[("Home", "/"), ("Guides", "/guides/")], h1="Sewer line guides")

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
        shutil.copy(SRC / "js" / "ga.js", self.out / "js" / "ga.js")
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
        print(f"  {c['key']}: {len(ls)} listings, {'LIVE' if live else 'not live (needs ' + str(c.get('min_listings', SITE['city_min_listings'])) + '+ listings and intro)'}")
    for w in WARNINGS:
        print("WARNING:", w)
    return 0


if __name__ == "__main__":
    sys.exit(main())
