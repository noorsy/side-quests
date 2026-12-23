#!/usr/bin/env python3
"""Write the results to results.csv (always) and results.xlsx (one tab per search group, ready to upload
as a Google Sheet). The CSV needs nothing installed; the .xlsx needs openpyxl.

Usage: build_xlsx.py BRIEF.json OUT_DIR [EXTRA.json ...]
Each URL goes on the first of its tabs in brief["tab_order"].
EXTRA.json (optional): {"tab": "...", "header": [...], "rows": [[...], ...]} for tabs that come
from elsewhere (e.g. the tool-submissions research); they go in the .xlsx only.
Writes OUT_DIR/results.csv, OUT_DIR/trimmed.csv and OUT_DIR/results.xlsx.
"""
import csv, json, os, sys

brief = json.load(open(sys.argv[1]))
out = sys.argv[2]
rows = json.load(open(os.path.join(out, "rows.json")))
trimmed = json.load(open(os.path.join(out, "trimmed.json")))
order = brief.get("tab_order") or list(dict.fromkeys(s["tab"] for s in brief["searches"]))

H = ["Priority", "Action", "Reachable", "Reason", "Type", "Page title", "URL", "Site", "Author", "Author link", "LinkedIn on page",
     "Email on page", "Competitors named", "Published / updated", "Best Google rank", "Searches it showed up in",
     "Page check", "Source", "Status", "Notes"]
FORMULA_START = ("=", "+", "-", "@", "\t", "\r", "\n")


def safe(v):
    """Page titles, authors etc. come from other people's websites: never let one run as a spreadsheet formula."""
    return "'" + v if isinstance(v, str) and v[:1] in FORMULA_START or isinstance(v, str) and v.lstrip()[:1] in FORMULA_START[:4] else v


def cells(r):
    return [r["priority"], r["action"], r.get("reachable", ""), r.get("reason", ""), r["type"], r["title"], r["url"], r["site"], r["author"], r["author_link"],
            r["linkedin"], r["email"], r["named"], r["date"], ("" if r["rank"] == 999 else r["rank"]), r["searches"], r["read"], r.get("source", "Google search"), "Not started", r.get("notes", "")]


def tab_of(r):
    return next((x for x in order if x in r["tabs"]), r["tabs"][0])


# CSV first: one file with every kept link (a Tab column says which tab it belongs on), one with the trimmed ones.
# utf-8-sig so Excel opens accents and dashes correctly.
with open(os.path.join(out, "results.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["Tab"] + H)
    for r in sorted(rows, key=lambda r: (order.index(tab_of(r)) if tab_of(r) in order else 99, r["priority"], r["rank"])):
        w.writerow([safe(v) for v in [tab_of(r)] + cells(r)])
with open(os.path.join(out, "trimmed.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["Why it was dropped", "Page title", "URL", "Searches"])
    for t in trimmed:
        w.writerow([safe(v) for v in (t["why"], t["title"], t["url"], t["searches"])])
print(os.path.join(out, "results.csv"), len(rows), "rows;", os.path.join(out, "trimmed.csv"), len(trimmed), "rows")

try:
    import openpyxl
    from openpyxl.styles import Font, PatternFill
except ImportError:
    sys.exit("openpyxl is not installed, so only the CSV files were written. For the .xlsx too, run this again with "
             "`uv run --with openpyxl python build_xlsx.py ...` or install openpyxl.")

wb = openpyxl.Workbook()
readme = wb.active
readme.title = "Read me"
for line in brief.get("readme", []):
    readme.append([line])

tabs = {}
for t in order:
    ws = wb.create_sheet(t[:31])
    ws.append(H)
    tabs[t] = ws
for r in rows:
    tabs[tab_of(r)].append(cells(r))

for path in sys.argv[3:]:
    ex = json.load(open(path))
    name = ex["tab"][:31]
    if name in wb.sheetnames:
        ws = wb[name]
    else:
        ws = wb.create_sheet(name, index=1)  # submission places go right after "Read me"
        ws.append(ex["header"])
    for row in ex["rows"]:
        ws.append(row)

tr = wb.create_sheet("Trimmed (spot-check)")
tr.append(["Why it was dropped", "Page title", "URL", "Searches"])
for t in trimmed:
    tr.append([t["why"], t["title"], t["url"], t["searches"]])

# keep every text cell as text (openpyxl would store a string starting with "=" as a formula)
for ws in wb.worksheets:
    for row in ws.iter_rows():
        for c in row:
            if isinstance(c.value, str) and c.value[:1] == "=":
                c.data_type = "s"

bold, fill = Font(bold=True), PatternFill("solid", fgColor="EEEEEE")
link = Font(color="0563C1", underline="single")
WIDTH = {"Action": 34, "Type": 20, "Page title": 50, "Page title ": 50, "URL": 45, "Why it was dropped": 40,
         "Searches it showed up in": 30, "Reason": 50, "Reachable": 22, "Searches": 30, "Page check": 24, "Competitors named": 22}
for ws in wb.worksheets[1:]:
    head = [c.value for c in ws[1]]
    for c in ws[1]:
        c.font, c.fill = bold, fill
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions  # filter and sort by priority, action, type...
    for i, h in enumerate(head, 1):
        ws.column_dimensions[ws.cell(1, i).column_letter].width = WIDTH.get(h, 16)
    # make addresses clickable: the page, the author, LinkedIn, email (only the first one in a cell)
    for col in [i for i, h in enumerate(head, 1) if h in ("URL", "Author link", "LinkedIn on page", "Email on page")]:
        for row in ws.iter_rows(min_row=2, min_col=col, max_col=col):
            c = row[0]
            v = str(c.value or "").split(" ")[0]
            if v.startswith("http"):
                c.hyperlink, c.font = v, link
            elif "@" in v:
                c.hyperlink, c.font = "mailto:" + v, link
readme.column_dimensions["A"].width = 140
p = os.path.join(out, "results.xlsx")
wb.save(p)
print(p, {ws.title: ws.max_row - 1 for ws in wb.worksheets})
