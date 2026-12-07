#!/usr/bin/env python3
"""Tells Bing, Yandex and other IndexNow search engines that the site's pages changed.

Run it after a push, once GitHub Pages has finished deploying:
  python3 indexnow.py              (every page in sitemap.xml)
  python3 indexnow.py zyggly/      (only the pages named)
"""
import json, re, subprocess, sys

SITE = "https://sevenkilo.com"
KEY = "55304b8ffc054a18e1923cb55a070702"

if len(sys.argv) > 1:
    urls = [f"{SITE}/{p.lstrip('/')}" for p in sys.argv[1:]]
else:
    urls = re.findall(r"<loc>(https://sevenkilo\.com/[^<]*)</loc>", open("sitemap.xml").read())
    urls = [u for u in urls if "/assets/" not in u]
body = json.dumps({"host": "sevenkilo.com", "key": KEY, "keyLocation": f"{SITE}/{KEY}.txt", "urlList": urls})
# curl uses the system certificates (python.org Python on macOS often has none)
out = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-H", "Content-Type: application/json; charset=utf-8",
                      "--data-binary", body, "https://api.indexnow.org/indexnow"], capture_output=True, text=True)
print(out.stdout, "sent", len(urls), "pages to IndexNow (200 or 202 means accepted)")
