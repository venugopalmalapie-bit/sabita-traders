"""Ping IndexNow (Bing, Yandex, etc.) with pages changed in the latest push.

Only URLs listed in sitemap.xml are sent, so redirects, noindex pages and
staff-only tools are never submitted. Run by .github/workflows/indexnow.yml.
"""
import json, os, re, subprocess, sys, urllib.request

HOST = "www.sabitatraders.com"
KEY = "f6cbf7865aefca816e01271bdaf3b063"
BASE = f"https://{HOST}/"

before, after = os.environ.get("BEFORE", ""), os.environ.get("AFTER", "HEAD")
if not before or set(before) == {"0"}:
    before = f"{after}~1"
changed = subprocess.run(["git", "diff", "--name-only", before, after],
                         capture_output=True, text=True, check=True).stdout.split()

sitemap = set(re.findall(r"<loc>([^<]+)</loc>", open("sitemap.xml", encoding="utf-8").read()))

def to_url(path):
    if not path.endswith(".html"):
        return None
    if path.endswith("index.html"):
        path = path[: -len("index.html")]
    return BASE + path

urls = sorted({u for u in map(to_url, changed) if u and u in sitemap})
# Site-wide files (sitemap, llms, robots): tell Bing the home pages changed too.
if any(p in changed for p in ("sitemap.xml", "llms.txt", "llms-full.txt", "robots.txt")):
    urls = sorted(set(urls) | {BASE, BASE + "or/"})

print(f"Changed files: {len(changed)}; URLs to ping: {len(urls)}")
for u in urls:
    print("  ", u)
if not urls:
    sys.exit(0)

body = json.dumps({"host": HOST, "key": KEY,
                   "keyLocation": f"{BASE}{KEY}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"})
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print("IndexNow response:", r.status)
except urllib.error.HTTPError as e:
    print("IndexNow error:", e.code, e.read()[:300])
    sys.exit(1 if e.code not in (202,) else 0)
