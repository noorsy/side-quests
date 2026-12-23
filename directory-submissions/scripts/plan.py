#!/usr/bin/env python3
"""Start from the built-in directory list and say up front what each site will need.

Usage:
  plan.py WORK_DIR [--kinds "AI tools,SaaS & startups"]   add the known directories of those kinds to
                                                           the tracker and print what's ahead, by group
  plan.py WORK_DIR --skip GROUP[,GROUP...]                 the person said no to these groups: mark their
                                                           rows "Skipped by you (...)" (not started rows only)
  plan.py WORK_DIR --kinds list                            show the kinds and how many sites each has

Groups: ready, after (ready, a step for you after submitting), botcheck, password, yourstep, badge, paid,
launchday, rules. What we know about each site comes from references/directories.csv (Cost, Account, Bot
check, Badge, Needs from you, What we know); the browser step checks it is still true.
"""
import csv, os, sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
KNOWN = os.path.join(HERE, "..", "references", "directories.csv")
COLS = ["Name", "Submit URL", "Type", "Fit", "Authority", "Page", "Cost", "Account", "Bot check", "Badge",
        "Verdict", "Status", "Date", "Listing URL", "What you need to do", "Notes", "Source"]
START = ("=", "+", "-", "@", "\t", "\r", "\n")
AFTER = {"Verify email", "Claim listing", "Emailed code"}   # done after submitting, so the site is still ready
GROUPS = [  # key, verdict, what the person is told
    ("ready", "Ready", "Ready: free, nothing needed from you"),
    ("after", "Ready", "Ready, with one step for you afterwards (verify an email, claim the listing)"),
    ("botcheck", "Person to submit (bot check)", "Bot check: I fill the form, you solve the CAPTCHA and press Submit"),
    ("password", "Person to submit (password sign-up)", "Password sign-up: I fill what I can, you make the account"),
    ("yourstep", "Person to submit (a step only you can do)", "A step only you can do (phone, Stripe key, pull request, upvotes, your own words)"),
    ("badge", "Person to decide (badge on your site)", "Free only if you put their badge or link on your site"),
    ("paid", "Person to decide (paid only)", "Paid only: I never pay; you'd pay yourself"),
    ("launchday", "Person to decide (launch day)", "Launch-day sites (Product Hunt, Hacker News): need you there on the day"),
    ("rules", "Person to decide (eligibility)", "Eligibility rules (region, open source, makers only)"),
]
VERDICT = {k: v for k, v, _ in GROUPS}
LABEL = {k: l for k, _, l in GROUPS}
SHORT = {"ready": "ready", "after": "step afterwards", "botcheck": "bot check", "password": "password sign-up",
         "yourstep": "a step only you can do", "badge": "badge required", "paid": "paid only",
         "launchday": "launch day", "rules": "eligibility"}


def safe(v):
    v = "" if v is None else str(v)
    return "'" + v if v[:1] in START or v.lstrip()[:1] in START[:4] else v


def unsafe(v):
    return v[1:] if isinstance(v, str) and v.startswith("'") and v[1:2] in START else v


def group(k):
    need = k["Needs from you"]
    if k["Cost"] == "Paid only":
        return "paid"
    if need == "Launch day":
        return "launchday"
    if k["Badge"] == "Required for free":
        return "badge"
    if need in ("Rules", "Makers only"):
        return "rules"
    if need and need not in AFTER and need != "Password sign-up":
        return "yourstep"
    if need == "Password sign-up" or k["Account"] == "email + password":
        return "password"
    if k["Bot check"]:
        return "botcheck"
    return "after" if need in AFTER else "ready"


def dom(u):
    from urllib.parse import urlparse
    u = (u or "").strip()
    h = (urlparse(u if "//" in u else "https://" + u).hostname or "").lower().rstrip(".")
    return h[4:] if h.startswith("www.") else h


def never_list(work):
    import re
    k = os.path.join(work, "listing-kit.md")
    if not os.path.exists(k):
        return []
    m = re.search(r"^\s*-\s*Sites never to submit to[^:\n]*:\s*(.*)$", open(k).read(), re.I | re.M)
    return [dom(w) for w in re.split(r"[,;\s]+", m.group(1) if m else "") if "." in w]


