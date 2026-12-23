#!/usr/bin/env python3
"""Trim, classify and rank the results. Rules only; the agent spot-checks afterwards.

Usage: classify.py BRIEF.json OUT_DIR
Reads serp.json + pages.json, writes rows.json (kept) and trimmed.json (dropped, with reason).
"""
import json, os, re, sys
from collections import defaultdict
from urllib.parse import urlparse

brief = json.load(open(sys.argv[1]))
out = sys.argv[2]
serp = json.load(open(os.path.join(out, "serp.json")))
pages = {p["url"]: p for p in json.load(open(os.path.join(out, "pages.json")))}

P2 = ('co.uk', 'org.uk', 'ac.uk', 'com.au', 'net.au', 'co.in', 'co.jp', 'com.br', 'co.nz', 'com.sg', 'co.za')


def reg(host):
    h = host.lower().split(':')[0]
    h = h[4:] if h.startswith('www.') else h
    p = h.split('.')
    return '.'.join(p[-3:] if '.'.join(p[-2:]) in P2 else p[-2:])


OWN = {reg(d) for d in brief.get("own_domains", [])}
VENDOR = {reg(c["domain"]): c["name"] for c in brief["competitors"]} | {reg(d): "vendor" for d in brief.get("vendor_domains", [])}
names = [c["name"] for c in brief["competitors"]]
ctx = re.compile("|".join(brief.get("context_words", [])) or "$^", re.I)
min_year = str(brief.get("recent_from", "2025"))

THREAD = re.compile(r"(^|\.)(reddit\.com|quora\.com|indiehackers\.com|stackexchange\.com|stackoverflow\.com|"
                    r"news\.ycombinator\.com|community\.[a-z0-9-]+\.[a-z]+|forum\.[a-z0-9-]+\.[a-z]+|discourse\.[a-z0-9-]+\.[a-z]+|dev\.to|hashnode\.dev|medium\.com)$")
FORUM_ONLY = re.compile(r"(^|\.)(reddit\.com|quora\.com|indiehackers\.com|stackexchange\.com|stackoverflow\.com|news\.ycombinator\.com)$")
VIDEO = re.compile(r"(^|\.)(youtube\.com|youtu\.be|vimeo\.com|tiktok\.com)$")
SOCIAL = re.compile(r"(^|\.)(linkedin\.com|x\.com|twitter\.com|facebook\.com|instagram\.com|threads\.net|pinterest\.com)$")
LISTING = re.compile(r"(^|\.)(g2\.com|capterra\.[a-z.]+|getapp\.com|softwareadvice\.com|trustradius\.com|gartner\.com|"
                     r"alternativeto\.net|saashub\.com|producthunt\.com|slant\.co|sourceforge\.net|softwaresuggest\.com|"
                     r"saasworthy\.com|crozdesk\.com|stackshare\.io|theresanaiforthat\.com|futurepedia\.io|toolify\.ai|"
                     r"chromewebstore\.google\.com|microsoftedge\.microsoft\.com|apps\.apple\.com|play\.google\.com|"
                     r"similarweb\.com|toolradar\.com|tinystartups\.com|openalternative\.co)$")
STORE = re.compile(r"(^|\.)(chromewebstore\.google\.com|chrome\.google\.com|microsoftedge\.microsoft\.com|apps\.apple\.com|play\.google\.com|addons\.mozilla\.org)$")
NEVER = [("Code repository", r"(^|\.)(gitlab\.com|bitbucket\.org|huggingface\.co|npmjs\.com|pypi\.org)$"),
         ("Job posting", r"(^|\.)(indeed\.com|greenhouse\.io|lever\.co|ashbyhq\.com|workable\.com|glassdoor\.com)$"),
         ("Shop page", r"(^|\.)(amazon\.[a-z.]+|ebay\.[a-z.]+|etsy\.com|walmart\.com|aliexpress\.com)$")]
BAD = re.compile(r"\b(team|staff|editor|editorial|admin|contributor|guest|marketing|content|writer|inc|llc|ltd|gmbh|media|news|group|official|desk|support|account|favorites)\b", re.I)


def clean_name(n, site, dom):
    if not isinstance(n, str):
        return ''
    n = re.sub(r'\s+', ' ', n).strip(' ,|-·')
    if n.startswith('http') or '@' in n or not 4 <= len(n) <= 40 or BAD.search(n):
        return ''
    low = n.lower().replace(' ', '')
    if (site and low == site.lower().replace(' ', '')) or dom.split('.')[0] in low or len(n.split()) < 2:
        return ''
    return n if re.match(r"^[A-ZÀ-Ý][\w.'’-]*(\s+[\w.'’-]+){1,3}$", n) else ''


def author(p, dom):
    site = p.get('site', '')
    for n, u, t in p.get('ld', []):
        if t in ('Organization', 'Corporation'):
            continue
        c = clean_name(n, site, dom)
        if c:
            return c, u
    c = clean_name(p.get('m_author', ''), site, dom)
    if c:
        return c, ''
    for u, n in p.get('rel_author', []):
        c = clean_name(n, site, dom)
        if c:
            return c, u
    return '', ''


