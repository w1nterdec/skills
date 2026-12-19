#!/usr/bin/env python3
"""Validate RSS/Atom/sitemap XML. Usage:
  feed-validate.py URL [URL ...]
Fetches each URL, parses XML, reports root type and item/entry/url count.
Exit 1 if any feed is unreachable or malformed."""
import sys, urllib.request
import xml.etree.ElementTree as ET

def validate(url):
    req = urllib.request.Request(url, headers={"User-Agent": "feed-validate/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = r.read()
    root = ET.fromstring(data)  # raises on malformed XML
    tag = root.tag.split("}")[-1]
    counts = {}
    for name in ("item", "entry", "url"):
        n = sum(1 for e in root.iter() if e.tag.split("}")[-1] == name)
        if n: counts[name] = n
    return tag, counts, len(data)

def main(argv):
    urls = [a for a in argv if a.startswith("http")]
    if not urls:
        print("usage: feed-validate.py URL [URL ...]"); return 2
    bad = 0
    for u in urls:
        try:
            tag, counts, size = validate(u)
            print(f"OK  {u} root={tag} counts={counts} bytes={size}")
        except Exception as e:
            print(f"BAD {u} {e}"); bad += 1
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
