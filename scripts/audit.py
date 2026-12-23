#!/usr/bin/env python3
"""SewerRoster site check. Run after build.py; exits 1 if anything fails.

  python3 scripts/audit.py                       check public/ and data/
  python3 scripts/audit.py --out DIR --data DIR --test   check a test build

Checks: internal links resolve, one H1 per page, unique titles and descriptions,
title and description length, valid JSON-LD, no leftover {{tokens}}, banned wording,
sitemap lists only indexable pages that exist, noindex pages stay out of the sitemap,
company phone numbers hidden while show_company_phones is false, every tracked number
carries the routing note, featured listings are labeled, no stale listings in data/.
"""
import argparse
import datetime as dt
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = json.loads((ROOT / "src" / "site.json").read_text())
BANNED = ["lorem", "placeholder", "coming soon", "5-star", "five-star", "award-winning", "best in town",
          "guaranteed", "certified", "example.com"]
PHONE_RE = re.compile(r"\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.h1, self.ld, self.title, self.desc, self.robots = [], 0, [], "", "", ""
        self._t = None
        self._buf = ""

    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag in ("img", "script", "link") and (a.get("src") or (tag == "link" and a.get("rel") in ("stylesheet", "icon"))):
            self.links.append(a.get("src") or a.get("href"))
        if tag == "h1":
            self.h1 += 1
        if tag == "meta" and a.get("name") == "description":
            self.desc = a.get("content", "")
        if tag == "meta" and a.get("name") == "robots":
            self.robots = a.get("content", "")
        if tag == "svg":
            self._svg = getattr(self, "_svg", 0) + 1
        if tag == "img" and "alt" not in a:
            self.noalt = getattr(self, "noalt", 0) + 1
        if (tag == "title" and not getattr(self, "_svg", 0) and not self.title) or (tag == "script" and a.get("type") == "application/ld+json"):
            self._t, self._buf = tag, ""

    def handle_data(self, d):
        if self._t:
            self._buf += d

    def handle_endtag(self, tag):
        if tag == "svg":
            self._svg -= 1
        if tag == self._t:
            if tag == "title":
                self.title = self._buf.strip()
            else:
                self.ld.append(self._buf)
            self._t = None


def resolve(out, href):
    p = href.split("#")[0].split("?")[0]
    if not p:
        return True
    f = out / p.lstrip("/")
    return (f / "index.html").exists() if p.endswith("/") else f.exists()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "public"))
    ap.add_argument("--data", default=str(ROOT / "data"))
    ap.add_argument("--test", action="store_true", help="test build: allow TEST text and stale fixture listings")
    a = ap.parse_args()
    out, data = Path(a.out), Path(a.data)
    errs = []
    titles, descs, indexable = {}, {}, set()
    base = SITE["base_url"].rstrip("/")

    for f in sorted(out.rglob("*.html")):
        rel = "/" + str(f.relative_to(out)).replace("index.html", "")
        raw = f.read_text()
        p = Page()
        p.feed(raw)
        if p.h1 != 1:
            errs.append(f"{rel}: {p.h1} H1 tags")
        if getattr(p, "noalt", 0):
            errs.append(f"{rel}: {p.noalt} images without alt text")
        if "{{" in raw:
            errs.append(f"{rel}: leftover template token")
        low = re.sub(r"<[^>]+>", " ", raw).lower()
        for b in BANNED:
            if b in low:
                errs.append(f"{rel}: banned wording '{b}'")
        if not a.test and "test fixture" in low:
            errs.append(f"{rel}: test text in the real build")
        for href in p.links:
            if href.startswith("/") and not href.startswith("//") and not resolve(out, href):
                errs.append(f"{rel}: broken link {href}")
        for blob in p.ld:
            try:
                json.loads(blob)
            except ValueError:
                errs.append(f"{rel}: invalid JSON-LD")
        if not p.title:
            errs.append(f"{rel}: no title")
        if rel.endswith("404.html"):
            continue
        if "noindex" not in p.robots:
            indexable.add(rel)
            if len(p.title) > 70:
                errs.append(f"{rel}: title {len(p.title)} chars (max 70)")
            if not 50 <= len(p.desc) <= 160:
                errs.append(f"{rel}: description {len(p.desc)} chars (50-160)")
            if p.title in titles:
                errs.append(f"{rel}: same title as {titles[p.title]}")
            if p.desc in descs:
                errs.append(f"{rel}: same description as {descs[p.desc]}")
            titles[p.title], descs[p.desc] = rel, rel
        # listing cards
        cards = re.findall(r'<article class="listing[^"]*".*?</article>', raw, re.S)
        if not SITE["show_company_phones"]:
            for c in cards:
                if PHONE_RE.search(re.sub(r"<[^>]+>", " ", c)):
                    errs.append(f"{rel}: a company phone number is shown on a listing card")
                    break
            facts = re.search(r'<table class="facts">.*?</table>', raw, re.S)
            if facts and ">Phone<" in facts.group(0):
                errs.append(f"{rel}: company phone shown on business page")
        for c in cards:
            if "is-featured" in c and "tag-featured" not in c:
                errs.append(f"{rel}: featured listing without a Featured label")
        if "tel:" in raw and "not to the companies listed" not in raw:
            errs.append(f"{rel}: tracked number without the routing note")

    # sitemaps
    idx = out / "sitemap.xml"
    if not idx.exists():
        errs.append("sitemap.xml missing")
    else:
        listed = set()
        for sm in re.findall(r"<loc>(.*?)</loc>", idx.read_text()):
            smf = out / sm.replace(base + "/", "")
            if not smf.exists():
                errs.append(f"sitemap index points to missing {sm}")
                continue
            for u in re.findall(r"<loc>(.*?)</loc>", smf.read_text()):
                path = u.replace(base, "")
                listed.add(path)
                if path not in indexable:
                    errs.append(f"sitemap lists {path}, which is missing or noindex")
        for path in indexable - listed:
            errs.append(f"{path}: indexable but not in a sitemap")
    if not (out / "robots.txt").exists():
        errs.append("robots.txt missing")

    # stale listings in data
    if not a.test:
        today = dt.date.today()
        for df in sorted(data.rglob("*.json")):
            for x in json.loads(df.read_text()).get("listings", []):
                try:
                    age = (today - dt.date.fromisoformat(x.get("last_checked", ""))).days
                except ValueError:
                    errs.append(f"{df.relative_to(data)}: {x.get('name')}: bad or missing last_checked")
                    continue
                if age > SITE["recheck_days"]:
                    errs.append(f"{df.relative_to(data)}: {x.get('name')} last checked {age} days ago")

    pages = len(list(out.rglob("*.html")))
    if errs:
        for e in errs:
            print("FAIL:", e)
        print(f"FAIL: {len(errs)} issues across {pages} pages")
        return 1
    print(f"PASS: 0 issues ({pages} pages, {len(indexable)} indexable)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
