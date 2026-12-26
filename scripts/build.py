#!/usr/bin/env python3
"""Build the files people download.

Run from the repo root:  python3 scripts/build.py

It does six things:
1. Copies the roadmap files from project/ into app/data/, so the app and the
   Claude project always use the same content.
2. Builds app/data/course.json from course/: the plan, every built case's
   milestones and files, the hypercare tickets, the kata and randori banks.
   Copies the client packs, the coach notes and the site facts for the app's
   client chat (app/data/packs, app/data/coach).
   Packs each client's files into dist/files/<ID>.zip.
3. Joins src/ (app.html, css/, js/, icons/) into app/index.html. Edit src/,
   never app/index.html.
4. Builds dist/dojo-app.html: the app as ONE file, with data, font and icon
   inside it. This is the easiest file to turn into a Claude artifact.
5. Packs the skill into dist/dojo.skill, ready to add to Claude, and the same
   file as dist/dojo-skill.zip for places that only take a .zip.
6. Checks the content: no em dashes, unique case IDs, every case and
   prerequisite points to a real node, 120 or more randori cards. Then
   scripts/check_repo.py looks for what GitHub can't show: CSV files with
   rows of different lengths, tables without a line above, dead links.
Exit code 1 if a check fails.
"""
import datetime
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
SKILL = ROOT / "skill" / "dojo"
SRC = ROOT / "src"
DATA_FILES = ["skill-map", "levels", "weights", "world-bible", "case-bank"]
COURSE = ROOT / "course"
REPO = "https://github.com/MauliMogal/dojo/blob/main/"

problems = []


