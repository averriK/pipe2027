"""Downloads the course pages of the UCLA Extension computer science courses of a list and writes lot blocks.

It follows the pages of the computer science list of UCLA Extension, saving each one in the copies
folder with its line in index.tsv, and writes list.tsv in the lot (code, title, address) with every
course the list shows. For each course of the course table (chapter key, code; tab separated; no
key for a course without a chapter) it requests the page that the list links, saves it with its
plain text, and writes, for the courses with a distance section that is not canceled, the blocks of
each chapter in the form of the book (_chapters/<chapter>.<section>.UCLA.md). Courses without a
chapter go to courses.md, syllabus.md and bibliography.md of the lot. A URL already in index.tsv is
not requested again.
"""
import hashlib
import html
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

SITE = "https://www.uclaextension.edu"
AREA = SITE + "/computer-science"
# The route of a course is the series of its number: XL, or X followed by a number.
ROUTES = {" XL ": "UCLA Extension open enrollment in XL courses", " X ": "UCLA Extension open enrollment in X 400 courses"}
PREFIX = "UCLA2026"
DISTANCE = ["Online", "Live Online"]
PAUSE = 2
# Fixed places of a course page: the rich text of each class of the syllabus block.
FIELDS = {
    "Description": r'<div class="course-about">.*?<div class="field__item">(.*?)</div>\s*</div>',
    "Prerequisites": r'field--name-field-base-prerequisites[^>]*>\s*<div class="field__item">(.*?)</div>',
    "Objectives": r'What you (?:can|will) learn\.?\s*</div>\s*</div>\s*</h2>\s*<div class="field field--name-field-list-item-text[^>]*>'
                  r"\s*<div class='field__items'>(.*?</div>)\s*</div>\s*</div>",
}
SECTION = {
    "status": r'field--name-field-section-availability.*?field__item">(.*?)</div>',
    "format": r'<div class="format-type">\s*<span>(.*?)</span>',
    "dates": r'field--name-field-date-range.*?field__item">(.*?)</div>',
    "meetings": r"<div class='day-time-text'>\s*<span>(.*?)</span>",
}
MATERIAL = r'<div class="material-main">(.*?)</div>\s*<div class="material-copyright">(.*?)</div>\s*</div>'
PROGRAM = r'<article about="[^"]+" class="node node--type-certificate[^"]*">.*?<span class="field field--name-title[^>]*>(.*?)</span>'
OPTIONAL = "(Optional) "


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


def _plainText(stem, page):
    """Returns the plain text of the saved page `stem` on one line, writing its text copy when it is missing."""
    FILE = COPIES / "text" / f"{stem}.txt"
    if not FILE.exists():
        # The plain writer prints bold in capitals and italics between underscores: without those tags the copy keeps the words of the page.
        subprocess.run(["pandoc", "--sandbox", "-f", "html", "-t", "plain", "--wrap=none", "-o", str(FILE)],
                       input=re.sub(r"</?(?:strong|b|em|i)\b[^>]*>", "", page), text=True, check=True)
    return " ".join(FILE.read_text(encoding="utf-8").split())


def _cellText(s):
    """Returns the text of the HTML fragment `s` on one line."""
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<br\s*/?>", " ", s))).split())


def _textBlocks(s):
    """Returns the text of each paragraph, list item or field item of the HTML fragment `s`, or of all of it when those leave text out."""
    LIST = [_cellText(x) for x in re.findall(r"<(?:p|li|h\d|div)\b[^>]*>(.*?)</(?:p|li|h\d|div)>", s, flags=re.S)]
    if "".join(LIST).replace(" ", "") != _cellText(s).replace(" ", ""):
        LIST = [_cellText(s)]
    return [x for x in LIST if x]


def _readCourse(page):
    """Returns what the course page `page` prints in its fixed places: title, text of each class, programs and sections."""
    OUT = {"title": _cellText(re.search(r"<h1[^>]*>(.*?)</h1>", page, flags=re.S).group(1)), "sections": []}
    for name, pattern in FIELDS.items():
        AUX = re.search(pattern, page, flags=re.S | re.I)
        OUT[name] = _textBlocks(AUX.group(1)) if AUX else []
    OUT["Counts toward"] = [_cellText(x) for x in re.findall(PROGRAM, page.partition('course-programs">')[2], flags=re.S)]
    for AUX in page.split('<div class="quarter">')[1:]:
        Term = _cellText(re.search(r"<h2>(.*?) Schedule</h2>", AUX, flags=re.S).group(1))
        for s in re.split(r'<div id="section-\d+"', AUX)[1:]:
            Section = {name: _cellText(re.search(pattern, s, flags=re.S).group(1)) for name, pattern in SECTION.items()}
            Section["materials"] = [_cellText(f"{x} {y}") for x, y in re.findall(MATERIAL, s, flags=re.S)]
            OUT["sections"].append({"term": Term, **Section})
    return OUT


