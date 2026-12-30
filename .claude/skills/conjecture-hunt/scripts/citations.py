#!/usr/bin/env python3
"""Who cites a paper, via the Semantic Scholar Graph API (no key needed; retries on rate limits).

Examples
  python citations.py arXiv:1204.6689                  # metadata + every citing paper
  python citations.py DOI:10.1142/S1793042116501396 --grep counterexample,disprove,sign change
  python citations.py arXiv:2408.04143 --refs          # the paper's own references instead

Use it twice when vetting a conjecture: (1) is the source paper cited at all, and by whom;
(2) does any citing paper already settle the conjecture (--grep on titles and abstracts).
"""
import argparse, json, sys, time, urllib.parse, urllib.request

API = "https://api.semanticscholar.org/graph/v1/paper/"

def get(path, params):
    url = API + urllib.parse.quote(path, safe=":/") + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "citations-script/1.0"})
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 5:
                time.sleep(5 * (attempt + 1))
                continue
            if e.code == 404:
                sys.exit(f"not found: {path}")
            raise

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paper", help="arXiv:XXXX.XXXXX, DOI:..., or a Semantic Scholar id")
    ap.add_argument("--refs", action="store_true", help="list references instead of citations")
    ap.add_argument("--grep", default="", help="comma-separated words; flag citing papers whose title/abstract contain any")
    a = ap.parse_args()
    meta = get(a.paper, {"fields": "title,year,venue,citationCount,externalIds"})
    print(f"{meta.get('title')} ({meta.get('year')}, {meta.get('venue') or 'no venue'}) "
          f"- cited {meta.get('citationCount')} times - ids {meta.get('externalIds')}")
    kind, key = ("references", "citedPaper") if a.refs else ("citations", "citingPaper")
    words = [w.strip().lower() for w in a.grep.split(",") if w.strip()]
    off, n = 0, 0
    while True:
        d = get(a.paper + "/" + kind, {"fields": "title,year,externalIds,abstract", "limit": 100, "offset": off})
        for row in d.get("data", []):
            p = row.get(key) or {}
            text = ((p.get("title") or "") + " " + (p.get("abstract") or "")).lower()
            hit = [w for w in words if w in text]
            ids = p.get("externalIds") or {}
            tag = ("  <-- " + ",".join(hit)) if hit else ""
            print(f"{p.get('year')} | {p.get('title')} | arXiv:{ids.get('ArXiv')} DOI:{ids.get('DOI')}{tag}")
            n += 1
        if "next" not in d:
            break
        off = d["next"]
        time.sleep(1)
    print(f"# {n} {kind}", file=sys.stderr)

if __name__ == "__main__":
    main()
