"""Downloads the section pages of the Harvard Extension courses of a list and writes lot blocks.

For each section in the copies of the course browser's list (raw/api.courses.*.json) whose course
code is in the course table (chapter keys, code; tab separated; no key for a course without a
chapter), it requests the section page once, saves the response in the copies folder with its line
in index.tsv and its plain text, and writes, for the distance sections with credit, the blocks of
each chapter in the form of the book (_chapters/<chapter>.<section>.Harvard.md). Courses without a
chapter go to courses.md and syllabus.md of the lot. A URL already in index.tsv is not requested
again.
"""
import hashlib
import html
import json
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(sys.argv[1])
LOT = Path(sys.argv[2])
COPIES = Path(sys.argv[3])
COURSES = Path(sys.argv[4])

ROUTE = "Harvard Extension School course registration"
LABELS = ["Term", "Part of Term", "Format", "Credit Status", "Section Status", "Meeting Info", "Deadlines",
          "Additional Time Commitments", "Prerequisites", "Notes", "Syllabus"]
BUTTONS = ["View Course Details", "Begin Registration"]
TAIL = " See minimum technology requirements."
AGENT = "catalog-reader (curl)"
PAUSE = 2


def _fetchPage(url, Index):
    """Returns the HTTP status of `url`, requesting it only if index.tsv lacks it."""
    if url in Index:
        return Index[url]
    slug = url.rstrip("/").rsplit("/", 1)[1]
    FILE = COPIES / "raw" / f"coursebrowser.{slug}.html"
    time.sleep(PAUSE)
    OUT = subprocess.run(["curl", "-sS", "-L", "--max-time", "60", "-A", AGENT, "-o", str(FILE), "-w", "%{http_code}\t%{url_effective}", url],
                         capture_output=True, text=True, check=True).stdout
    DATA = FILE.read_bytes()
    s = "\t".join([datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), url, OUT, f"raw/{FILE.name}", str(len(DATA)), hashlib.sha256(DATA).hexdigest()])
    with open(COPIES / "index.tsv", "a", encoding="utf-8") as stream:
        stream.write(s + "\n")
    Index[url] = OUT.split("\t")[0]
    if Index[url] == "200":
        subprocess.run(["pandoc", "--sandbox", "-f", "html", "-t", "plain", "--wrap=none", str(FILE), "-o", str(COPIES / "text" / f"coursebrowser.{slug}.txt")], check=True)
    return Index[url]


def _readSection(url):
    """Returns what the saved page of `url` prints for the section it shows."""
    slug = url.rstrip("/").rsplit("/", 1)[1]
    text = (COPIES / "text" / f"coursebrowser.{slug}.txt").read_text(encoding="utf-8")
    Lines = [s.strip() for s in text.split("\n") if s.strip()]
    i = Lines.index("/ Courses")
    if not Lines[i + 5].startswith("CRN "):
        raise SystemExit(f"{slug}: the page does not have the form of a section page")
    OUT = {"title": Lines[i + 2], "code": Lines[i + 3], "crn": Lines[i + 5].removeprefix("CRN "),
           "description": Lines[i + 7] if Lines[i + 6] in BUTTONS else Lines[i + 6],
           "credits": next((s for s in Lines if s.startswith("Credits: ")), "")}
    for label in LABELS:
        value = next((s for s in Lines[Lines.index(label) + 1:] if s != label), "") if label in Lines else ""
        OUT[label] = "" if value in LABELS else value
    OUT["option"] = next((s.removeprefix("Participation Option: ") for s in Lines if s.startswith("Participation Option: ")), "")
    s = next((s for s in Lines if s.startswith(OUT["crn"] + " ")), "")
    OUT["term"] = OUT["Term"] or re.split(r"\s{2,}", s)[-1]
    page = (COPIES / "raw" / f"coursebrowser.{slug}.html").read_text(encoding="utf-8")
    OUT["page"] = html.unescape(re.search(r"<title>(.*?)</title>", page, flags=re.S).group(1)).strip()
    OUT["syllabus"] = next(iter(re.findall(r'href="(https://harvard\.simplesyllabus\.com/[^"]+)"', page)), "")
    if re.search(r"(?i)textbook|isbn|required text", text):
        print("LOOK: the page may print books:", slug, file=sys.stderr)
    return OUT


def _nextSuffix(s):
    """Returns the key suffix that follows `s` in the series a, ..., z, aa, ab, ..."""
    n = sum((ord(x) - 96) * 26 ** k for k, x in enumerate(reversed(s))) + 1
    OUT = ""
    while n:
        n, r = divmod(n - 1, 26)
        OUT = chr(97 + r) + OUT
    return OUT


(COPIES / "text").mkdir(exist_ok=True)
Index = {}
for s in (COPIES / "index.tsv").read_text(encoding="utf-8").splitlines():
    AUX = s.split("\t")
    Index[AUX[1]] = AUX[2]
