"""Send changed SewerRoster pages to IndexNow (Bing, Yandex and others share it).

Usage: python3 scripts/indexnow.py <before_sha> <after_sha>   (changed pages only)
       python3 scripts/indexnow.py --all                      (every page in the sitemaps)
Only pages listed in the sitemaps (indexable pages) are sent.
"""
import json, re, subprocess, sys, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = json.loads((ROOT / "src" / "site.json").read_text())
BASE = SITE["base_url"].rstrip("/")
HOST = BASE.split("//", 1)[1]
KEY = SITE["indexnow_key"]
PUB = ROOT / "public"


def sitemap_urls():
    urls = set()
    for f in PUB.glob("sitemap-*.xml"):
        urls.update(re.findall(r"<loc>([^<]+)</loc>", f.read_text()))
    return urls


def changed_urls(before, after):
    out = subprocess.run(["git", "diff", "--name-only", before, after, "--", "public/"],
                         cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    urls = set()
    for f in out:
        if f.endswith("index.html"):
            path = "/" + f[len("public/"):-len("index.html")]
            urls.add(BASE + path)
    return urls


def main():
    allowed = sitemap_urls()
    if sys.argv[1:] == ["--all"]:
        urls = allowed
    elif len(sys.argv) == 3:
        urls = changed_urls(sys.argv[1], sys.argv[2]) & allowed
    else:
        sys.exit(__doc__)
    urls = sorted(urls)[:10000]
    if not urls:
        print("IndexNow: no changed indexable pages")
        return
    body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"{BASE}/{KEY}.txt", "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow: sent {len(urls)} URLs, HTTP {r.status}")
    except urllib.error.HTTPError as e:
        print(f"IndexNow: HTTP {e.code} {e.reason}: {e.read()[:500]!r}")
        sys.exit(1)


if __name__ == "__main__":
    main()
