"""Downloads the Ecampus detail pages of Oregon State courses and writes lot candidates.

For each course of the list (chapter stems, code; tab separated) it requests the detail
page of the course in the Ecampus schedule and, from the first online section that links
it, the list of the bookstore, saves each response in the route's evidence folder with
its line in index.tsv and its plain text, and writes the candidate blocks in the form of
route.rules.md. One attempt per URL: a URL already in index.tsv is not requested again.
"""
import html
import json
import re
import sys
from pathlib import Path

# The script reads downloaded pages and runs with -I, which leaves its own folder out of
# the import path.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from block import composeCourse  # noqa: E402
from copies import YEAR, bibEntry, fetch, nextSuffix, readCopy, readIndex, readKeys, writeLot  # noqa: E402

ROOT = Path(sys.argv[1])
LOT = ROOT / sys.argv[2]
COPIES = ROOT / sys.argv[3]
COURSES = Path(sys.argv[4])

BASE = "https://ecampus.oregonstate.edu/soc/ecatalog/ecoursedetail.htm?subject=%s&coursenumber=%s&termcode=all"
# The key of the university in params.yml: it names its blocks, its bibliography file
# and, with the year, its citation keys.
UNIV = "OSU"
ROUTE = "Nondegree enrollment in Ecampus courses"
STORE = r'href="(https://osubeaverstore\.verbacompare\.com/comparison\?id=[^"]+)"'
HEAD = r'<h2>(.*?) &ndash; (.*?) \(([\d-]+)\)(?:\s*<i[^>]*></i>)*\s*</h2>\s*<p>(.*?)(?:<span class="socdisclaimer">|</p>)'
# The sentences of the class notes that the book files under a class of its own.
NOTES = {"Sections and laboratories": "Students in this section may be required to interact with teachers, teaching assistants, and students in other concurrent sections of this same course.",
         "Examinations": "Online proctored exams are required."}
RESTRICTIONS = "Registration Restrictions"
# The classes of the syllabus block; any other class is a class of books of the bookstore.
SYLLABUS = ["Description", "Prerequisites", "Syllabus access", *NOTES]
# What the bookstore prints for a section whose list has not arrived, and its note that only names the campus.
AWAITED = "Currently Awaiting Course Materials Requisition"
CAMPUS = "ECAMPUS"
EMBEDDED = "[Data embedded in the page script: Verba.Compare.Collections.Sections]"


def cellText(s):
    """Returns the text of the HTML fragment `s` on one line."""
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", s)).split())


def readCourse(page):
    """Returns what the detail page prints: its head, its description and, for each section, its row and the facts under it; nothing when it shows no course."""
    Head = re.search(HEAD, page, flags=re.S)
    if not Head:
        return {}
    # The schedule marks some titles with a sign before the first word.
    OUT = {"code": cellText(Head.group(1)), "title": cellText(Head.group(2)).lstrip("+*^ "), "credits": Head.group(3), "description": cellText(Head.group(4)),
           "page": cellText(re.search(r"<title>(.*?)</title>", page, flags=re.S).group(1)), "sections": []}
    Table = re.search(r'<table class="coursedetail">(.*?)</table>', page, flags=re.S).group(1)
    for row in re.split(r"<tr\b", Table)[2:]:
        Cells = re.findall(r"<td[^>]*>(.*?)</td>", row, flags=re.S)
        if "rowspan" in row:
            OUT["sections"].append({"term": cellText(Cells[0]), "number": cellText(Cells[2]), "type": cellText(Cells[6]),
                                    "status": cellText(Cells[7].rsplit("&nbsp;", 1)[-1]), "facts": [], "store": ""})
            continue
        Section, text = OUT["sections"][-1], cellText(Cells[0])
        if text.startswith(RESTRICTIONS):
            Section["facts"] += [("Prerequisites", x) for x in map(cellText, re.split(r"<br\s*/?>", Cells[0])) if x and x != RESTRICTIONS]
        elif text.startswith("Class Notes:"):
            Section["facts"] += [(label, x) for label, x in NOTES.items() if x in text]
        elif text.startswith("Syllabus:"):
            Section["facts"].append(("Syllabus access", text))
        Section["store"] = Section["store"] or next(iter(re.findall(STORE, row)), "")
    return OUT


def readBooks(name):
    """Returns the books the script of the saved bookstore page raw/`name` carries, as class and citation, the title of the page and its text with those data added."""
    text, page = readCopy(COPIES, name)
    Listed, Tail = [], ["", EMBEDDED]
    for Section in json.loads(re.search(r"Collections\.Sections\((\[.*?\])\);\s*var view", page, flags=re.S).group(1)):
        notes, empty = cellText(Section["notes"] or ""), cellText(Section["no_books_text"] or "")
        Tail += [f"Section: {Section['title']} {Section['name']}"] + [f"Section notes: {notes}"] * bool(notes) + [f"Text without books: {empty}"] * bool(empty)
        Listed += [("Listed", notes)] * (bool(notes) and notes != CAMPUS) + [("Listed", empty)] * (bool(empty) and not Section["books"] and empty != AWAITED)
        for Book in Section["books"]:
            Tail.append(f"{Book['required']}: {cellText(Book['citation'])}")
            Listed.append((Book["required"], cellText(Book["citation"])))
    if EMBEDDED not in text:
        # The books are data of a script, which the plain text leaves out: the copy gains them, marked as such.
        text += "\n".join(Tail) + "\n"
        (COPIES / "text" / (Path(name).stem + ".txt")).write_text(text, encoding="utf-8")
    return Listed, cellText(re.search(r"<title>(.*?)</title>", page, flags=re.S).group(1)), " ".join(text.split())