def make_zip(path, files):
    """A zip that only changes when its content changes: fixed dates, sorted names."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.unlink(missing_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data_ in sorted(files):
            i = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            i.compress_type = zipfile.ZIP_DEFLATED
            i.external_attr = 0o644 << 16
            z.writestr(i, data_)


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

# 2. Course data for the app
def rows(text, start):
    """Table rows (as lists of cells) whose first cell matches `start`."""
    out = []
    for line in text.splitlines():
        if re.match(r"^\| *(" + start + r") *\|", line):
            out.append([c.strip() for c in line.strip().strip("|").split("|")])
    return out


def site_apps(ptext):
    """Which apps the practice site needs, in words, from the line "Your site" of a client pack. Empty: the client has no site."""
    m = re.search(r"^- \*\*(?:Your site|Site):\*\*(.*)$", ptext, re.M)
    if not m:
        return ""
    line = m.group(1).replace("*", "")
    if "not empty" in line:
        return "backup"
    without = re.search(r"\bno India Compliance", line)
    line = line.replace("no India Compliance", "")
    apps = [a for a in ("ERPNext", "Frappe HR", "India Compliance", "Education", "Frappe CRM", "Helpdesk") if a in line]
    text = " and ".join(filter(None, [", ".join(apps[:-1]), apps[-1]])) if apps else ""
    return text + (" only" if len(apps) == 1 and " only" in line and not without else "") + (", without India Compliance" if without else "")


plan = check_text(COURSE / "PLAN.md")
PHASES = [  # the dates from PLAN.md. The hours are counted below
    {"n": 1, "belt": "White", "from": "2026-12-26", "to": "2026-12-27"},
    {"n": 2, "belt": "Yellow", "from": "2026-12-28", "to": "2027-01-24"},
    {"n": 3, "belt": "Green", "from": "2027-01-25", "to": "2027-02-07"},
    {"n": 4, "belt": "Brown", "from": "2027-02-08", "to": "2027-02-28"},
    {"n": 5, "belt": "Black", "from": "2027-03-01", "to": "2027-03-31"},
]
course = {"start": PHASES[0]["from"], "end": PHASES[-1]["to"], "core_hours": 0, "phases": PHASES, "belts": [], "cases": [],
          "hypercare": [], "quick": [], "randori": []}
for m in re.finditer(r"^### (White|Yellow|Green|Brown|Black) Belt: (.+?)\.? Phase \d\n(.*?)(?=^### |^## )", plan, re.M | re.S):
    belt, title, body = m.group(1), re.sub(r"\s*\(.*\)$", "", m.group(2)), m.group(3)
    tries = re.search(r"^\*\*Second try, if the grading is not passed:\*\* (.+)$", body, re.M)  # which client comes after a grading that was not passed
    course["belts"].append({"id": belt, "title": title, "again": re.findall(r"IMP-\d+", tries.group(1)) if tries else []})
    for cid, client, teaches, data_, typ, hrs, app_ in rows(body, r"(?:IMP-\d+|GR-[A-Z])"):
        name, _, about = client.partition(", ")
        c = {"id": cid, "belt": belt, "name": name, "about": about, "teaches": teaches, "data": data_,
             "type": typ.split(" ")[0], "hours": int(hrs), "app": app_, "built": False}
        for folder in sorted((COURSE / "cases").glob(cid + "-*")):
            pack = next(iter(folder.glob("*client-pack.md")), None)
            notes = next(iter(folder.glob("*coach-notes.md")), None)
            if not pack or not notes:
                continue
            ptext, ntext = check_text(pack), check_text(notes)
            c["built"] = True
            (APP / "data" / "packs").mkdir(exist_ok=True)
            (APP / "data" / "packs" / f"{cid}.md").write_text(ptext, encoding="utf-8")
            data[f"data/packs/{cid}.md"] = ptext
            # what Sensei reads in the app's client chat. The screens never show it.
            (APP / "data" / "coach").mkdir(exist_ok=True)
            (APP / "data" / "coach" / f"{cid}.md").write_text(ntext, encoding="utf-8")
            data[f"data/coach/{cid}.md"] = ntext
            c["pack"] = REPO + pack.relative_to(ROOT).as_posix().replace(" ", "%20")
            c["site"] = site_apps(ptext)
            if not c["site"] and "**No site.**" not in ptext:
                problems.append(f"{cid}: the client pack does not say which apps the site needs")
            c["ms"] = [{"id": a, "t": b, "done": d} for a, b, d in (r[:3] for r in rows(ptext, r"M\d"))]
            ck = re.search(r"Checkpoints: the coach checks your site after (.+?)\.", ptext)
            c["checks"] = re.findall(r"M\d", ck.group(1)) if ck else []
            c["files"] = [{"n": f.name, "u": REPO + f.relative_to(ROOT).as_posix().replace(" ", "%20")}
                          for f in sorted((folder / "files").iterdir()) if f.is_file()]
            if len(c["files"]) > 1:
                make_zip(DIST / "files" / f"{cid}.zip",
                         [(f"{cid} {name}/{f.name}", f.read_bytes()) for f in (folder / "files").iterdir() if f.is_file()])
                c["zip"] = REPO.replace("/blob/", "/raw/") + f"dist/files/{cid}.zip"
            for t in re.finditer(r"^- \*\*(T\d) \(([^)]*)\)\.? ([^*]*?):\*\* (.+?)(?=^- \*\*|^\*\*|^## |\Z)", ntext, re.M | re.S):
                course["hypercare"].append({"id": f"{cid}-{t.group(1)}", "case": cid, "who": t.group(3), "text": " ".join(t.group(4).split())})
        course["cases"].append(c)
for p in PHASES:  # the hours of a belt: its core clients and the grading
    p["hours"] = sum(c["hours"] for c in course["cases"] if c["belt"] == p["belt"] and c["type"] != "Stretch")
course["core_hours"] = sum(p["hours"] for p in PHASES)
every = sum(c["hours"] for c in course["cases"])
said = re.search(r"Core work: about (\d+) hours\. Everything including stretch cases: about (\d+) hours", plan)
if not said or abs(int(said[1]) - course["core_hours"]) > 5 or abs(int(said[2]) - every) > 10:
    problems.append(f"PLAN.md: the hours in the text don't fit the tables: core {course['core_hours']}, all {every}")
for b in course["belts"]:
    if not b["again"] or any(not any(c["id"] == i and c["belt"] == b["id"] and c["type"] == "Stretch" for c in course["cases"]) for i in b["again"]):
        problems.append(f"PLAN.md: {b['id']} Belt: the second try must be a stretch client of that belt: {b['again']}")

def calendar():
    """A date for every core client and grading. The app does the same sum: whenOf() in src/js/2-course.js."""
    out = []
    for p in PHASES:
        a, b = (datetime.date.fromisoformat(p[k]) for k in ("from", "to"))
        sunday = b - datetime.timedelta((b.weekday() + 1) % 7)
        end = sunday if sunday >= a else b
        days = [a + datetime.timedelta(i) for i in range((end - a).days + 1)]
        pace = [7 if d.weekday() > 4 else 2 for d in days]
        todo = sorted((c for c in course["cases"] if c["belt"] == p["belt"] and c["type"] != "Stretch"), key=lambda c: c["type"] == "Grading")
        done, all_ = 0, sum(c["hours"] for c in todo)
        for c in todo:
            done += c["hours"]
            i = next((i for i in range(len(days)) if sum(pace[:i + 1]) / sum(pace) * all_ >= done - .01), len(days) - 1)
            out.append((days[i], p["belt"], c))
    return out


cal = calendar()
lines = ["| Done by | Client | App | Hours | Belt |", "|---|---|---|---|---|"]
for d, belt, c in cal:
    who = f"**{c['belt']} Belt grading**" if c["type"] == "Grading" else f"{c['id']} {c['name']}"
    lines.append(f"| {d:%a} {d.day} {d:%b} | {who} | {c['app']} | {c['hours']} | {belt} |")
now = re.sub(r"(<!-- calendar: [^>]*-->\n).*?(<!-- /calendar -->)", lambda m: m[1] + "\n" + "\n".join(lines) + "\n\n" + m[2], plan, count=1, flags=re.S)
if now == plan and lines[-1] not in plan:
    problems.append("PLAN.md: no place for the calendar")
if now != plan:
    (COURSE / "PLAN.md").write_text(now, encoding="utf-8")
course["when"] = {c["id"]: d.isoformat() for d, _, c in cal}  # only for the tests: the app works it out itself
facts = check_text(SKILL / "references" / "site-facts.md")
(APP / "data" / "coach" / "site-facts.md").write_text(facts, encoding="utf-8")
data["data/coach/site-facts.md"] = facts
kata = check_text(COURSE / "kata.md")
course["quick"] = [{"id": a, "q": b, "a": c_, "w": d} for a, b, c_, d in (r[:4] for r in rows(kata, r"Q\d+"))]
rand = check_text(COURSE / "randori.md")
for block in re.split(r"^### ", rand, flags=re.M)[1:]:
    head, _, body = block.partition("\n")
    rid, kind, lv = [x.strip() for x in head.split("\u00b7")]
    f = dict(re.findall(r"^\*\*(Who|Says|Hidden|Good|Trap):\*\* (.+)$", body, re.M))
    if len(f) != 5:
        problems.append(f"randori.md: {rid} misses a field")
    after = re.search(r"^\*\*After:\*\* (\S+)$", body, re.M)  # the people of a client: only when that client is finished
    if after and after[1] not in {c["id"] for c in course["cases"]}:
        problems.append(f"randori.md: {rid} waits for a client that isn't there")
    course["randori"].append({"id": rid, "kind": kind, "lv": int(lv), **{k.lower(): v for k, v in f.items()}, **({"after": after[1]} if after else {})})
if len(course["randori"]) < 120 or len({r["id"] for r in course["randori"]}) != len(course["randori"]):
    problems.append("randori.md: fewer than 120 cards, or an ID appears twice")
clients = [c for c in course["cases"] if c["type"] != "Grading"]
said = re.search(r"^## The catalogue: (\d+) cases and (\d+) gradings", plan, re.M)
if not said or (len(clients), len(course["cases"]) - len(clients)) != (int(said.group(1)), int(said.group(2))) or len(course["belts"]) != 5:
    problems.append(f"PLAN.md: the catalogue title doesn't match its tables ({len(clients)} cases)")
if len({c["id"] for c in course["cases"]}) != len(course["cases"]):
    problems.append("PLAN.md: a case ID appears twice")
data["data/course.json"] = json.dumps(course, ensure_ascii=False, separators=(",", ":"))
(APP / "data" / "course.json").write_text(data["data/course.json"], encoding="utf-8")
# the address of your own app, for the project instructions it writes. Empty here: each copy has its own.
own = APP / "data" / "app.json"
if not own.exists():
    own.write_text('{"url": ""}\n', encoding="utf-8")
data["data/app.json"] = '{"url": ""}'

# 2b. First week: the names of the jobs and the messages of each day, for Dojo's own page about it
W = SRC / "week"
WEEKS = {"erp": ("first-week", "ERPNext", "desk"), "hr": ("first-week-hr", "Frappe HR", "desk"), "crm": ("first-week-crm", "Frappe CRM", "spa"), "hd": ("first-week-helpdesk", "Helpdesk", "spa")}
WORD = re.compile(r"(\w+):'([^'\\]*)'")
week_jobs = {}
for kit in WEEKS:
    texts = dict(WORD.findall(check_text(W / kit / "1-words.js")))
    week_jobs[kit] = {"names": {k[2:]: v for k, v in texts.items() if k.startswith("j_")}}
    if kit == "erp":  # its messages depend on how goods come in and go out: Dojo has that list by hand
        continue
    body = check_text(W / kit / "3-jobs.js").split("const WEEK=[", 1)[1].split("\n];", 1)[0]
    days, belongs = [[] for _ in range(5)], {}
    for item in re.split(r"\n(?=  [{\w])", body):
        m = re.match(r"\s*(?:\{id:'\w+',day:(\d),job:'(\w+)'|change\('\w+',(\d),'(\w+)'|newTick\('\w+',(\d))", item)
        if not m:
            continue
        d, j = next(int(x) for x in (m[1], m[3], m[5]) if x), m[2] or m[4] or "tick"
        if j not in week_jobs[kit]["names"]:
            problems.append(f"src/week/{kit}: the job {j} has no name")
        for k in re.findall(r"'(\w+_(?:open|close|title|help))'", item):
            if k in texts and k not in belongs:
                days[d].append(k)
                belongs[k] = j
    lost = [k for k in texts if re.search(r"_(open|close|title|help)$", k) and k not in belongs]
    if lost:
        problems.append(f"src/week/{kit}: Dojo does not show these messages: " + ", ".join(lost))
    week_jobs[kit].update(days=days, job=belongs)

# 3. The page: src/ joined into one readable file
icons = {}
for f in sorted((SRC / "icons").glob("*.svg")):
    svg = re.sub(r"<!--.*?-->", "", f.read_text(encoding="utf-8"), flags=re.S)
    icons[f.stem] = re.sub(r"\s*\n\s*", "", re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1)).replace(" />", "/>").strip()
order = lambda f: (int(re.match(r"\d+", f.name).group(0)), f.name)
css = "\n".join(check_text(f).strip() for f in sorted((SRC / "css").glob("*.css"), key=order))
js = "\n\n".join(check_text(f).strip() for f in sorted((SRC / "js").glob("*.js"), key=order))
for name in sorted(set(re.findall(r"icon\('([a-z0-9-]+)'", js)) - set(icons)):
    problems.append(f"src/icons: {name}.svg is missing")
js = js.replace("/*ICONS*/{}", "{\n" + ",\n".join(f"  {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in icons.items()) + "\n}")
js = js.replace("/*WEEKJOBS*/{}", json.dumps(week_jobs, ensure_ascii=False, separators=(",", ":")))
html = check_text(SRC / "app.html").replace("/*CSS*/", css).replace("/*JS*/", js)
(APP / "index.html").write_text(html, encoding="utf-8")

# 3b. First week: one page for the customer's own practice site, one for each app (src/week/ joined into one file)
tokens = re.search(r":root\{\n(.*?)\n\}", check_text(SRC / "css" / "1-tokens.css"), re.S).group(1)
tokens = ":host{\n" + "\n".join(l for l in tokens.splitlines() if not re.search(r"--(belt|wood)|/\* (belts|the name)", l)) + "\n}\n"
DIST.mkdir(exist_ok=True)
for kit, (file, app_name, beside) in WEEKS.items():
    texts = [W / "words.js", W / f"{beside}-words.js", W / kit / "1-words.js"]  # shared by all, shared by apps with the same kind of screen, the app's own
    parts = texts + [W / "site.js", W / "frame.js", W / f"{beside}.js"] + [W / kit / f for f in ("2-site.js", "3-jobs.js", "4-judge.js")] + [W / f for f in ("state.js", "ui.js", "start.js")]
    wjs = "\n\n".join(check_text(f).strip() for f in parts)
    used = sorted(set(re.findall(r"icon\('([a-z0-9-]+)'", wjs)) | {"check", "repeat", "minus", "circle"})
    for name in used:
        if name not in icons:
            problems.append(f"src/icons: {name}.svg is missing")
    wjs = wjs.replace("/*ICONS*/{}", json.dumps({n: icons.get(n, "") for n in used}, ensure_ascii=False)).replace("/*CSS*/", (tokens + check_text(W / "week.css").strip()).replace("\\", "\\\\").replace("`", "\\`"))
    week = (
        f"<!-- First week: a rehearsal for the people who will work with {app_name} on this site. It only reads, it never changes anything.\n"
        "     Made with Dojo, https://github.com/MauliMogal/dojo (MIT). Not an official Frappe product. -->\n"
        "<script>\n{\nconst PLAN=/*PLAN*/{}/*END*/;\n" + wjs + "\n}\n</script>\n"
    )
    if re.search(r"\{[{%#]|<!-- jinja", week):  # Frappe would read the page as a template
        i = re.search(r"\{[{%#]|<!-- jinja", week).start()
        problems.append(f"{file}.html: has two curly brackets in a row: " + week[max(0, i - 40):i + 40])
    if re.search(r"method:|POST|PUT|DELETE|XMLHttpRequest|frappe\.call|\.save\(|\.submit\(", wjs):
        problems.append(f"{file}.html: it must only read. Found a call that could write")
    hosts = set(re.findall(r"https?://([\w.-]+)", week)) - {"github.com", "wa.me"}
    if hosts:
        problems.append(f"{file}.html: it must not call another site. Found " + ", ".join(sorted(hosts)))
    # every text that the code asks for must exist, and the other way round
    words = {k: v for f in texts for k, v in WORD.findall(f.read_text(encoding="utf-8"))}
    if len(words) < 150:
        problems.append(f"src/week/{kit}/1-words.js: only {len(words)} texts found")
    asked = set(re.findall(r"\b(?:w|lab|own)\('(\w+)'(?=[,)])", wjs))
    for k in sorted(asked - set(words)):
        problems.append(f"src/week/{kit}: the text {k} is missing")
    (APP / "data" / f"{file}.html").write_text(week, encoding="utf-8")
    (DIST / f"{file}.html").write_text(week, encoding="utf-8")
    (APP / "data" / f"{file}-demo.js").write_text(check_text(W / kit / "demo.js").strip() + "\n" + check_text(W / "demo.js"), encoding="utf-8")
    (APP / "data" / f"{file}.json").write_text(json.dumps({"words": words}, ensure_ascii=False, indent=0), encoding="utf-8")
    for name in (f"{file}.html", f"{file}-demo.js", f"{file}.json"):
        data["data/" + name] = (APP / "data" / name).read_text(encoding="utf-8")

# 4. One-file app: serve data/*.md from inside the page
shim = (
    "<script>/* built by scripts/build.py: data files inside the page */\n"
    "(function(){const D=" + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";"
    "if(!window.claude)window.claude={use:()=>Promise.resolve(null)};"  # opened as a plain file: no database, no coach, still a full course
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
    import base64  # the one-file app carries the icon, the picture of First week and the font inside it
    b64 = lambda name: base64.b64encode((APP / name).read_bytes()).decode()
    out = out.replace("dojo.jpg", "data:image/jpeg;base64," + b64("dojo.jpg"))
    out = out.replace("week.webp", "data:image/webp;base64," + b64("week.webp"))
    out = out.replace("url(inter.woff2)", "url(data:font/woff2;base64," + b64("inter.woff2") + ")")
    DIST.mkdir(exist_ok=True)
    (DIST / "dojo-app.html").write_text(out, encoding="utf-8")

# 5. Skill package (folder "dojo" at the top of the zip)
for p in SKILL.rglob("*.md"):
    check_text(p)
zpath = DIST / "dojo.skill"
for z in (zpath, DIST / "dojo-skill.zip"):
    make_zip(z, [(p.relative_to(SKILL.parent).as_posix(), p.read_bytes()) for p in SKILL.rglob("*") if p.is_file()])

# 5b. A page for everyone who browses the folders on GitHub
where = {c["id"]: next(iter(sorted((COURSE / "cases").glob(c["id"] + "-*"))), None) for c in course["cases"]}
lines = ["# The clients", "", f"{len(clients)} made-up clients and {len(course['cases']) - len(clients)} gradings. Each has a folder of its own. `scripts/build.py` writes this page.", "",
         "| In a folder | What it is |", "|---|---|", "| `...client-pack.md` | What you get as the implementer. **Read this** |", "| `...coach-notes.md` | The hidden facts and the answers. Sensei reads them. **Don't read them if you want to practise** |",
         "| `files/` | What the client sends. **They are messy on purpose:** a title above the table, empty rows, doubles, wrong numbers. Finding that is part of the job |", "| `...build.py` | Makes the files and works out every expected number. It holds answers too |", ""]
for b in course["belts"]:
    lines += [f"## {b['id']} Belt: {b['title']}", "", "| Client | App | You learn | Type | Hours |", "|---|---|---|---|---|"]
    lines += [f"| [{c['id']} {c['name']}{', ' + c['about'] if c['about'] else ''}]({where[c['id']].name}) | {c['app']} | {c['teaches']} | {c['type']} | {c['hours']} |" for c in course["cases"] if c["belt"] == b["id"] and where[c["id"]]]
    lines.append("")
(COURSE / "cases" / "README.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
lines = ["<details>", f"<summary><b>All {len(clients)} cases and {len(course['cases']) - len(clients)} gradings</b></summary>", ""]
for b in course["belts"]:
    lines += [f"**{b['id']} Belt**", "", "| Case | App | You learn | Type | Hours |", "|---|---|---|---|---|"]
    lines += [f"| [{c['id']} {c['name']}{', ' + c['about'] if c['about'] else ''}](course/cases/{where[c['id']].name}) | {c['app']} | {c['teaches']} | {c['type']} | {c['hours']} |" for c in course["cases"] if c["belt"] == b["id"] and where[c["id"]]]
    lines.append("")
readme = (ROOT / "README.md").read_text(encoding="utf-8")
readme = re.sub(r"(<!-- clients: [^>]*-->\n).*?(<!-- /clients -->)", lambda m: m[1] + "\n".join([*lines, "</details>", ""]) + m[2], readme, flags=re.S)
readme = re.sub(r"\b\d+ cases and \d+ gradings\b", f"{len(clients)} cases and {len(course['cases']) - len(clients)} gradings", readme)
(ROOT / "README.md").write_text(readme, encoding="utf-8")
(DIST / "README.md").write_text("""# Ready files

