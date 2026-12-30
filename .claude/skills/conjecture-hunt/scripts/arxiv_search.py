#!/usr/bin/env python3
"""Search arXiv through its public API and print one line per paper.

Examples
  python arxiv_search.py 'abs:conjecture AND abs:"verified up to" AND cat:math.NT' --from 2019 --to 2024
  python arxiv_search.py 'ti:counterexample AND ti:conjecture AND cat:math.CO' --max 200 --titles
  python arxiv_search.py 'abs:"Sun" AND abs:"Omega(n)"' --context conjectur

Query syntax is arXiv's: field prefixes ti: abs: au: cat: all:, with AND / OR / ANDNOT,
and "double quotes" for phrases. --from/--to take YYYY, YYYYMM or YYYYMMDD and filter on
submission date. Output: id | date | categories | title [ || snippet around --context ].
"""
import argparse, re, sys, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

NS = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}

def pad(d, end):
    d = d.strip()
    d = d + ("1231" if end else "0101") if len(d) == 4 else d
    d = d + ("31" if end else "01") if len(d) == 6 else d
    return d + ("2359" if end else "0000")

def fetch(query, start, size, sort):
    url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": query, "start": start, "max_results": size,
         "sortBy": sort, "sortOrder": "descending"})
    req = urllib.request.Request(url, headers={"User-Agent": "arxiv-search-script/1.0"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:  # network hiccup or rate limit: back off and retry
            if attempt == 3:
                raise
            time.sleep(3 * (attempt + 1))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query")
    ap.add_argument("--from", dest="dfrom")
    ap.add_argument("--to", dest="dto")
    ap.add_argument("--max", type=int, default=100)
    ap.add_argument("--sort", default="submittedDate", choices=["submittedDate", "relevance", "lastUpdatedDate"])
    ap.add_argument("--context", default=None, help="word to show a snippet around, e.g. conjectur")
    ap.add_argument("--titles", action="store_true", help="titles only, no snippet")
    a = ap.parse_args()
    q = a.query
    if a.dfrom or a.dto:
        q = f"({q}) AND submittedDate:[{pad(a.dfrom or '1991', False)} TO {pad(a.dto or '2099', True)}]"
    seen, start = 0, 0
    while seen < a.max:
        size = min(100, a.max - seen)
        root = ET.fromstring(fetch(q, start, size, a.sort))
        entries = root.findall("a:entry", NS)
        if not entries:
            break
        for e in entries:
            aid = e.find("a:id", NS).text.rsplit("/abs/", 1)[-1]
            title = " ".join(e.find("a:title", NS).text.split())
            date = e.find("a:published", NS).text[:10]
            cats = ",".join(c.get("term") for c in e.findall("a:category", NS))
            line = f"{aid} | {date} | {cats} | {title}"
            if not a.titles:
                abs_ = " ".join(e.find("a:summary", NS).text.split())
                key = (a.context or "conjectur").lower()
                i = abs_.lower().find(key)
                snip = abs_[max(0, i - 180): i + 220] if i >= 0 else abs_[:300]
                line += " || " + snip
            print(line)
            seen += 1
        start += len(entries)
        if len(entries) < size:
            break
        time.sleep(3)  # arXiv asks API clients to wait about 3 s between calls
    print(f"# {seen} results", file=sys.stderr)

if __name__ == "__main__":
    main()
