#!/usr/bin/env python3
"""Step 3 and 4: open each submit page once (free, no browser) and sort the tracker.

Usage: precheck.py WORK_DIR [--all]
Reads WORK_DIR/tracker.csv and WORK_DIR/listing-kit.md. For each row not checked yet (or every row with
--all) it fills: Page, Cost, Account, Bot check, Badge, Fit, and a Verdict:
  Ready · Check in the browser (<why>) · Person to decide (<why>) · Person to submit (<why>) · Skip (<why>)
then sorts the tracker: Ready first, best fit first, then highest authority.
These are first guesses from the page's text; the submit step confirms them on the real form.
Page content is only parsed, never followed.
"""
import http.client, ssl
import csv, html, os, re, sys, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse

work = sys.argv[1]
redo = "--all" in sys.argv
COLS = ["Name", "Submit URL", "Type", "Fit", "Authority", "Page", "Cost", "Account", "Bot check", "Badge",
        "Verdict", "Status", "Date", "Listing URL", "What you need to do", "Notes", "Source"]
START = ("=", "+", "-", "@", "\t", "\r", "\n")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131 Safari/537.36"


def safe(v):
    v = "" if v is None else str(v)
    return "'" + v if v[:1] in START or v.lstrip()[:1] in START[:4] else v


def host_of(u):  # one way to read a host, used for every comparison
    u = (u or "").strip()
    h = (urlparse(u if "//" in u else "https://" + u).hostname or "").lower().rstrip(".")
    return h[4:] if h.startswith("www.") else h


def on_list(u, names):
    h = host_of(u)
    return bool(h) and any(h == n or h.endswith("." + n) for n in names)


def public_url(u):  # only fetch public web pages: http(s), plain host names, never local or private addresses
    p = urlparse(u)
    if p.scheme not in ("http", "https") or not p.hostname or "@" in p.netloc:
        raise ValueError("not a web address")
    if not re.fullmatch(r"[A-Za-z0-9.-]+(:\d+)?|\[[0-9A-Fa-f:.]+\](:\d+)?", p.netloc):
        raise ValueError("unusual host name")
    return u


def _check_peer(sock):  # the address actually connected to, so a changed DNS answer can't slip through
    import ipaddress
    ip = ipaddress.ip_address(sock.getpeername()[0].split("%")[0])
    if not ip.is_global:
        sock.close()
        raise ValueError("private or local address")


class _Conn(http.client.HTTPConnection):
    def connect(self):
        super().connect()
        _check_peer(self.sock)


class _SConn(http.client.HTTPSConnection):
    def connect(self):
        http.client.HTTPConnection.connect(self)  # plain TCP first, check the peer, then TLS
        _check_peer(self.sock)
        if self._tunnel_host:
            self._tunnel()
        self.sock = self._context.wrap_socket(self.sock, server_hostname=self._tunnel_host or self.host)


class _H(urllib.request.HTTPHandler):
    def http_open(self, req):
        return self.do_open(_Conn, req)


class _HS(urllib.request.HTTPSHandler):
    def https_open(self, req):
        return self.do_open(_SConn, req, context=self._context)


class _Hop(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, hdrs, newurl):
        public_url(newurl)
        return super().redirect_request(req, fp, code, msg, hdrs, newurl)


def fetch(u, headers, timeout):  # no proxies, so the connection goes straight to the checked address
    op = urllib.request.build_opener(urllib.request.ProxyHandler({}), _H, _HS(context=ssl.create_default_context()), _Hop)
    return op.open(urllib.request.Request(public_url(u), headers=headers), timeout=timeout)


def kit_field(text, name):
    m = re.search(r"^\s*-\s*%s[^:\n]*:\s*(.*)$" % re.escape(name), text, re.I | re.M)
    return m.group(1).strip() if m else ""


kpath = os.path.join(work, "listing-kit.md")
if not os.path.exists(kpath):
    sys.exit(f"No listing kit at {kpath}: make it first (step 1).")
kit = open(kpath).read()
words = [w.strip().lower() for w in re.split(r"[,;]", kit_field(kit, "Categories") + "," + kit_field(kit, "Tags")) if len(w.strip()) > 2]
never = [host_of(w) for w in re.split(r"[,;\s]+", kit_field(kit, "Sites never to submit to")) if "." in w]
badges_ok = kit_field(kit, "Badges or backlinks").lower().startswith("yes")

tpath = os.path.join(work, "tracker.csv")
rows = list(csv.DictReader(open(tpath, encoding="utf-8-sig")))
for r in rows:
    for k, v in r.items():
        if isinstance(v, str) and v.startswith("'") and v[1:2] in START:
            r[k] = v[1:]

PRICE = re.compile(r"(?:[$€£]\s?\d+(?:[.,]\d+)?|\d+(?:[.,]\d+)?\s?(?:usd|eur|gbp)\b)", re.I)
PAID_WORDS = re.compile(r"\b(featured listing|get featured|fast[- ]track|skip the (?:queue|line)|expedited?|priority review|paid listing|lifetime deal)\b", re.I)
FREE_WORDS = re.compile(r"\b(submit (?:your \w+ )?for free|free (?:listing|submission|plan|option)|it'?s free|free forever|basic \(free\)|\bfree\b)", re.I)
BADGE = re.compile(r"\b(?:add|place|embed|display|put|requires?|must)\b[^.]{0,60}\b(?:badge|backlink|link back|dofollow)", re.I)


