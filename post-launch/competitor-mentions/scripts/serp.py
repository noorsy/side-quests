#!/usr/bin/env python3
"""Run Google searches through Serper and save every result.

Usage: serp.py BRIEF.json OUT_DIR
Reads brief["searches"]: a list of {"q": "...", "tab": "..."}; brief["pages"] (default 5).
Writes OUT_DIR/serp.json: one record per result (q, tab, page, rank, url, title, snippet).
Each page of 10 results costs 1 Serper credit.

Key: your own Serper key (https://serper.dev), read from SERPER_API_KEY in the environment,
or from ~/.config/side-quests/serper.env (a line SERPER_API_KEY=...). It is never printed.
"""
import json, os, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

KEY_FILE = os.path.expanduser("~/.config/side-quests/serper.env")


def load_key():
    key = os.environ.get("SERPER_API_KEY", "").strip()
    if not key and os.path.exists(KEY_FILE):
        for line in open(KEY_FILE):
            k, _, v = line.strip().partition("=")
            if k.strip().removeprefix("export ").strip() == "SERPER_API_KEY":
                key = v.strip().strip('"').strip("'")
    if not key:
        sys.exit("NO_SERPER_KEY: no Serper API key found. Get one at https://serper.dev, then put the line\n"
                 f"  SERPER_API_KEY=your-key\nin {KEY_FILE} (or set SERPER_API_KEY in your environment).")
    return key


brief = json.load(open(sys.argv[1]))
out = sys.argv[2]
os.makedirs(out, exist_ok=True)
key = load_key()
pages = int(brief.get("pages", 5))
gl = brief.get("country", "us")


def get(job):
    s, p = job
    body = {"q": s["q"], "num": 10, "page": p, "gl": gl}
    req = urllib.request.Request(
        "https://google.serper.dev/search", data=json.dumps(body).encode(),
        headers={"X-API-KEY": key, "Content-Type": "application/json"})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=40))
    except Exception as e:  # keep going; report at the end
        return [{"q": s["q"], "tab": s["tab"], "page": p, "error": str(e)[:120]}]
    return [{"q": s["q"], "tab": s["tab"], "page": p, "rank": (p - 1) * 10 + i + 1,
             "url": o["link"].split("#")[0], "title": o.get("title", ""),
             "snippet": o.get("snippet", ""), "date": o.get("date", "")}
            for i, o in enumerate(d.get("organic", []))]


jobs = [(s, p) for s in brief["searches"] for p in range(1, pages + 1)]
with ThreadPoolExecutor(6) as ex:
    res = sum(ex.map(get, jobs), [])
errs = [r for r in res if "error" in r]
res = [r for r in res if "error" not in r]
json.dump(res, open(os.path.join(out, "serp.json"), "w"), indent=1)
print(f"{len(jobs)} result pages requested (~{len(jobs)} credits), {len(res)} results, "
      f"{len({r['url'] for r in res})} unique URLs, {len(errs)} failed pages")
for e in errs[:5]:
    print("  failed:", e["q"], "page", e["page"], e["error"])