Entries = re.findall(r"^@\w+\{(\w+),.*?^\s*url\s*=\s*\{(.*?)\}", (ROOT / "bib" / "Harvard.bib").read_text(encoding="utf-8"), flags=re.M | re.S)
Keys = {url: key for key, url in Entries}
Suffix = max((key.removeprefix("Harvard2026") for key, _ in Entries), key=lambda s: (len(s), s))
Chapters = {}
for s in COURSES.read_text(encoding="utf-8").splitlines():
    AUX = s.split("\t")
    Chapters[AUX[1]] = AUX[0].split(",")

Sections, Pending, Added, Requested = {}, [], [], []
for FILE in sorted((COPIES / "raw").glob("api.courses.*.json")):
    for AUX in json.loads(FILE.read_text(encoding="utf-8"))["data"]:
        Code = AUX[0]
        if Code not in Chapters:
            continue
        Url = re.search(r'href="([^"]+)"', AUX[1]).group(1)
        Status = _fetchPage(Url, Index)
        Requested.append(f"{Code}\t{Url}\t{Status}")
        if Status != "200":
            Pending.append(f"- {Code} — section page — not read (HTTP {Status}) — {Url}")
            continue
        DATA = _readSection(Url)
        Reasons = [(DATA["code"].lower() != Code.lower(), f"the page shows another course ({DATA['code']})"),
                   (AUX[7] == "Cancelled", "cancelled in the course list"),
                   ("Online" not in DATA["option"], f"participation option: {DATA['option'] or 'not printed'}"),
                   (not DATA["credits"], "credits not printed"),
                   (not re.search(r"Graduate|Undergraduate", DATA["Credit Status"]), f"credit status: {DATA['Credit Status'] or 'not printed'}")]
        s = next((s for OK, s in Reasons if OK), "")
        if s:
            Pending.append(f"- {Code} {DATA['title']} ({DATA['term']}) — left out of the blocks — {s} — {Url}")
            continue
        if Url not in Keys:
            Suffix = _nextSuffix(Suffix)
            Keys[Url] = "Harvard2026" + Suffix
            Added.append("@online{%s,\n  author  = {{Harvard University}},\n  title   = {{%s}},\n  url     = {%s},\n  urldate = {%s}\n}" % (
                Keys[Url], DATA["page"], Url, datetime.now(timezone.utc).strftime("%Y-%m-%d")))
        DATA["key"] = Keys[Url]
        DATA["url"] = Url
        Sections.setdefault(Code, []).append(DATA)

Blocks = {}
for Code, LIST in Sections.items():
    Head = f"{LIST[0]['code']} {LIST[0]['title']}"
    Groups, Facts = {}, {}
    for DATA in LIST:
        Groups.setdefault((DATA["credits"], DATA["Credit Status"]), []).append(DATA)
        for label, value in [("Description", DATA["description"]), ("Prerequisites", DATA["Prerequisites"]), ("Meetings", DATA["Meeting Info"]),
                             ("Meetings", DATA["Notes"].removesuffix(TAIL)), ("Sections and laboratories", DATA["Additional Time Commitments"])]:
            if value:
                Facts.setdefault((label, value), []).append(DATA)
        if DATA["syllabus"]:
            Pending.append(f"- {Head} — syllabus (objectives, examinations, grading, workload, topics), {DATA['term']} — JavaScript page not read — {DATA['syllabus']}")
    Bullets = []
    for (credits, level), AUX in Groups.items():
        s = ", ".join(f"{x['option']} ({x['term']})" for x in AUX) if len(AUX) > 1 else f"{AUX[0]['option']}, {AUX[0]['term']}"
        Bullets.append(f"- {Head}, {credits}, {level}, {s} [{'; '.join('@' + x['key'] for x in AUX)}]")
    Block = [f"**{Head}**", ""]
    for (label, value), AUX in Facts.items():
        if '"' in value:
            Pending.append(f"- {Head} — {label}, {AUX[0]['term']} — the text holds a straight quote and was left out — {AUX[0]['url']}")
            continue
        Block.append(f'- {label} ({", ".join(x["term"] for x in AUX)}): "{value}" [{"; ".join("@" + x["key"] for x in AUX)}]')
    for stem in Chapters[Code]:
        FILES = (f"_chapters/{stem}.courses.Harvard.md", f"_chapters/{stem}.syllabus.Harvard.md") if stem else ("courses.md", "syllabus.md")
        Blocks.setdefault(FILES[0], [f"**{ROUTE}**", ""]).extend(Bullets)
        if len(Block) > 2:
            Blocks.setdefault(FILES[1], []).extend(Block + [""])

(LOT / "_chapters").mkdir(parents=True, exist_ok=True)
for name, Lines in Blocks.items():
    (LOT / name).write_text("\n".join(Lines).rstrip("\n") + "\n", encoding="utf-8")
(LOT / "references.add.bib").write_text("\n\n".join(Added) + "\n", encoding="utf-8")
(LOT / "PENDING.md").write_text("\n".join(Pending) + "\n", encoding="utf-8")
(LOT / "urls.tsv").write_text("\n".join(Requested) + "\n", encoding="utf-8")
print("courses", len(Sections), "| sections", sum(len(x) for x in Sections.values()), "| files", len(Blocks),
      "| new keys", len(Added), "| pending", len(Pending), "| pages", len(Requested))
