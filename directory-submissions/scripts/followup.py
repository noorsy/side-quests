#!/usr/bin/env python3
"""Step 6: days after submitting, check which listings went live.

Usage: followup.py WORK_DIR [--serper]
For every row whose Status starts with "Submitted" or "Queued", looks for your website on that directory:
first with the directory's own search (free), then, with --serper, with a Google search
site:<directory> "<your domain>" (1 Serper credit per row; key from SERPER_API_KEY or
~/.config/side-quests/serper.env). A found listing sets Status "Live" and fills Listing URL.
Then prints what's still waiting on you (the "What you need to do" column).
"""
import http.client, ssl
import csv, json, os, re, sys, urllib.parse, urllib.request
from urllib.parse import urlparse

work = sys.argv[1]
use_serper = "--serper" in sys.argv
COLS = ["Name", "Submit URL", "Type", "Fit", "Authority", "Page", "Cost", "Account", "Bot check", "Badge",
        "Verdict", "Status", "Date", "Listing URL", "What you need to do", "Notes", "Source"]
START = ("=", "+", "-", "@", "\t", "\r", "\n")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131 Safari/537.36"


def safe(v):
    v = "" if v is None else str(v)
    return "'" + v if v[:1] in START or v.lstrip()[:1] in START[:4] else v


kit = open(os.path.join(work, "listing-kit.md")).read()
field = lambda n: (re.search(r"^\s*-\s*%s[^:\n]*:\s*(.*)$" % re.escape(n), kit, re.I | re.M) or [None, ""])[1].strip()
name, site = field("Name"), field("Website")
mydom = urlparse(site if "//" in site else "https://" + site).netloc.lower().replace("www.", "")
if not mydom:
    sys.exit("The listing kit has no Website: add it first.")

tpath = os.path.join(work, "tracker.csv")
rows = list(csv.DictReader(open(tpath, encoding="utf-8-sig")))
for r in rows:
    for k, v in r.items():
        if isinstance(v, str) and v.startswith("'") and v[1:2] in START:
            r[k] = v[1:]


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


def get(url):
    try:
        return fetch(url, {"User-Agent": UA}, 20).read(1_500_000).decode("utf-8", "replace")
    except Exception:
        return ""


def site_search(dom):
    for path in ("/search?q=", "/?s=", "/search?query=", "/tools?search="):
        url = f"https://{dom}{path}{urllib.parse.quote(name or mydom)}"
        raw = get(url)
        if mydom in raw.lower():
            links = re.findall(r'href=["\'](/[^"\'#?]*%s[^"\'#?]*)["\']' % re.escape(re.sub(r"\W+", "-", name.lower()).strip("-") or "x"), raw, re.I)
            return f"https://{dom}{links[0]}" if links else url
    return ""


serper_key = ""
if use_serper:
    serper_key = os.environ.get("SERPER_API_KEY", "")
    kf = os.path.expanduser("~/.config/side-quests/serper.env")
    if not serper_key and os.path.exists(kf):
        for line in open(kf):
            k, _, v = line.strip().partition("=")
            if k.strip().removeprefix("export ").strip() == "SERPER_API_KEY":
                serper_key = v.strip().strip("\"'")
    if not serper_key:
        sys.exit("NO_SERPER_KEY: --serper needs SERPER_API_KEY or ~/.config/side-quests/serper.env")


def google(dom):
    body = json.dumps({"q": f'site:{dom} "{mydom}"', "num": 10}).encode()
    req = urllib.request.Request("https://google.serper.dev/search", data=body,
                                 headers={"X-API-KEY": serper_key, "Content-Type": "application/json"})
    try:
        res = json.load(urllib.request.urlopen(req, timeout=30)).get("organic", [])
    except Exception:
        return ""
    return res[0]["link"] if res else ""


checked = live = 0
for r in rows:
    if not (r.get("Status") or "").startswith(("Submitted", "Queued")):
        continue
    dom = urlparse(r["Submit URL"] if "//" in r["Submit URL"] else "https://" + r["Submit URL"]).netloc.replace("www.", "")
    checked += 1
    found = site_search(dom) or (google(dom) if serper_key else "")
    if found:
        r["Status"], r["Listing URL"] = "Live", found
        live += 1
with open(tpath, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(COLS)
    for r in rows:
        w.writerow([safe(r.get(c, "")) for c in COLS])
print(f"checked {checked} submitted listings, {live} now live" + ("" if use_serper else " (site search only; add --serper to also ask Google)"))
waiting = [r for r in rows if r.get("What you need to do") and r.get("Status") not in ("Live",) and not (r.get("Status") or "").startswith("Skip")]
if waiting:
    print("\nStill waiting on you:")
    for r in waiting:
        print(f"  {r['Name']}: {r['What you need to do']}")