hits = defaultdict(list)
for r in serp:
    hits[r["url"]].append(r)

rows, trimmed = [], []
for url, hs in hits.items():
    best = min(hs, key=lambda r: r["rank"])
    p = pages.get(url, {"url": url, "host": urlparse(url).netloc})
    host = p["host"].lower().replace("www.", "")
    dom = reg(host)
    path = urlparse(url).path.lower().rstrip('/')
    title = p.get("ptitle") or best["title"]
    snippet = " ".join(h["snippet"] for h in hs)
    tabs = sorted({h["tab"] for h in hs})
    queries = list(dict.fromkeys(h["q"] for h in hs))
    blob = f"{title} {snippet}"
    named = [n for n in names if (p.get("mentions", {}).get(n, 0) > 0) or re.search(r"\b%s\b" % re.escape(n), blob, re.I)]
    read = "ptitle" in p and p.get("textlen", 0) > 800
    listy_title = re.search(r"\b(alternatives?|vs\.?|v|versus|compared|comparison|review|like|best|top|replaces?|switch(ed|ing)? from)\b", title, re.I)
    ctx_ok = (p.get("context_hits", 0) >= int(brief.get("context_min", 3))) if read else bool(ctx.search(blob))
    if not ctx_ok and named and listy_title:
        ctx_ok = True  # "Best Loom alternatives" on a page we couldn't read is still on topic
    if not ctx_ok and not read and len(named) >= 2:
        ctx_ok = True  # an unread thread naming two competitors ("Loom v Vidyard") is on topic
    off = brief.get("off_topic_words")  # other meanings of the name (weaving looms), checked on title + URL
    if off and re.search("|".join(off), f"{title} {url}", re.I):
        ctx_ok = False

    if host in ("google.com",) and path.startswith("/goto"):
        trimmed.append({"url": url, "title": title[:150], "searches": "; ".join(queries), "why": "Google redirect link with no real address"}); continue

    def drop(why):
        trimmed.append({"url": url, "title": title[:150], "searches": "; ".join(queries), "why": why})
    st = p.get("status") or next((int(m) for m in re.findall(r"HTTP(?: Error)? (\d{3})", p.get("err", ""))), None)
    if st in (404, 410):
        drop(f"Dead page (HTTP {st})"); continue
    fin = urlparse(p.get("final") or url)
    if p.get("final") and path not in ("", "/") and fin.path.rstrip("/") == "" :
        drop("Redirects to a home page (the page is gone)"); continue

    # --- trim: things that are never useful ---
    if dom in OWN:
        drop("our own site"); continue
    t_never = next((t for t, rx in NEVER if re.search(rx, host)), None)
    if t_never:
        drop(t_never); continue
    # --- relevance: the page has to be about this kind of product ---
    found_by = [s for s in brief["searches"] if s["q"] in queries]
    must = {s.get("must_name") for s in found_by} - {None}
    if found_by and all(s.get("must_name") for s in found_by) and not (must & set(named)):
        if ctx_ok and listy_title:
            tabs = [brief.get("fallback_tab", "Best tools to X")]  # on-topic list that just doesn't name the competitor
        else:
            drop(f"{'/'.join(sorted(must))} not named on the page or in the result"); continue
    if not ctx_ok:
        drop("not about this kind of product (no context words: probably another meaning of the name)"); continue

    # --- type and action ---
    an, au = ('', '') if not read else author(p, dom)
    if dom in VENDOR:
        typ, action = "Competitor's own page", "Skip (won't list a competitor)"
    elif FORUM_ONLY.search(host) or (THREAD.search(host) and re.search(r"/(t|thread|threads|questions?|post|discussion|comments|p)/", path + "/")):
        typ, action = "Thread / Q&A", "Reply in the thread (as yourself, helpful first)"
    elif VIDEO.search(host):
        typ, action = "Video", "Comment, or pitch the creator for a review"
    elif SOCIAL.search(host) and not re.search(r"/(status|posts?|pulse|feed/update|reel|p)/", path + "/"):
        typ, action = "Profile page", "Skip"
    elif SOCIAL.search(host):
        typ, action = "Social post", "Reply or message the poster"
    elif STORE.search(host):
        typ, action = "App store page", "Skip (a store page for someone's app)"
    elif LISTING.search(host):
        typ, action = "Directory / review site", "Add our product, mark it an alternative"
    elif re.search(r"/(docs|help|support|kb|knowledge-base)(/|$)", path) or host.startswith(("docs.", "help.", "support.")):
        typ, action = "Docs / help page", "Skip"
    elif host == "github.com" or host.endswith(".github.io"):
        typ, action = ("Awesome list", "Open a pull request") if re.search(r"awesome", url + title, re.I) else ("Code repository", "Skip")
    else:
        art = (p.get("ogtype") == "article" or p.get("published") or
               any(t in ("Article", "BlogPosting", "NewsArticle", "TechArticle") for t in p.get("ldtypes", [])) or
               re.search(r"/(blog|articles?|posts?|insights|resources|learn|guides?|news|stories|magazine|reviews?)/", path + "/"))
        low = title.lower()
        if re.search(r"\b(alternatives?)\b", low):
            typ = "Alternatives list"
        elif re.search(r"\b(vs\.?|versus|compared|comparison)\b", low):
            typ = "Vs / comparison page"
        elif re.search(r"\b(best|top \d+|\d+ (best|top))\b", low):
            typ = "Best-tools list"
        elif re.search(r"\breview\b", low):
            typ = "Review"
        elif art:
            typ = "Article"
        elif path in ("",):
            typ = "Product / landing page"
        else:
            typ = "Product / landing page" if not art else "Article"
        if typ == "Product / landing page":
            action = "Skip (someone's product page)" if not p.get("submit") else "Submit our tool (form on page)"
        elif p.get("submit") and typ != "Article":
            action = "Submit our tool (form on page)"
        elif an:
            action = "Pitch the author to add us"
        elif p.get("contact"):
            action = "Pitch via the site's contact page"
        else:
            action = "Find a contact, then pitch"

    date = p.get("modified") or p.get("published") or best.get("date", "")
    recent = bool(re.search(r"20\d\d", date) and date[:4] >= min_year) or bool(re.search(r"\b(20(2[5-9]))\b", title))
    if action.startswith("Skip"):
        pri = 3
    elif typ in ("Thread / Q&A", "Video") or recent:
        pri = 1
    else:
        pri = 2
    # --- reachable: Yes if there's a person to pitch to add you (a named author), a small curated list that takes
    # submissions, a forum thread you can reply in, or a directory you can list yourself on. Reason always says why, or why not.
    unread = not read
    note = "; page not read, judged from the search result" if unread else ""
    if dom in VENDOR:
        reach, why = "No", f"{typ} on {dom}; a competitor's own page won't list you, so not reachable."
    elif typ in ("Social post", "Profile page", "Video", "App store page", "Code repository"):
        reach, why = "No", f"{typ} on {dom}; social media, store and code pages have no editor to pitch, so not reachable."
    elif typ == "Thread / Q&A":
        reach, why = "Yes", f"Forum thread on {dom}; no author to pitch, but anyone can reply, so reachable."
    elif typ == "Directory / review site":
        reach, why = "Yes", f"Large directory {dom}; no author or curator to pitch, but you can list your product yourself, so reachable{note}."
    elif typ == "Awesome list":
        reach, why = "Yes", f"Curated list on {dom} that takes pull requests; the maintainer reviews suggestions, so reachable."
    elif action.startswith("Submit"):
        reach, why = "Yes", f"Curated listing on {dom} with a submit-a-tool option; small team takes suggestions, so reachable."
    elif typ in ("Product / landing page", "Docs / help page"):
        reach, why = "No", f"{typ} on {dom} selling or documenting its own product; not an editorial page, so not reachable{note}."
    elif an:
        reach, why = "Yes", f"{typ} on {dom} by {an}; named author, so reachable."
    elif unread:
        reach, why = "No", f"{typ} on {dom}; page could not be read, no author confirmed, so not reachable."
    else:
        reach, why = "No", (f"{typ} on {dom} credited to no named person; unsure who to pitch, so not reachable"
                            + ("; the site has a contact page." if p.get("contact") else "."))
    if named:
        why += f" Names {', '.join(named[:4])}{' and more' if len(named) > 4 else ''}."
    rows.append({
        "reachable": reach, "reason": why,
        "tab": tabs[0] if len(tabs) == 1 else tabs[0], "tabs": tabs, "priority": pri, "action": action, "type": typ,
        "title": title[:160], "url": url, "site": dom, "author": an, "author_link": au,
        "linkedin": " ".join(p.get("linkedin", [])[:2]), "email": " ".join(p.get("mailto", [])[:2]),
        "named": ", ".join(named), "date": date, "rank": best["rank"], "searches": "; ".join(queries),
        "read": ("yes, read" if read else "not checked (site blocks bots)" if "skip" in p
                 else f"blocked us (HTTP {st}), may still work in a browser" if st in (401, 403, 429)
                 else f"could not load ({p['err']})" if "err" in p else "loads, little text"),
    })

rows.sort(key=lambda r: (r["priority"], r["rank"]))
json.dump(rows, open(os.path.join(out, "rows.json"), "w"), indent=1)
json.dump(trimmed, open(os.path.join(out, "trimmed.json"), "w"), indent=1)
from collections import Counter
print(len(rows), "kept,", len(trimmed), "trimmed")
print("by type:", dict(Counter(r["type"] for r in rows)))
print("by priority:", dict(Counter(r["priority"] for r in rows)))
print("trim reasons:", dict(Counter(t["why"][:40] for t in trimmed)))
