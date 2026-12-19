#!/usr/bin/env python3
"""Build the files people download.

Run from the repo root:  python3 scripts/build.py

It does four things:
1. Copies the roadmap files from project/ into app/data/, so the app and the
   Claude project always use the same content.
2. Builds dist/naval-app.html: the app as ONE file, with the data inside it.
   This is the easiest file to turn into a Claude artifact.
3. Zips the skill into dist/naval-skill.zip, ready to upload to Claude.
4. Checks the content: no em dashes, unique case IDs, every case and
   prerequisite points to a real node.
Exit code 1 if a check fails.
"""
import json
import pathlib
import re
import shutil
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROJECT = ROOT / "project"
APP = ROOT / "app"
DIST = ROOT / "dist"
SKILL = ROOT / "skill" / "naval"
DATA_FILES = ["skill-map", "levels", "weights", "world-bible", "case-bank"]

problems = []


def check_text(path):
    text = path.read_text(encoding="utf-8")
    if "\u2014" in text:
        problems.append(f"{path.relative_to(ROOT)}: has an em dash")
    return text


# 1. Sync app data
(APP / "data").mkdir(parents=True, exist_ok=True)
data = {}
for name in DATA_FILES:
    src = PROJECT / f"{name}.md"
    text = check_text(src)
    (APP / "data" / f"{name}.md").write_text(text, encoding="utf-8")
    data[f"data/{name}.md"] = text

# 2. One-file app: serve data/*.md from inside the page
html = check_text(APP / "index.html")
shim = (
    "<script>/* built by scripts/build.py: data files inside the page */\n"
    "(function(){const D=" + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";"
    "const f=window.fetch.bind(window);"
    "window.fetch=function(u,o){const k=String(u).replace(/^\\.?\\//,'');"
    "if(Object.prototype.hasOwnProperty.call(D,k))"
    "return Promise.resolve(new Response(D[k],{status:200,headers:{'Content-Type':'text/markdown'}}));"
    "return f(u,o)}})();</script>\n"
)
marker = '<meta name="viewport"'
if marker not in html:
    problems.append("app/index.html: viewport meta not found, can't place the data shim")
else:
    i = html.index(marker)
    i = html.index(">", i) + 1
    out = html[:i] + "\n" + shim + html[i:]
    pic = APP / "naval.jpg"
    if pic.exists():  # the one-file app carries Naval's portrait inside it
        import base64
        out = out.replace("naval.jpg", "data:image/jpeg;base64," + base64.b64encode(pic.read_bytes()).decode())
    DIST.mkdir(exist_ok=True)
    (DIST / "naval-app.html").write_text(out, encoding="utf-8")

# 3. Skill zip (folder "naval" at the top of the zip)
for p in SKILL.rglob("*.md"):
    check_text(p)
zpath = DIST / "naval-skill.zip"
if zpath.exists():
    zpath.unlink()
with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(SKILL.rglob("*")):
        if p.is_file():
            z.write(p, p.relative_to(SKILL.parent).as_posix())

# 4. Content checks
skill_map = data["data/skill-map.md"]
nodes = set(re.findall(r"^\| ((?:[A-Z]+-\d+)|BOSS-[A-Z]+|FINAL BOSS) \|", skill_map, re.M))
cases = re.findall(r"^### (C\d+) \u00b7 ([A-Z]+-\d+) \u00b7", data["data/case-bank.md"], re.M)
ids = [c for c, _ in cases]
for dup in sorted({c for c in ids if ids.count(c) > 1}):
    problems.append(f"case-bank.md: case {dup} appears twice")
for cid, node in cases:
    if node not in nodes:
        problems.append(f"case-bank.md: {cid} points to unknown node {node}")
for row in re.findall(r"^\| ([A-Z]+-\d+) \| [^|]+ \| ([^|]+) \|", skill_map, re.M):
    for ref in re.findall(r"\b[A-Z]{2,4}-\d{2}\b", row[1]):
        if ref not in nodes:
            problems.append(f"skill-map.md: {row[0]} needs unknown node {ref}")
for p in list(ROOT.glob("*.md")) + list((ROOT / "docs").glob("*.md")):
    check_text(p)

print(f"nodes {len(nodes)}, cases {len(cases)}")
print(f"wrote app/data/*.md, {(DIST / 'naval-app.html').relative_to(ROOT)}, {zpath.relative_to(ROOT)}")
if problems:
    print("\nPROBLEMS:")
    for p in problems:
        print(" -", p)
    sys.exit(1)
print("all checks passed")
