"""Downloads the section pages of the Grainger Engineering online catalog of a term and writes lot blocks.

It reads the saved catalog page of the term (its Computer Science table: rubric, CRN, title, part of
term, dates, weeks and the address of each section page) and writes list.tsv in the lot. For each
course of the course table (chapter key, course code, title as the catalog prints it; tab separated;
no key for a course without a chapter) it requests the page of each of its sections, saves it with
its plain text, and writes the blocks of each chapter in the form of the book
(_chapters/<chapter>.<section>.UIUC.md). Courses without a chapter go to courses.md and syllabus.md
of the lot. A URL already in index.tsv is not requested again.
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

SITE = "https://grainger.illinois.edu"
CATALOG = SITE + "/academics/online/courses/catalog/120271"
SUBJECT = "Computer Science"
ROUTE = "Grainger Engineering Online, non-degree registration"
PREFIX = "UIUC2026"
DISTANCE = "ONL"
PAUSE = 2
# A row of the catalog: rubric (code and section), CRN, address and title, part of term, start, end, weeks.
ROW = (r'<td>(\w+ \d+) (\w+)</td>\s*<td>(\d+)</td>\s*<td><a href="([^"]+)">(.*?)</a>'
       r"\s*<td>(.*?)</td>\s*<td>(.*?)</td>\s*<td>(.*?)</td>\s*<td>(.*?)</td>")
ITEM = r'<div class="extCoursesProfileHeading"><h3>(.*?)</h3></div><div class="extCoursesProfileContent">(.*?)</div>'
# Heading of the section page for each class of the syllabus block.
CLASSES = {"Description": "Course Description", "Prerequisites": "Prerequisites"}
ENTRY = "@online{%s,\n  author  = {{University of Illinois Urbana-Champaign}},\n  title   = {{%s}},\n  url     = {%s},\n  urldate = {%s}\n}"


def _savePage(url, stem, Index):
    """Returns the HTTP status of `url`, the name of its copy and its date, requesting it only if index.tsv lacks it."""
    if url not in Index:
        FILE = COPIES / "raw" / f"{stem}.html"
        time.sleep(PAUSE)
        OUT = subprocess.run(["curl", "-sS", "-L", "--max-time", "60", "-o", str(FILE), "-w", "%{http_code}\t%{url_effective}", url],
                             capture_output=True, text=True, check=True).stdout
        DATA = FILE.read_bytes()
        t = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        with open(COPIES / "index.tsv", "a", encoding="utf-8") as stream:
            stream.write("\t".join([t, url, OUT, f"raw/{FILE.name}", str(len(DATA)), hashlib.sha256(DATA).hexdigest()]) + "\n")
        Index[url] = (OUT.split("\t")[0], stem, t[:10])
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


def _nextSuffix(s):
    """Returns the key suffix that follows `s` in the series a, ..., z, aa, ab, ..."""
    n = sum((ord(x) - 96) * 26 ** k for k, x in enumerate(reversed(s))) + 1
    OUT = ""
    while n:
        n, r = divmod(n - 1, 26)
        OUT = chr(97 + r) + OUT
    return OUT


Index = {}
for s in (COPIES / "index.tsv").read_text(encoding="utf-8").splitlines():
    AUX = s.split("\t")
    Index[AUX[1]] = (AUX[2], Path(AUX[4]).stem, AUX[0][:10])
Keys = {url: key for key, url in re.findall(r"^@\w+\{(\w+),.*?^\s*url\s*=\s*\{(.*?)\}", (ROOT / "bib" / "UIUC.bib").read_text(encoding="utf-8"), flags=re.M | re.S)}
Added = []


def _citeKey(url, title):
    """Returns the citation key of `url`, adding its entry with `title` when no entry holds that URL."""
    if url not in Keys:
        Keys[url] = PREFIX + _nextSuffix(max((x.removeprefix(PREFIX) for x in Keys.values()), key=lambda s: (len(s), s)))
        Added.append(ENTRY % (Keys[url], title, url, Index[url][2]))
    return Keys[url]


page = (COPIES / "raw" / f"{Index[CATALOG][1]}.html").read_text(encoding="utf-8")
_plainText(Index[CATALOG][1], page)
Catalog = _citeKey(CATALOG, _cellText(re.search(r"<title>(.*?)</title>", page, flags=re.S).group(1)))
Listed = {}
for code, section, crn, path, title, *Schedule in re.findall(ROW, page.partition(f"<h3>{SUBJECT}</h3>")[2].partition("</table>")[0], flags=re.S):
    Listed.setdefault((code, _cellText(title)), []).append((section, crn, SITE + path, [_cellText(x) for x in Schedule]))

Bullets, Blocks, Pending, Requested = {}, {}, [], []
for s in COURSES.read_text(encoding="utf-8").splitlines():
    Stem, Code, Title = s.split("\t")
    Sections, Facts, Schedules = [], {}, set()
    for section, crn, Url, Schedule in Listed[(Code, Title)]:
        Status, Copy, _ = _savePage(Url, "profile." + Url.rsplit("/", 1)[1], Index)
        Requested.append(f"{Code} {section}\tsection\t{Url}\t{Status}")
        if Status != "200":
            Pending.append(f"- {Code} {Title} — section {section} — not read (HTTP {Status}) — {Url}")
            continue
        page = (COPIES / "raw" / f"{Copy}.html").read_text(encoding="utf-8")
        Flat = _plainText(Copy, page)
        Head, Term = (_cellText(x) for x in re.search(r'<div class="online-course-profile"><h2>(.*?)</h2>\s*<h3>(.*?)</h3>', page, flags=re.S).groups())
        if Head != f"{Code} {section} - {Title}" or f">{crn}</td>" not in page:
            raise SystemExit(f"{Copy}: the page is not section {section} ({crn}) of {Code} {Title}")
        Type = _cellText(re.search(r'<td class="extCoursesTTtype">(.*?)</td>', page, flags=re.S).group(1))
        if Type != DISTANCE:
            Pending.append(f"- {Code} {Title} — section {section} of {Term} — left out: {Type} — {Url}")
            continue
        Key = _citeKey(Url, f"{Head}, {Term}")
        Items = dict(re.findall(ITEM, page, flags=re.S))
        Sections.append((f"section {section} (CRN {crn}, {_cellText(Items['Credit Hours'])})", Key, Url))
        Schedules.add((Term, *Schedule))
        for label, name in CLASSES.items():
            for x in re.findall(r"<(?:p|li)\b[^>]*>(.*?)</(?:p|li)>", Items.get(name, ""), flags=re.S):
                text = _cellText(x)
                if text and '"' not in text and text in Flat:
                    Facts.setdefault((label, text), []).append(Key)
                elif text:
                    Pending.append(f"- {Code} {Title} — {label} ({Term}) — the text holds a straight quote or is not in the text copy as it is — {Url}")
    if not Sections:
        continue
    if len(Schedules) > 1:
        raise SystemExit(f"{Code} {Title}: its sections differ in schedule: {Schedules}")
    (Term, Part, Start, End, Weeks), Url = Schedules.pop(), Sections[0][2]
    Bullet = (f"- {Code} {Title}, {DISTANCE}, {Term}, {Part}, {Start} to {End}, {Weeks} weeks, "
              + ", ".join(x for x, _, _ in Sections) + f" [{'; '.join('@' + key for _, key, _ in Sections)}; @{Catalog}]")
    LIST = [f'- {label} ({Term}): "{text}" [{"; ".join("@" + key for key in AUX)}]' for (label, text), AUX in Facts.items()]
    Pending.append(f"- {Code} {Title} — syllabus: objectives, meeting times, examinations, grading and topics ({Term}) — not printed in the pages read — {Url}")
    Pending.append(f"- {Code} {Title} — books ({Term}) — not printed in the pages read — {Url}")
    FILES = {x: f"_chapters/{Stem}.{x}.UIUC.md" if Stem else f"{x}.md" for x in ("courses", "syllabus")}
    Bullets.setdefault(FILES["courses"], []).append(Bullet)
    if LIST:
        Blocks.setdefault(FILES["syllabus"], []).extend([f"**{Code} {Title}**", ""] + LIST + [""])

(LOT / "_chapters").mkdir(parents=True, exist_ok=True)
for name, LIST in Bullets.items():
    Blocks[name] = [f"**{ROUTE}**", ""] + LIST
for name, LIST in Blocks.items():
    (LOT / name).write_text("\n".join(LIST).rstrip("\n") + "\n", encoding="utf-8")
(LOT / "list.tsv").write_text("".join("\t".join([f"{code} {section}", crn, title, *Schedule, url]) + "\n"
                                      for (code, title), AUX in Listed.items() for section, crn, url, Schedule in AUX), encoding="utf-8")
(LOT / "references.add.bib").write_text("\n\n".join(Added) + "\n", encoding="utf-8")
(LOT / "PENDING.md").write_text("\n".join(Pending) + "\n", encoding="utf-8")
(LOT / "urls.tsv").write_text("\n".join(Requested) + "\n", encoding="utf-8")
print("listed", sum(len(x) for x in Listed.values()), "| courses", sum(len(x) for x in Bullets.values()), "| files", len(Blocks), "| new keys", len(Added),
      "| pending", len(Pending), "| pages", len(Requested))
