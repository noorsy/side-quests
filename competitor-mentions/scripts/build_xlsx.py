#!/usr/bin/env python3
"""Write the results to an .xlsx with one tab per search group, ready to upload as a Google Sheet.

Usage: build_xlsx.py BRIEF.json OUT_DIR [EXTRA.json ...]
Each URL goes on the first of its tabs in brief["tab_order"].
EXTRA.json (optional): {"tab": "...", "header": [...], "rows": [[...], ...]} for tabs that come
from elsewhere (e.g. the tool-submissions research). Writes OUT_DIR/results.xlsx.
"""
import json, os, sys
import openpyxl
from openpyxl.styles import Font, PatternFill

brief = json.load(open(sys.argv[1]))
out = sys.argv[2]
rows = json.load(open(os.path.join(out, "rows.json")))
trimmed = json.load(open(os.path.join(out, "trimmed.json")))
order = brief.get("tab_order") or list(dict.fromkeys(s["tab"] for s in brief["searches"]))

H = ["Priority", "Action", "Reachable", "Reason", "Type", "Page title", "URL", "Site", "Author", "Author link", "LinkedIn on page",
     "Email on page", "Competitors named", "Published / updated", "Best Google rank", "Searches it showed up in",
     "Page check", "Source", "Status", "Notes"]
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
    t = next((x for x in order if x in r["tabs"]), r["tabs"][0])
    tabs[t].append([r["priority"], r["action"], r.get("reachable", ""), r.get("reason", ""), r["type"], r["title"], r["url"], r["site"], r["author"], r["author_link"],
                    r["linkedin"], r["email"], r["named"], r["date"], ("" if r["rank"] == 999 else r["rank"]), r["searches"], r["read"], r.get("source", "Google search"), "Not started", r.get("notes", "")])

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
