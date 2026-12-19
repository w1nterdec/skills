#!/usr/bin/env python3
"""Check that URLs return success. Usage:
  link-check.py URL [URL ...]
  link-check.py --file page.html --base https://example.com/
Extracts href/src from a file (resolving relative links against --base)
or checks URLs given on the command line. Exit 1 if any check fails."""
import re, sys, urllib.request, urllib.error
from urllib.parse import urljoin

def check(url):
    req = urllib.request.Request(url, method="HEAD",
          headers={"User-Agent": "link-check/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status
    except urllib.error.HTTPError as e:
        if e.code in (405, 403):  # some hosts reject HEAD; retry GET
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "link-check/1.0"})
                with urllib.request.urlopen(req, timeout=15) as r:
                    return r.status
            except Exception as e2:
                return getattr(e2, "code", str(e2))
        return e.code
    except Exception as e:
        return str(e)

def main(argv):
    urls = []
    if "--file" in argv:
        i = argv.index("--file"); path = argv[i+1]
        base = argv[argv.index("--base")+1] if "--base" in argv else ""
        html = open(path, encoding="utf-8", errors="ignore").read()
        for m in re.findall(r'(?:href|src)="([^"#]+)"', html):
            if m.startswith(("mailto:", "data:", "javascript:")): continue
            urls.append(urljoin(base, m) if base else m)
    else:
        urls = [a for a in argv if a.startswith("http")]
    urls = sorted(set(urls))
    if not urls:
        print("no URLs to check"); return 2
    bad = 0
    for u in urls:
        s = check(u)
        ok = isinstance(s, int) and s < 400
        print(f"{'OK ' if ok else 'BAD'} {s} {u}")
        bad += 0 if ok else 1
    print(f"{len(urls)-bad}/{len(urls)} ok")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