`scripts/build.py` makes everything in this folder. To get a file, open it and press the download button (**Download raw file**).

| File | What it is |
|---|---|
| `dojo-app.html` | The whole app in one file. Give it to Claude, see [SETUP.md](../SETUP.md). It is too big for GitHub to show, so download it |
| `first-week.html` | The page for a customer's practice site, see [the guide](../docs/first-week.md) |
| `dojo.skill`, `dojo-skill.zip` | The skill for a normal Claude chat. Both hold the same |
| `files/` | One zip with all files of a client |
""", encoding="utf-8")

# 6. Content checks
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

sys.path.insert(0, str(ROOT / "scripts"))
from check_repo import check  # noqa: E402

problems += check(ROOT)  # tables that don't show, dead links, broken files

built = [c["id"] for c in course["cases"] if c["built"]]
print(f"nodes {len(nodes)}, tickets {len(cases)}, clients {len(course['cases'])}, built {len(built)}: {', '.join(built)}")
print(f"hypercare katas {len(course['hypercare'])}, quick looks {len(course['quick'])}, randori cards {len(course['randori'])}")
print(f"wrote app/data/*.md, {(DIST / 'dojo-app.html').relative_to(ROOT)}, {zpath.relative_to(ROOT)}")
if problems:
    print("\nPROBLEMS:")
    for p in problems:
        print(" -", p)
    sys.exit(1)
print("all checks passed")