args = sys.argv[1:]
if not args:
    sys.exit(__doc__)
work = args[0]
opt = dict(zip(args[1::2], args[2::2]))
known = list(csv.DictReader(open(KNOWN, encoding="utf-8")))
if opt.get("--kinds") == "list":
    for k, n in Counter(r["Kind"] for r in known).most_common():
        print(f"{n:4}  {k}")
    sys.exit()

os.makedirs(work, exist_ok=True)
tpath = os.path.join(work, "tracker.csv")
rows = [{k: unsafe(v) for k, v in r.items()} for r in csv.DictReader(open(tpath, encoding="utf-8-sig"))] if os.path.exists(tpath) else []
gof = {r["Name"]: group(r) for r in known}

if "--skip" in opt:
    keys = [g.strip() for g in opt["--skip"].split(",") if g.strip()]
    bad = [g for g in keys if g not in VERDICT]
    if bad:
        sys.exit(f"unknown group {bad}; groups: {', '.join(VERDICT)}")
    n = 0
    for r in rows:
        g = gof.get(r["Name"]) or next((k for k, v in VERDICT.items() if v == r.get("Verdict") and k != "after"), None)
        if g in keys and r.get("Status", "Not started") in ("", "Not started"):
            r["Status"] = f"Skipped by you ({SHORT[g]})"
            n += 1
    print(f"{n} sites marked 'Skipped by you'")
else:
    kinds = [k.strip() for k in opt.get("--kinds", "").split(",") if k.strip()]
    have = {dom(r["Submit URL"]) for r in rows if r.get("Submit URL")}
    added = 0
    for k in known:
        if kinds and k["Kind"] not in kinds or dom(k["Submit URL"]) in have:
            continue
        g = group(k)
        need = k["Needs from you"]
        rows.append({"Name": k["Name"], "Submit URL": k["Submit URL"], "Type": k["Kind"], "Cost": k["Cost"],
                     "Account": k["Account"], "Bot check": k["Bot check"] or "none known",
                     "Badge": k["Badge"] or "none known", "Verdict": VERDICT[g], "Status": "Not started",
                     "What you need to do": need if g != "ready" else "", "Notes": k["What we know"],
                     "Source": f"built-in list (checked {k['Last checked']})"})
        have.add(dom(k["Submit URL"]))
        added += 1
    print(f"added {added} known directories" + (f" ({', '.join(kinds)})" if kinds else ""))

never = never_list(work)
for r in rows:
    h = dom(r.get("Submit URL"))
    if never and h and any(h == n or h.endswith("." + n) for n in never) and r.get("Status", "Not started") in ("", "Not started"):
        r["Status"] = "Skip (on your never list)"
order = {v: i for i, (_, v, _) in enumerate(GROUPS)}
rows.sort(key=lambda r: (r.get("Status", "Not started") not in ("", "Not started"), order.get(r.get("Verdict"), 99)))
with open(tpath, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(COLS)
    for r in rows:
        w.writerow([safe(r.get(c, "")) for c in COLS])

todo = defaultdict(list)
for r in rows:
    if r.get("Status", "Not started") in ("", "Not started"):
        todo[gof.get(r["Name"]) or next((k for k, v in VERDICT.items() if v == r.get("Verdict")), "unchecked")].append(r["Name"])
print(f"\n{tpath}: {len(rows)} sites. What's ahead:")
for k, _, label in GROUPS:
    if todo.get(k):
        names = todo[k]
        print(f"  [{k}] {len(names):3}  {label}\n         {', '.join(names[:8])}{' ...' if len(names) > 8 else ''}")
if todo.get("unchecked"):
    print(f"  [unchecked] {len(todo['unchecked']):3}  From your own list: run precheck.py on them")
skipped = sum(1 for r in rows if r.get("Status", "").startswith("Skipped by you"))
if skipped:
    print(f"  Skipped by you: {skipped}")