def _nextSuffix(s):
    """Returns the key suffix that follows `s` in the series a, ..., z, aa, ab, ..."""
    n = sum((ord(x) - 96) * 26 ** k for k, x in enumerate(reversed(s))) + 1
    OUT = ""
    while n:
        n, r = divmod(n - 1, 26)
        OUT = chr(97 + r) + OUT
    return OUT


def _facts(Pairs):
    """Returns the terms of each text of `Pairs` (term, text), in the order the texts first appear."""
    OUT = {}
    for term, text in Pairs:
        if term not in OUT.setdefault(text, []):
            OUT[text].append(term)
    return OUT


(COPIES / "text").mkdir(exist_ok=True)
Index = {}
for s in (COPIES / "index.tsv").read_text(encoding="utf-8").splitlines():
    AUX = s.split("\t")
    Index[AUX[1]] = (AUX[2], Path(AUX[4]).stem)
Entries = re.findall(r"^@\w+\{(\w+),.*?^\s*url\s*=\s*\{(.*?)\}", (ROOT / "bib" / "UCLA.bib").read_text(encoding="utf-8"), flags=re.M | re.S)
Keys = {url: key for key, url in Entries}
Chapters = {}
for s in COURSES.read_text(encoding="utf-8").splitlines():
    Stem, Code = s.split("\t")
    Chapters[Code] = Stem

Listed, Requested, Url, n = {}, [], AREA, 0
while Url:
    Status, Stem = _savePage(Url, f"area.computer-science.{n}", Index)
    Requested.append(f"list\tlist\t{Url}\t{Status}")
    if Status != "200":
        raise SystemExit(f"the list page {Url} answered {Status}")
    page = (COPIES / "raw" / f"{Stem}.html").read_text(encoding="utf-8")
    for path, code, title in re.findall(r'<article about="([^"]+)" class="node node--type-course[^"]*">\s*<div class="node__header">(.*?)</div>.*?<span class="field field--name-title[^>]*>(.*?)</span>', page, flags=re.S):
        Listed[_cellText(code)] = (_cellText(title), SITE + path)
    AUX = re.search(r'href="(\?page=\d+)"[^>]*rel="next"', page)
    Url, n = (AREA + AUX.group(1), n + 1) if AUX else ("", n)

