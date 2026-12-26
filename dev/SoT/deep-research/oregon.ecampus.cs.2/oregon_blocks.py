"""Downloads the Ecampus detail page of the Oregon State courses of a list and writes lot blocks.

For each course of the course table (chapter keys, code, and the word syllabus when the lot gathers
its syllabus and books; tab separated), it takes the address of its detail page from the copy of the
Ecampus list of the subject, requests the page once, saves it in the copies folder with its line in
index.tsv and its plain text, and writes its bullet of _chapters/<chapter>.courses.OSU.md citing
that page. For a course marked syllabus it also writes what the page prints in fixed places
(_chapters/<chapter>.syllabus.OSU.md) and, from the first bookstore list the page links, its books
(_chapters/<chapter>.bibliography.OSU.md). A URL already in index.tsv is not requested again.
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

ROUTE = "Nondegree enrollment in Ecampus courses"
BASE = "https://ecampus.oregonstate.edu/soc/ecatalog/"
LIST = BASE + "ecourselist.htm?subject=CS"
STORE = r'href="(https://osubeaverstore\.verbacompare\.com/comparison\?id=[^"]+)"'
PREFIX = "OSU2026"
# The sentences of the class notes that the book files under a class of its own.
NOTES = {"Sections and laboratories": "Students in this section may be required to interact with teachers, teaching assistants, and students in other concurrent sections of this same course.",
         "Examinations": "Online proctored exams are required."}
CLASSES = ["Prerequisites", "Sections and laboratories", "Examinations", "Syllabus access"]
# What the bookstore prints for a section whose list of materials has not arrived, and its note that only names the campus.
AWAITED = "Currently Awaiting Course Materials Requisition"
CAMPUS = "ECAMPUS"
PAUSE = 2


def _savePage(url, stem, Index):
    """Returns the HTTP status of `url` and the name of its copy, requesting it only if index.tsv lacks it."""
    if url not in Index:
        FILE = COPIES / "raw" / f"{stem}.html"
        time.sleep(PAUSE)
        OUT = subprocess.run(["curl", "-sS", "-L", "--max-time", "60", "-o", str(FILE), "-w", "%{http_code}\t%{url_effective}", url],
                             capture_output=True, text=True, check=True).stdout
        DATA = FILE.read_bytes()
        s = "\t".join([datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), url, OUT, f"raw/{FILE.name}", str(len(DATA)), hashlib.sha256(DATA).hexdigest()])
        with open(COPIES / "index.tsv", "a", encoding="utf-8") as stream:
            stream.write(s + "\n")
        Index[url] = (OUT.split("\t")[0], stem)
    return Index[url]


def _plainText(stem, tail=""):
    """Returns the text of the saved page `stem` on one line, writing its copy with `tail` added when it is missing."""
    FILE = COPIES / "text" / f"{stem}.txt"
    if not FILE.exists():
        OUT = subprocess.run(["pandoc", "--sandbox", "-f", "html", "-t", "plain", "--wrap=none", str(COPIES / "raw" / f"{stem}.html")],
                             capture_output=True, text=True, check=True).stdout
        FILE.write_text(OUT + tail, encoding="utf-8")
    return " ".join(FILE.read_text(encoding="utf-8").split())


def _cellText(s):
    """Returns the text of the HTML fragment `s` on one line."""
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", s)).split())


def _readCourse(stem):
    """Returns what the saved detail page `stem` prints: its head, its description and its sections."""
    page = (COPIES / "raw" / f"{stem}.html").read_text(encoding="utf-8")
    Head = re.search(r'<h2>(.*?) &ndash; (.*?) \(([\d-]+)\)(?:\s*<i[^>]*></i>)*\s*</h2>\s*<p>(.*?)(?:<span class="socdisclaimer">|</p>)', page, flags=re.S)
    OUT = {"code": _cellText(Head.group(1)), "title": _cellText(Head.group(2)), "credits": Head.group(3), "description": _cellText(Head.group(4)),
           "page": _cellText(re.search(r"<title>(.*?)</title>", page, flags=re.S).group(1)), "sections": []}
    Table = re.search(r'<table class="coursedetail">(.*?)</table>', page, flags=re.S).group(1)
    for row in re.split(r"<tr\b", Table)[2:]:
        Cells = re.findall(r"<td[^>]*>(.*?)</td>", row, flags=re.S)
        if "rowspan" in row:
            OUT["sections"].append({"term": _cellText(Cells[0]), "number": _cellText(Cells[2]), "credits": _cellText(Cells[3]), "type": _cellText(Cells[6]),
                                    "status": _cellText(Cells[7].rsplit("&nbsp;", 1)[-1]), "notes": "", "store": "", "link": "", **dict.fromkeys(CLASSES, "")})
            continue
        Section = OUT["sections"][-1]
        text = _cellText(Cells[0])
        if text.startswith("Registration Restrictions"):
            Section["Prerequisites"] = next((x for x in map(_cellText, re.split(r"<br\s*/?>", Cells[0])) if x.startswith("Enforced Prereqs:")), "")
        elif text.startswith("Class Notes:"):
            Section["notes"] = text
            for label, sentence in NOTES.items():
                if sentence in text:
                    Section[label] = sentence
        elif text.startswith("Syllabus:"):
            Section["Syllabus access"] = text
            Section["link"] = next(iter(re.findall(r'href="([^"]+)"', Cells[0])), "")
        Section["store"] = Section["store"] or next(iter(re.findall(STORE, row)), "")
    return OUT


def _readBooks(stem):
    """Returns the sections that the script of the saved bookstore page `stem` carries, and the title of the page."""
    page = (COPIES / "raw" / f"{stem}.html").read_text(encoding="utf-8")
    OUT = json.loads(re.search(r"Collections\.Sections\((\[.*?\])\);\s*var view", page, flags=re.S).group(1))
    for Section in OUT:
        for label in ("notes", "no_books_text"):
            Section[label] = _cellText(Section[label] or "")
        for Book in Section["books"]:
            Book["citation"] = _cellText(Book["citation"])
    return OUT, _cellText(re.search(r"<title>(.*?)</title>", page, flags=re.S).group(1))


def _nextSuffix(s):
    """Returns the key suffix that follows `s` in the series a, ..., z, aa, ab, ..."""
    n = sum((ord(x) - 96) * 26 ** k for k, x in enumerate(reversed(s))) + 1
    OUT = ""
    while n:
        n, r = divmod(n - 1, 26)
        OUT = chr(97 + r) + OUT
    return OUT


def _citeKey(url, title, author, Keys, Added):
    """Returns the citation key of `url`, adding its entry to `Added` when the bibliography lacks it."""
    if url not in Keys:
        s = max((x.removeprefix(PREFIX) for x in Keys.values()), key=lambda s: (len(s), s))
        Keys[url] = PREFIX + _nextSuffix(s)
        Added.append("@online{%s,\n  author  = {{%s}},\n  title   = {{%s}},\n  url     = {%s},\n  urldate = {%s}\n}" % (
            Keys[url], author, title, url, datetime.now(timezone.utc).strftime("%Y-%m-%d")))
    return Keys[url]


def _quote(label, Terms, text, key, Flat, Pending, head, url):
    """Returns the bullet that quotes `text` from the page of `key`, or nothing, with a pending line, when it cannot be quoted."""
    s = "holds a straight quote" if '"' in text else "is not in the text copy as it is" if text not in Flat else ""
    if s:
        Pending.append(f"- {head} — {label} ({', '.join(Terms)}) — the text {s} and was left out — {url}")
        return []
    return [f'- {label} ({", ".join(Terms)}): "{text}" [@{key}]']


(COPIES / "text").mkdir(exist_ok=True)
Index = {}
for s in (COPIES / "index.tsv").read_text(encoding="utf-8").splitlines():
    AUX = s.split("\t")
    Index[AUX[1]] = (AUX[2], Path(AUX[4]).stem)
Keys = {url: key for key, url in re.findall(r"^@\w+\{(\w+),.*?^\s*url\s*=\s*\{(.*?)\}", (ROOT / "bib" / "OSU.bib").read_text(encoding="utf-8"), flags=re.M | re.S)}
page = (COPIES / "raw" / f"{Index[LIST][1]}.html").read_text(encoding="utf-8")
Links = {"CS " + n: BASE + href for href, n in re.findall(r'href="(ecoursedetail\.htm\?subject=CS&coursenumber=(\w+)&termcode=all)"', page)}

Blocks, Pending, Added, Requested, Loose = {}, [], [], [], []
for s in COURSES.read_text(encoding="utf-8").splitlines():
    stems, Code, mark = s.split("\t")
    Url = Links[Code]
    Status, stem = _savePage(Url, "cs" + Code.split()[1] + ".detail", Index)
    Requested.append(f"{Code}\tdetail\t{Url}\t{Status}")
    if Status != "200":
        Pending.append(f"- {Code} — detail page — not read (HTTP {Status}) — {Url}")
        continue
    DATA = _readCourse(stem)
    if DATA["code"] != Code:
        raise SystemExit(f"{stem}: the page shows another course ({DATA['code']})")
    Head = f"{Code} {DATA['title']}"
    Flat = _plainText(stem)
    Key = _citeKey(Url, DATA["page"], "Oregon State University", Keys, Added)
    Sections = [x for x in DATA["sections"] if x["type"] == "Online" and x["status"] != "Cancelled"]
    Pending += [f"- {Head} — section {x['number']} of {x['term']} — left out: {x['type']}, {x['status']} — {Url}" for x in DATA["sections"] if x not in Sections]
    if not Sections:
        Pending.append(f"- {Head} — online section — not offered in the terms the page lists — {Url}")
        continue

    Terms = {}
    for x in Sections:
        Terms.setdefault(x["term"], []).append(x)
    if len(Sections) == 1:
        x = Sections[0]
        Offer = x["term"] if x["credits"] == DATA["credits"] else f"{x['term']} ({x['credits']} credits)"
    elif any(x["credits"] != DATA["credits"] for x in Sections):
        raise SystemExit(f"{stem}: several sections with credits other than those of the course")
    else:
        AUX = []
        for term, x in Terms.items():
            Numbers = [v["number"] for v in x]
            n = int(Numbers[0])
            if len(Numbers) == 1:
                AUX.append(f"{term} (section {Numbers[0]})")
            elif len(Numbers) > 2 and [int(v) for v in Numbers] == list(range(n, n + len(Numbers))):
                AUX.append(f"{term} (sections {Numbers[0]} to {Numbers[-1]})")
            else:
                AUX.append(f"{term} (sections {', '.join(Numbers)})")
        Offer = ", ".join(AUX)
    Bullet = f"- {Head}, {DATA['credits']} credits, Online, {Offer} [@{Key}]"

    Block, Books = [], []
    if mark:
        Block += _quote("Description", list(Terms), DATA["description"], Key, Flat, Pending, Head, Url)
        for label in CLASSES:
            Facts = {}
            for x in Sections:
                if x[label]:
                    Facts.setdefault(x[label], []).append(x["term"])
            for text, AUX in Facts.items():
                Block += _quote(label, list(dict.fromkeys(AUX)), text, Key, Flat, Pending, Head, Url)
        for x in Sections:
            text = x["notes"].removeprefix("Class Notes:")
            for sentence in NOTES.values():
                text = text.replace(sentence, "")
            text = text.replace("[ Textbooks]", "").strip()
            if text:
                Loose.append(f"{Code}\t{x['term']} {x['number']}\t{text}")
            if x["link"]:
                Pending.append(f"- {Head} — syllabus linked from the page ({x['term']}) — not read — {x['link']}")
        if any(x["Syllabus access"] for x in Sections):
            Pending.append(f"- {Head} — syllabus: objectives, meetings, grading and topics ({', '.join(Terms)}) — registered students only — {Url}")

        Store = next((x for x in Sections if x["store"]), None)
        if Store is None:
            Pending.append(f"- {Head} — books — not printed in the pages read — {Url}")
        else:
            Status, stem = _savePage(Store["store"], "cs" + Code.split()[1] + ".bookstore", Index)
            Requested.append(f"{Code}\tbookstore\t{Store['store']}\t{Status}")
            if Status != "200":
                Pending.append(f"- {Head} — books ({Store['term']}) — not read (HTTP {Status}) — {Store['store']}")
            else:
                DATA, title = _readBooks(stem)
                AUX = ["", "[Data embedded in the page script: Verba.Compare.Collections.Sections]"]
                Listed = []
                for x in DATA:
                    AUX += [f"Section: {x['title']} {x['name']}", f"Section id: {x['id']}"]
                    if x["notes"]:
                        AUX.append(f"Section notes: {x['notes']}")
                        if x["notes"] != CAMPUS:
                            Listed.append(("Listed", x["notes"]))
                    if x["no_books_text"]:
                        AUX.append(f"Text without books: {x['no_books_text']}")
                        if not x["books"] and x["no_books_text"] != AWAITED:
                            Listed.append(("Listed", x["no_books_text"]))
                    for Book in x["books"]:
                        AUX.append(f"{Book['required']}: {Book['citation']}")
                        Listed.append((Book["required"], Book["citation"]))
                Flat = _plainText(stem, "\n".join(AUX) + "\n")
                if Listed:
                    Key = _citeKey(Store["store"], title, "OSU Beaver Store", Keys, Added)
                    for label, text in sorted(Listed, key=lambda x: x[0] == "Listed"):
                        Books += _quote(label, [Store["term"]], text, Key, Flat, Pending, Head, Store["store"])
                else:
                    Pending.append(f"- {Head} — books ({Store['term']}) — not printed in the pages read: the bookstore lists no materials yet — {Store['store']}")

    for stem in stems.split(","):
        Blocks.setdefault(f"_chapters/{stem}.courses.OSU.md", [f"**{ROUTE}**", ""]).append(Bullet)
        if Block:
            Blocks.setdefault(f"_chapters/{stem}.syllabus.OSU.md", []).extend([f"**{Head}**", ""] + Block + [""])
        if Books:
            Blocks.setdefault(f"_chapters/{stem}.bibliography.OSU.md", []).extend([f"**{Head}**", ""] + Books + [""])

(LOT / "_chapters").mkdir(parents=True, exist_ok=True)
for name, Lines in Blocks.items():
    (LOT / name).write_text("\n".join(Lines).rstrip("\n") + "\n", encoding="utf-8")
(LOT / "references.add.bib").write_text("\n\n".join(Added) + "\n", encoding="utf-8")
(LOT / "PENDING.md").write_text("\n".join(Pending) + "\n", encoding="utf-8")
(LOT / "urls.tsv").write_text("\n".join(Requested) + "\n", encoding="utf-8")
(LOT / "notes.tsv").write_text("\n".join(Loose) + "\n", encoding="utf-8")
print("courses", sum(len(x) - 2 for name, x in Blocks.items() if ".courses." in name), "| files", len(Blocks), "| new keys", len(Added),
      "| pending", len(Pending), "| pages", len(Requested), "| class notes left out", len(Loose))
