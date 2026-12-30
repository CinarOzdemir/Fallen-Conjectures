#!/usr/bin/env python3
"""Download an arXiv paper's PDF, convert it to text, and list where its conjectures are stated.

Example
  python paper_text.py 1204.6689 --out <scratchpad>/papers
  -> <out>/1204.6689/paper.pdf, paper.txt, plus a printed list of lines mentioning
     Conjecture / Question / Problem / Hypothesis with their line numbers.

Each paper goes in its own folder (downloads are untrusted data). Text extraction uses
pdftotext when it is installed, otherwise pypdf. Read the printed line numbers with
`sed -n START,ENDp paper.txt` to get the exact statement and its surrounding remarks.
"""
import argparse, os, re, shutil, subprocess, sys, urllib.request

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("arxiv_id", help="e.g. 1204.6689 or 2408.04143v3")
    ap.add_argument("--out", required=True)
    ap.add_argument("--pattern", default=r"\b(Conjecture|Question|Problem|Hypothesis|Open)\b")
    a = ap.parse_args()
    d = os.path.join(a.out, a.arxiv_id.replace("/", "_"))
    os.makedirs(d, exist_ok=True)
    pdf, txt = os.path.join(d, "paper.pdf"), os.path.join(d, "paper.txt")
    if not os.path.exists(pdf):
        req = urllib.request.Request(f"https://arxiv.org/pdf/{a.arxiv_id}",
                                     headers={"User-Agent": "paper-text-script/1.0"})
        with urllib.request.urlopen(req, timeout=120) as r, open(pdf, "wb") as f:
            f.write(r.read())
    if shutil.which("pdftotext"):
        subprocess.run(["pdftotext", "-layout", pdf, txt], check=True)
    else:
        from pypdf import PdfReader
        with open(txt, "w", encoding="utf-8") as f:
            for page in PdfReader(pdf).pages:
                f.write((page.extract_text() or "") + "\n")
    lines = open(txt, encoding="utf-8", errors="replace").read().splitlines()
    print(f"# {txt}: {len(lines)} lines")
    rx = re.compile(a.pattern)
    for i, line in enumerate(lines, 1):
        if rx.search(line):
            print(f"{i}: {line.strip()[:160]}")

if __name__ == "__main__":
    main()
