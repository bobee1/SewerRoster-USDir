#!/usr/bin/env python3
"""Check every outside link in public/ and the live site's own pages.

Run by .github/workflows/linkcheck.yml (GitHub's network can reach the sites).
Prints one line per problem, then a summary. Output is plain text for the job log.
"""
import concurrent.futures as cf
import os
import re
import sys
import urllib.error
import urllib.request
from collections import defaultdict
from urllib.parse import urlparse

ROOT = os.path.join(os.path.dirname(__file__), "..", "public")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
SKIP_HOSTS = {"sewerroster.com", "www.sewerroster.com", "www.googletagmanager.com", "images.pexels.com"}

links = defaultdict(set)
for dp, _, fs in os.walk(ROOT):
    for f in fs:
        if not f.endswith(".html"):
            continue
        page = "/" + os.path.relpath(os.path.join(dp, f), ROOT).replace(os.sep, "/").replace("index.html", "")
        html = open(os.path.join(dp, f), encoding="utf-8").read()
        for u in re.findall(r'href="(https?://[^"#]+)', html):
            u = u.replace("&amp;", "&")
            if urlparse(u).netloc not in SKIP_HOSTS:
                links[u].add(page)


def fetch(u):
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(u, method=method, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
        try:
            with urllib.request.urlopen(req, timeout=25) as r:
                code, final = r.status, r.geturl()
            if method == "HEAD" and code >= 400:
                continue
            return u, code, final, ""
        except urllib.error.HTTPError as e:
            if method == "HEAD":
                continue
            return u, e.code, u, ""
        except Exception as e:  # noqa: BLE001
            if method == "HEAD":
                continue
            return u, 0, u, type(e).__name__ + ": " + str(e)[:80]
    return u, 0, u, "no answer"


bad, blocked, moved, ok = [], [], [], 0
with cf.ThreadPoolExecutor(12) as ex:
    for u, code, final, err in ex.map(fetch, sorted(links)):
        pages = sorted(links[u])
        where = f"{len(pages)} page(s), e.g. {pages[0]}"
        if code in (404, 410) or "Name or service not known" in err or "CERTIFICATE" in err:
            bad.append(f"BROKEN {code or 'ERR'} {u} | {err} | {where}")
        elif code == 0 or code >= 400:
            blocked.append(f"UNSURE {code or 'ERR'} {u} | {err} | {where}")
        else:
            ok += 1
            a, b = urlparse(u), urlparse(final)
            if a.netloc.removeprefix("www.") != b.netloc.removeprefix("www."):
                moved.append(f"MOVED {u} -> {b.scheme}://{b.netloc}{b.path} | {where}")
for line in bad + moved + blocked:
    print(line)
# UNSURE: the site refused or dropped GitHub's robot (403, 5xx, reset). These usually open fine
# in a normal browser, so check them by hand before changing anything.
print(f"SUMMARY links={len(links)} ok={ok} broken={len(bad)} moved_to_other_site={len(moved)} unsure={len(blocked)}")
sys.exit(0)