Bullets, Blocks, Pending, Added, Notes = {}, {}, [], [], []
for Code, Stem in Chapters.items():
    Url = Listed[Code][1]
    Status, Copy = _savePage(Url, "course." + Url.rsplit("/", 1)[1], Index)
    Requested.append(f"{Code}\tcourse\t{Url}\t{Status}")
    if Status != "200":
        Pending.append(f"- {Code} {Listed[Code][0]} — course page — not read (HTTP {Status}) — {Url}")
        continue
    page = (COPIES / "raw" / f"{Copy}.html").read_text(encoding="utf-8")
    Flat = _plainText(Copy, page)
    if Code not in Flat:
        raise SystemExit(f"{Copy}: the page does not name {Code}")
    DATA = _readCourse(page)
    Head = f"{Code} {DATA['title']}"
    Sections = [x for x in DATA["sections"] if x["format"] in DISTANCE and x["status"] != "Canceled"]
    Pending += [f"- {Head} — section of {x['term']} — left out: {x['format']}, {x['status']} — {Url}" for x in DATA["sections"] if x not in Sections]
    if not Sections:
        Pending.append(f"- {Head} — distance section — not offered in the terms the page lists — {Url}")
        continue
    if Url not in Keys:
        s = max((x.removeprefix(PREFIX) for x in Keys.values()), key=lambda s: (len(s), s))
        Keys[Url] = PREFIX + _nextSuffix(s)
        Added.append("@online{%s,\n  author  = {{University of California, Los Angeles}},\n  title   = {{%s}},\n  url     = {%s},\n  urldate = {%s}\n}" % (
            Keys[Url], _cellText(re.search(r"<title>(.*?)</title>", page, flags=re.S).group(1)), Url, datetime.now(timezone.utc).strftime("%Y-%m-%d")))
    Key = Keys[Url]
    Terms = list(dict.fromkeys(x["term"] for x in Sections))
    Formats = _facts((x["term"], x["format"]) for x in Sections)
    if len(Formats) == 1:
        Offer = f"{Sections[0]['format']}, {', '.join(Terms)}"
    else:
        Offer = ", ".join(f"{text} ({', '.join(AUX)})" for text, AUX in Formats.items())
    Units = _cellText(re.search(r'course-info__credits">.*?<div class="field__item">(.*?)</div>', page, flags=re.S).group(1))
    Bullet = f"- {Head}, {Units} units, {Offer} [@{Key}]"

    Materials = [(x["term"], s) for x in Sections for s in x["materials"]]
    Notes += [f"{Code}\t{', '.join(AUX)}\t{text}" for text, AUX in _facts(x for x in Materials if "ISBN" not in x[1]).items()]
    Books = {"Optional": [], "Listed": []}
    for term, text in Materials:
        if "ISBN" in text:
            Books["Optional" if text.startswith(OPTIONAL) else "Listed"].append((term, text.removeprefix(OPTIONAL)))
    Facts = [(name, text, Terms) for name in ("Description", "Prerequisites") for text in DATA[name]]
    Facts += [("Meetings", text, AUX) for text, AUX in _facts((x["term"], x[name]) for x in Sections for name in ("dates", "meetings")).items()]
    Facts += [(name, text, Terms) for name in ("Counts toward", "Objectives") for text in DATA[name]]
    Facts += [(label, text, AUX) for label, Pairs in Books.items() for text, AUX in _facts(Pairs).items()]
    Lines = {"syllabus": [], "bibliography": []}
    for label, text, AUX in Facts:
        s = "holds a straight quote" if '"' in text else "is not in the text copy as it is" if text not in Flat else ""
        if s:
            Pending.append(f"- {Head} — {label} ({', '.join(AUX)}) — the text {s} and was left out — {Url}")
            continue
        Lines["bibliography" if label in Books else "syllabus"].append(f'- {label} ({", ".join(AUX)}): "{text}" [@{Key}]')
    Pending.append(f"- {Head} — syllabus: grading, workload and topics ({', '.join(Terms)}) — not printed in the pages read — {Url}")
    if not Lines["bibliography"]:
        Pending.append(f"- {Head} — books ({', '.join(Terms)}) — not printed in the pages read — {Url}")

    Route = next(text for s, text in ROUTES.items() if s in Code)
    FILES = {x: f"_chapters/{Stem}.{x}.UCLA.md" if Stem else f"{x}.md" for x in ("courses", "syllabus", "bibliography")}
    Bullets.setdefault(FILES["courses"], {}).setdefault(Route, []).append(Bullet)
    for name, LIST in Lines.items():
        if LIST:
            Blocks.setdefault(FILES[name], []).extend([f"**{Head}**", ""] + LIST + [""])

(LOT / "_chapters").mkdir(parents=True, exist_ok=True)
for name, AUX in Bullets.items():
    Blocks[name] = [s for Route in ROUTES.values() if Route in AUX for s in [f"**{Route}**", ""] + AUX[Route] + [""]]
for name, LIST in Blocks.items():
    (LOT / name).write_text("\n".join(LIST).rstrip("\n") + "\n", encoding="utf-8")
(LOT / "list.tsv").write_text("".join(f"{code}\t{title}\t{url}\n" for code, (title, url) in Listed.items()), encoding="utf-8")
(LOT / "references.add.bib").write_text("\n\n".join(Added) + "\n", encoding="utf-8")
(LOT / "PENDING.md").write_text("\n".join(Pending) + "\n", encoding="utf-8")
(LOT / "urls.tsv").write_text("\n".join(Requested) + "\n", encoding="utf-8")
(LOT / "notes.tsv").write_text("\n".join(Notes) + "\n", encoding="utf-8")
print("listed", len(Listed), "| courses", sum(len(x) for AUX in Bullets.values() for x in AUX.values()), "| files", len(Blocks), "| new keys", len(Added),
      "| pending", len(Pending), "| pages", len(Requested), "| requirements left out", len(Notes))