def check(r):
    url = r.get("Submit URL") or ""
    url = url if url.startswith("http") else "https://" + url
    out = {}
    host = host_of(url)
    if on_list(url, never):
        out.update(Page="not checked", Verdict="Skip (on your never list)")
        return out
    try:
        resp = fetch(url, {"User-Agent": UA, "Accept-Language": "en"}, 25)
        raw = resp.read(2_000_000).decode("utf-8", "replace")
        final = resp.geturl()
        if on_list(final, never):
            return {"Page": "redirects to a site on your never list", "Verdict": "Skip (on your never list)"}
    except urllib.error.HTTPError as e:
        if e.code in (404, 410):
            return {"Page": f"dead ({e.code})", "Verdict": f"Skip (dead page, {e.code})"}
        return {"Page": f"blocked us ({e.code})", "Verdict": "Check in the browser (could not pre-check)"}
    except ValueError as e:
        return {"Page": f"not fetched ({e})", "Verdict": "Skip (not a public web page)"}
    except Exception as e:
        return {"Page": f"could not load ({str(e)[:40]})", "Verdict": "Check in the browser (could not pre-check)"}
    fpath = urlparse(final).path.rstrip("/")
    if urlparse(url).path.rstrip("/") and not fpath:
        out["Page"] = "redirects to the home page"
    else:
        out["Page"] = "loads"
    body = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", raw)
    text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body)))
    low = text.lower()
    if re.search(r"just a moment|checking your browser|cf-chl", raw, re.I) and len(text) < 3000:
        out["Bot check"] = "Cloudflare challenge"
    elif re.search(r"challenges\.cloudflare\.com/turnstile|cf-turnstile", raw, re.I):
        out["Bot check"] = "Turnstile"
    elif re.search(r"google\.com/recaptcha|g-recaptcha|grecaptcha", raw, re.I):
        out["Bot check"] = "reCAPTCHA"
    elif re.search(r"hcaptcha\.com|h-captcha", raw, re.I):
        out["Bot check"] = "hCaptcha"
    elif re.search(r"\b(what is|how much is|solve|answer)\b[^<>?]{0,20}\d+\s*[+x*-]\s*\d+", text, re.I) or re.search(r"name=[\"'](captcha|math|human|quiz)", raw, re.I):
        out["Bot check"] = "maths question"
    else:
        out["Bot check"] = "none seen"
    acc = []
    if "github.com" in host:
        acc.append("GitHub pull request")
    if re.search(r"(sign|log) ?in with google|continue with google|accounts\.google\.com", raw, re.I):
        acc.append("Google sign-in")
    if re.search(r"(sign|log) ?in with github|continue with github|github\.com/login/oauth", raw, re.I):
        acc.append("GitHub sign-in")
    if re.search(r"type=[\"']password[\"']", raw, re.I):
        acc.append("email + password")
    out["Account"] = ", ".join(acc) or "none seen"
    prices, paid, free = PRICE.findall(text), PAID_WORDS.search(text), FREE_WORDS.search(text)
    if (prices or paid) and free:
        out["Cost"] = "free + paid extras"
    elif prices:
        out["Cost"] = "looks paid only"
    elif paid:
        out["Cost"] = "paid extras seen, no free option seen"
    else:
        out["Cost"] = "looks free"
    out["Badge"] = "asks for a badge or backlink" if BADGE.search(text) else "none seen"
    hits = sorted({w for w in words if w in low})
    out["Fit"] = ("High" if len(hits) >= 2 else "Some" if hits else "Low") + (f" ({', '.join(hits[:3])})" if hits else "")
    why_person = []
    if out["Bot check"] not in ("none seen",):
        why_person.append(out["Bot check"])
    if "email + password" in out["Account"] and "Google sign-in" not in out["Account"]:
        why_person.append("password sign-up")
    if "GitHub pull request" in out["Account"]:
        why_person.append("pull request from your account")
    if out["Page"].startswith("redirects"):
        out["Verdict"] = "Check in the browser (submit page moved)"
    elif out["Cost"] in ("looks paid only", "paid extras seen, no free option seen"):
        out["Verdict"] = "Person to decide (looks paid only: " + ", ".join((prices[:2] or [])) + (" " + paid.group(0) if paid else "") + ")"
    elif out["Badge"] != "none seen" and not badges_ok:
        out["Verdict"] = "Person to decide (asks for a badge or backlink)"
    elif why_person:
        out["Verdict"] = "Person to submit (" + ", ".join(why_person) + ")"
    else:
        out["Verdict"] = "Ready"
    return out


for r in rows:
    if r.get("Status", "Not started") in ("", "Not started") and on_list(r.get("Submit URL"), never):
        r["Verdict"], r["Status"] = "Skip (on your never list)", "Skip (on your never list)"
todo = [r for r in rows if (redo or not r.get("Verdict")) and not r.get("Status", "").startswith("Skip")]
with ThreadPoolExecutor(8) as ex:
    for r, res in zip(todo, ex.map(check, todo)):
        r.update(res)
        if res.get("Verdict", "").startswith("Person to"):
            r["What you need to do"] = r.get("What you need to do") or res["Verdict"]

ORDER = ["Ready", "Check", "Person to decide", "Person to submit", "Skip"]
FIT = {"High": 0, "Some": 1, "Low": 2}


def num(v):
    m = re.search(r"\d+", v or "")
    return int(m.group(0)) if m else -1


done = lambda r: (r.get("Status") or "Not started") != "Not started"
rows.sort(key=lambda r: (done(r), next((i for i, o in enumerate(ORDER) if (r.get("Verdict") or "").startswith(o)), 9),
                         FIT.get((r.get("Fit") or "").split(" ")[0], 3), -num(r.get("Authority"))))
with open(tpath, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(COLS)
    for r in rows:
        w.writerow([safe(r.get(c, "")) for c in COLS])
from collections import Counter
print(f"checked {len(todo)} of {len(rows)}:", dict(Counter((r.get('Verdict') or '').split(' (')[0] for r in rows)))
