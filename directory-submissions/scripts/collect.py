#!/usr/bin/env python3
"""Step 2: put every place to submit into one tracker, one row per site.

Usage: collect.py WORK_DIR SOURCE [SOURCE ...]
SOURCE: a .csv/.tsv file with a URL column (a header containing "url", "link", "submit" or "website";
optional name, type and authority/DR columns), or a .txt file with one URL per line.
Writes WORK_DIR/tracker.csv. Rows already in the tracker are kept as they are (status, notes); a site is
matched by its domain, so the same directory never appears twice.
"""
import csv, os, re, sys
from urllib.parse import urlparse

COLS = ["Name", "Submit URL", "Type", "Fit", "Authority", "Page", "Cost", "Account", "Bot check", "Badge",
        "Verdict", "Status", "Date", "Listing URL", "What you need to do", "Notes", "Source"]
P2 = ('co.uk', 'org.uk', 'com.au', 'co.in', 'co.jp', 'com.br', 'co.nz', 'com.sg', 'co.za')
START = ("=", "+", "-", "@", "\t", "\r", "\n")


def dom(url):
    h = urlparse(url if "//" in url else "https://" + url).netloc.lower().split(":")[0]
    h = h[4:] if h.startswith("www.") else h
    p = h.split(".")
    return ".".join(p[-3:] if ".".join(p[-2:]) in P2 else p[-2:])


def safe(v):  # text from other websites must never run as a spreadsheet formula
    v = "" if v is None else str(v)
    return "'" + v if v[:1] in START or v.lstrip()[:1] in START[:4] else v


def read_tracker(path):
    if not os.path.exists(path):
        return []
    rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
    for r in rows:
        for k, v in r.items():
            if isinstance(v, str) and v.startswith("'") and v[1:2] in START:
                r[k] = v[1:]
    return rows


def write_tracker(path, rows):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(COLS)
        for r in rows:
            w.writerow([safe(r.get(c, "")) for c in COLS])


def pick(header, *words):
    for i, h in enumerate(header):
        if any(w in h.lower() for w in words):
            return i
    return None


def read_source(path):
    if path.endswith(".txt"):
        return [{"Submit URL": l.strip(), "Source": os.path.basename(path)} for l in open(path) if l.strip().startswith(("http", "www."))]
    rows = list(csv.reader(open(path, encoding="utf-8-sig"), delimiter="\t" if path.endswith(".tsv") else ","))
    if not rows:
        return []
    h = rows[0]
    iu = pick(h, "submit", "url", "link", "website")
    if iu is None:
        sys.exit(f"{path}: no URL column found in header {h}")
    iname, itype, iauth = pick(h, "name", "directory", "site"), pick(h, "type", "category"), pick(h, "authority", "dr", "da")
    if iname == iu:
        iname = None
    out = []
    for r in rows[1:]:
        g = lambda i: r[i].strip() if i is not None and i < len(r) else ""
        if g(iu):
            out.append({"Name": g(iname), "Submit URL": g(iu), "Type": g(itype), "Authority": g(iauth),
                        "Source": os.path.basename(path)})
    return out


work = sys.argv[1]
os.makedirs(work, exist_ok=True)
tpath = os.path.join(work, "tracker.csv")
rows = read_tracker(tpath)
seen = {dom(r["Submit URL"]) for r in rows if r.get("Submit URL")}
added = 0
for src in sys.argv[2:]:
    for r in read_source(src):
        d = dom(r["Submit URL"])
        if not d or d in seen:
            continue
        seen.add(d)
        r["Name"] = r.get("Name") or d
        r["Status"] = "Not started"
        rows.append(r)
        added += 1
write_tracker(tpath, rows)
print(f"{tpath}: {len(rows)} sites ({added} new)")