def main():
    Index = readIndex(COPIES)
    Keys, suffix = readKeys(ROOT, UNIV)

    def citeKey(url, author, title):
        nonlocal suffix
        if url not in Keys:
            suffix = nextSuffix(suffix)
            Keys[url] = f"{UNIV}{YEAR}{suffix}"
            Added.append(bibEntry(Keys[url], author, title, url, Index[url][2]))
        return Keys[url]

    Blocks, Pending, Added, Requested = {}, [], [], []
    for s in COURSES.read_text(encoding="utf-8").splitlines():
        stems, code = s.split("\t")
        subject, number = code.split()
        url, name = BASE % (subject, number), f"{subject.lower()}{number}.detail.html"
        status, final, _ = fetch(COPIES, Index, url, name)
        Requested.append(f"{code}\tdetail\t{url}\t{status}")
        if status != "200" or final != url:
            Pending.append(f"- {code} — detail page — HTTP {status}, final URL {final} — {url}")
            continue
        text, page = readCopy(COPIES, name)
        Flat = " ".join(text.split())
        DATA = readCourse(page)
        if not DATA:
            Pending.append(f"- {code} — detail page — the schedule of Ecampus shows no course at this address — {url}")
            print(code, "| no course at its address")
            continue
        if DATA["code"] != code:
            raise SystemExit(f"{name}: the page shows another course ({DATA['code']})")
        head = f"{code} {DATA['title']}"
        Sections = [x for x in DATA["sections"] if x["type"] == "Online" and x["status"] != "Cancelled"]
        Pending += [f"- {head} — section {x['number']} of {x['term']} — left out: {x['type']}, {x['status']} — {url}" for x in DATA["sections"] if x not in Sections]
        if not Sections:
            Pending.append(f"- {head} — online section — not offered in the terms the page lists — {url}")
            print(head, "| no online section")
            continue
        key = citeKey(url, "Oregon State University", DATA["page"])
        Terms = list(dict.fromkeys(x["term"] for x in Sections))
        # A fact that every term prints carries no period; one that some print carries its term.
        Printed = {}
        for x in Sections:
            for Fact in x["facts"]:
                Printed.setdefault(Fact, []).append(x["term"])
        Facts = [("Description", "", DATA["description"], key, Flat)]
        Facts += [(label, "", x, key, Flat) for (label, x), Where in Printed.items() if set(Where) == set(Terms)]
        Facts += [(label, term, x, key, Flat) for term in Terms for (label, x), Where in Printed.items() if term in Where and set(Where) != set(Terms)]

        Store = next((x for x in Sections if x["store"]), None)
        if Store is None:
            Pending.append(f"- {head} — books — not printed in the pages read — {url}")
        else:
            stored = f"{subject.lower()}{number}.bookstore.html"
            status = fetch(COPIES, Index, Store["store"], stored)[0]
            Requested.append(f"{code}\tbookstore\t{Store['store']}\t{status}")
            if status != "200":
                Pending.append(f"- {head} — books ({Store['term']}) — HTTP {status} — {Store['store']}")
            else:
                Listed, title, Text = readBooks(stored)
                if Listed:
                    Facts += [(label, "", x, citeKey(Store["store"], "OSU Beaver Store", title), Text) for label, x in sorted(Listed, key=lambda x: x[0] == "Listed")]
                else:
                    Pending.append(f"- {head} — books ({Store['term']}) — the bookstore lists no materials yet — {Store['store']}")
        Kept = []
        for label, period, x, cited, Where in Facts:
            reason = "holds a straight quote" if '"' in x else "is not in the text copy as it is" if x not in Where else ""
            if reason:
                Pending.append(f"- {head} — {label} — the text {reason} and was left out — {url}")
            else:
                Kept.append((label, period, f'"{x}" [@{cited}]'))
        Books = [x for x in Kept if x[0] not in SYLLABUS]
        Parts = {"syllabus": [x for x in Kept if x not in Books], "bibliography": Books}
        print(head, f"| ({DATA['credits']}) |", ", ".join(Terms), "|", {label: sum(x[0] == label for x in Kept) for label in dict.fromkeys(x[0] for x in Kept)}, "|", key)

        for stem in stems.split(","):
            Blocks.setdefault(f"{stem}.courses.{UNIV}.md", [f"**{ROUTE}**", ""]).append(f"- {head} ({DATA['credits']}), Online, {', '.join(Terms)} [@{key}]")
            for section, Part in Parts.items():
                if Part:
                    Lines = Blocks.setdefault(f"{stem}.{section}.{UNIV}.md", [])
                    Lines += ([""] if Lines else []) + composeCourse(head, Part)
        if any(label == "Syllabus access" for label, *_ in Kept):
            Pending.append(f"- {head} — syllabus: objectives, meetings, grading and topics ({', '.join(Terms)}) — registered students only — {url}")

    writeLot(LOT, Blocks, Added, Pending, Requested)
    print("blocks", len(Blocks), "| new keys", len(Added), "| pending", len(Pending), "| requests", len(Requested))


main()
