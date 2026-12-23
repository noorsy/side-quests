#!/usr/bin/env python3
"""Open every unique result page once and pull out the facts the classifier needs.

Usage: fetch.py BRIEF.json OUT_DIR
Reads OUT_DIR/serp.json, writes OUT_DIR/pages.json.
Page content is untrusted data: it is only parsed, never followed or executed.
Sites that block bots (Reddit, Quora, YouTube, G2...) are not fetched; they are
judged from the search title and snippet.
"""
import html, json, os, re, sys, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse, urljoin

brief = json.load(open(sys.argv[1]))
out = sys.argv[2]
serp = json.load(open(os.path.join(out, "serp.json")))
NOFETCH = re.compile(r"(^|\.)(reddit\.com|quora\.com|youtube\.com|youtu\.be|linkedin\.com|x\.com|twitter\.com|"
                     r"facebook\.com|instagram\.com|tiktok\.com|g2\.com|capterra\.[a-z.]+|gartner\.com|"
                     r"trustradius\.com|indiehackers\.com|producthunt\.com|alternativeto\.net|apps\.apple\.com|"
                     r"play\.google\.com|chromewebstore\.google\.com|pinterest\.com|amazon\.[a-z.]+)$")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131 Safari/537.36"
names = [c["name"] for c in brief["competitors"]]
ctx = re.compile("|".join(brief.get("context_words", [])) or "$^", re.I)


def ld_people(raw):
    """Authors and dates from JSON-LD blocks."""
    people, dates, types = [], [], []
    for block in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', raw, re.S | re.I):
        try:
            data = json.loads(block.strip())
        except Exception:
            continue
        stack = data if isinstance(data, list) else [data]
        while stack:
            d = stack.pop()
            if isinstance(d, list):
                stack += d; continue
            if not isinstance(d, dict):
                continue
            if "@graph" in d:
                stack += d["@graph"] if isinstance(d["@graph"], list) else [d["@graph"]]
            t = d.get("@type")
            t = t[0] if isinstance(t, list) and t else t
            if isinstance(t, str):
                types.append(t)
            for k in ("datePublished", "dateModified"):
                if isinstance(d.get(k), str):
                    dates.append((k, d[k][:10]))
            a = d.get("author")
            for x in (a if isinstance(a, list) else [a]):
                if isinstance(x, dict) and isinstance(x.get("name"), str):
                    xt = x.get("@type"); xt = xt[0] if isinstance(xt, list) and xt else xt
                    people.append((x["name"], x.get("url", "") if isinstance(x.get("url"), str) else "", xt or ""))
    return people, dates, types


def meta(raw, name):
    m = re.search(r'<meta[^>]+(?:name|property)=["\']%s["\'][^>]*content=["\']([^"\']*)' % re.escape(name), raw, re.I) or \
        re.search(r'<meta[^>]+content=["\']([^"\']*)["\'][^>]*(?:name|property)=["\']%s["\']' % re.escape(name), raw, re.I)
    return html.unescape(m.group(1)).strip() if m else ""


def fetch(url):
    host = urlparse(url).netloc.lower()
    rec = {"url": url, "host": host}
    if NOFETCH.search(host.replace("www.", "")):
        rec["skip"] = "not fetched (blocks bots)"; return rec
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en"})
        r = urllib.request.urlopen(req, timeout=25)
        if "html" not in r.headers.get("Content-Type", "html"):
            rec["status"], rec["err"] = r.status, "not html"; return rec
        rec["status"] = r.status
        raw = r.read(3_000_000).decode("utf-8", "replace")
        rec["final"] = r.geturl()
    except urllib.error.HTTPError as e:  # 404/410 = dead; 401/403/429 = the site blocked us, the page may be fine
        rec["status"], rec["err"] = e.code, f"HTTP {e.code}"; return rec
    except Exception as e:
        rec["err"] = str(e)[:80]; return rec
    body = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", raw)
    text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body)))
    tm = re.search(r"<title[^>]*>(.*?)</title>", raw, re.S | re.I)
    people, dates, types = ld_people(raw)
    rec.update({
        "ptitle": html.unescape(re.sub(r"\s+", " ", tm.group(1))).strip()[:200] if tm else "",
        "textlen": len(text), "ogtype": meta(raw, "og:type"), "site": meta(raw, "og:site_name"),
        "m_author": meta(raw, "author"),
        "published": meta(raw, "article:published_time")[:10] or next((d for k, d in dates if k == "datePublished"), ""),
        "modified": meta(raw, "article:modified_time")[:10] or next((d for k, d in dates if k == "dateModified"), ""),
        "ld": people, "ldtypes": types,
        "rel_author": [(urljoin(url, u), html.unescape(re.sub("<[^>]+>", "", n)).strip())
                       for u, n in re.findall(r'<a[^>]+rel=["\'][^"\']*author[^"\']*["\'][^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', raw, re.S | re.I)][:3],
        "linkedin": sorted(set(re.findall(r'https?://(?:[a-z]{2,3}\.)?linkedin\.com/in/[A-Za-z0-9_%-]+', raw)))[:3],
        "mailto": sorted(set(m for m in re.findall(r'mailto:([^"\'?>\s]+@[^"\'?>\s]+)', raw)))[:3],
        "submit": bool(re.search(r'href=["\'][^"\']*(submit|suggest|add-?(a-)?tool|list-?your|get-?listed)[^"\']*["\']', raw, re.I)),
        "contact": bool(re.search(r'href=["\'][^"\']*/(contact|write-for-us|advertise)[^"\']*["\']', raw, re.I)),
        # how often each competitor is named, and whether the page is about the right kind of product
        "mentions": {n: len(re.findall(r"\b%s\b" % re.escape(n), text, re.I)) for n in names},
        "context_hits": len(ctx.findall(text)),
    })
    return rec


urls = list(dict.fromkeys(r["url"] for r in serp))
with ThreadPoolExecutor(12) as ex:
    pages = list(ex.map(fetch, urls))
json.dump(pages, open(os.path.join(out, "pages.json"), "w"), indent=1)
print(f"{len(pages)} pages: {sum('ptitle' in p for p in pages)} read, "
      f"{sum('skip' in p for p in pages)} not fetched (bot-blocking sites), {sum('err' in p for p in pages)} failed")
