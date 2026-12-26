"""Downloads the pages of UCLA Extension courses of one area and writes lot candidates.

It follows the pages of the list of the area (the fifth argument, as the address of the
site names it), saving each one, and writes list.tsv in the lot (code, title, address)
with every course the list shows. For each course of the course table (chapter stems,
code; tab separated) it requests the page the list links and writes, for the courses
with a distance section that is not cancelled, the candidate blocks in the form of
route.rules.md. One attempt per URL: a URL already in index.tsv is not requested again.
"""
import html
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
AREA = sys.argv[5]

SITE = "https://www.uclaextension.edu"
# The key of the university in params.yml: it names its blocks, its bibliography file
# and, with the year, its citation keys.
UNIV = "UCLA"
AUTHOR = "University of California, Los Angeles"
# The route of a course is the series of its number: XL, or X followed by a number.
ROUTES = {" XL ": "UCLA Extension open enrollment in XL courses", " X ": "UCLA Extension open enrollment in X 400 courses"}
DISTANCE = ["Online", "Live Online"]
BOOKS = ["Optional", "Listed"]
OPTIONAL = "(Optional) "
# The fixed places of a list page and of a course page.
COURSE = r'<article about="([^"]+)" class="node node--type-course[^"]*">\s*<div class="node__header">(.*?)</div>.*?<span class="field field--name-title[^>]*>(.*?)</span>'
UNITS = r'course-info__credits">.*?<div class="field__item">(.*?)</div>'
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


def cellText(s):
    """Returns the text of the HTML fragment `s` on one line."""
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<br\s*/?>", " ", s))).split())


def textBlocks(s):
    """Returns the text of each paragraph, list item or field item of the HTML fragment `s`, or of all of it when those leave text out."""
    LIST = [cellText(x) for x in re.findall(r"<(?:p|li|h\d|div)\b[^>]*>(.*?)</(?:p|li|h\d|div)>", s, flags=re.S)]
    if "".join(LIST).replace(" ", "") != cellText(s).replace(" ", ""):
        LIST = [cellText(s)]
    return [x for x in LIST if x]


def readCourse(page):
    """Returns what the course page prints in its fixed places: title, units, text of each class and sections."""
    OUT = {"title": cellText(re.search(r"<h1[^>]*>(.*?)</h1>", page, flags=re.S).group(1)), "sections": []}
    for label, pattern in {"units": UNITS, **FIELDS}.items():
        Found = re.search(pattern, page, flags=re.S | re.I)
        OUT[label] = textBlocks(Found.group(1)) if Found else []
    for Quarter in page.split('<div class="quarter">')[1:]:
        term = cellText(re.search(r"<h2>(.*?) Schedule</h2>", Quarter, flags=re.S).group(1))
        for s in re.split(r'<div id="section-\d+"', Quarter)[1:]:
            Section = {}
            for label, pattern in SECTION.items():
                Found = re.search(pattern, s, flags=re.S)
                Section[label] = cellText(Found.group(1)) if Found else ""
            Section["materials"] = [cellText(f"{x} {y}") for x, y in re.findall(MATERIAL, s, flags=re.S)]
            OUT["sections"].append({"term": term, **Section})
    return OUT


def main():
    Index = readIndex(COPIES)
    Keys, suffix = readKeys(ROOT, UNIV)

    Listed, Requested, url, n = {}, [], f"{SITE}/{AREA}", 0
    while url:
        name = f"area.{AREA}.{n}.html"
        status = fetch(COPIES, Index, url, name)[0]
        Requested.append(f"list\tlist\t{url}\t{status}")
        if status != "200":
            raise SystemExit(f"the list page {url} answered {status}")
        page = readCopy(COPIES, name)[1]
        for path, code, title in re.findall(COURSE, page, flags=re.S):
            Listed[cellText(code)] = (cellText(title), SITE + path)
        Next = re.search(r'href="(\?page=\d+)"[^>]*rel="next"', page)
        url, n = (f"{SITE}/{AREA}{Next.group(1)}", n + 1) if Next else ("", n)

    Courses, Blocks, Pending, Added = {}, {}, [], []
    for s in COURSES.read_text(encoding="utf-8").splitlines():
        stems, code = s.split("\t")
        if code not in Listed:
            Pending.append(f"- {code} — course page — not in the list of {AREA} — {SITE}/{AREA}")
            print(code, "| not in the list")
            continue
        url = Listed[code][1]
        name = "course." + url.rsplit("/", 1)[1] + ".html"
        status, final, date = fetch(COPIES, Index, url, name)
        Requested.append(f"{code}\tcourse\t{url}\t{status}")
        if status != "200" or final != url:
            Pending.append(f"- {code} {Listed[code][0]} — course page — HTTP {status}, final URL {final} — {url}")
            continue
        text, page = readCopy(COPIES, name)
        Flat = " ".join(text.split())
        if code not in Flat:
            raise SystemExit(f"{name}: the page does not name {code}")
        DATA = readCourse(page)
        head = f"{code} {DATA['title']}"
        Sections = [x for x in DATA["sections"] if x["format"] in DISTANCE and x["status"] != "Canceled"]
        Pending += [f"- {head} — section of {x['term']} — left out: {x['format']}, {x['status']} — {url}" for x in DATA["sections"] if x not in Sections]
        if not Sections:
            Pending.append(f"- {head} — distance section — not offered in the terms the page lists — {url}")
            print(head, "| no distance section")
            continue
        if url not in Keys:
            suffix = nextSuffix(suffix)
            Keys[url] = f"{UNIV}{YEAR}{suffix}"
            Added.append(bibEntry(Keys[url], AUTHOR, cellText(re.search(r"<title>(.*?)</title>", page, flags=re.S).group(1)), url, date))
        key = Keys[url]
        Terms = list(dict.fromkeys(x["term"] for x in Sections))
        Formats = list(dict.fromkeys(x["format"] for x in Sections))

        Facts = [(label, "", x) for label in ("Description", "Prerequisites") for x in DATA[label]]
        Facts += [("Meetings", x["term"], x[label]) for x in Sections for label in ("dates", "meetings") if x[label]]
        Facts += [("Objectives", "", x) for x in DATA["Objectives"]]
        Books = dict.fromkeys(("Optional" if s.startswith(OPTIONAL) else "Listed", s.removeprefix(OPTIONAL)) for x in Sections for s in x["materials"] if "ISBN" in s)
        Facts += [(label, "", x) for label in ("Listed", "Optional") for kind, x in Books if kind == label]
        Kept = []
        for label, period, x in Facts:
            reason = "holds a straight quote" if '"' in x else "is not in the text copy as it is" if x not in Flat else ""
            if reason:
                Pending.append(f"- {head} — {label} — the text {reason} and was left out — {url}")
            else:
                Kept.append((label, period, f'"{x}" [@{key}]'))
        Parts = {"syllabus": [x for x in Kept if x[0] not in BOOKS], "bibliography": [x for x in Kept if x[0] in BOOKS]}
        Elements = [f"Units {x}" for x in DATA["units"]] + Formats + Terms
        print(head, "|", ", ".join(Elements), "|", {label: sum(x[0] == label for x in Kept) for label in dict.fromkeys(x[0] for x in Kept)}, "|", key)
        if not DATA["units"]:
            Pending.append(f"- {head} — units ({', '.join(Terms)}) — not printed in the pages read — {url}")

        route = next(x for mark, x in ROUTES.items() if mark in code)
        for stem in stems.split(","):
            Courses.setdefault(f"{stem}.courses.{UNIV}.md", {}).setdefault(route, []).append(f"- {head}, {', '.join(Elements)} [@{key}]")
            for section, Part in Parts.items():
                if Part:
                    Lines = Blocks.setdefault(f"{stem}.{section}.{UNIV}.md", [])
                    Lines += ([""] if Lines else []) + composeCourse(head, Part)
        Pending.append(f"- {head} — syllabus: grading, workload and topics ({', '.join(Terms)}) — not printed in the pages read — {url}")
        if not Parts["bibliography"]:
            Pending.append(f"- {head} — books ({', '.join(Terms)}) — not printed in the pages read — {url}")

    for name, Routes in Courses.items():
        Blocks[name] = "\n\n".join(f"**{route}**\n\n" + "\n".join(Bullets) for route, Bullets in Routes.items()).split("\n")
    writeLot(LOT, Blocks, Added, Pending, Requested)
    (LOT / "list.tsv").write_text("".join(f"{code}\t{title}\t{url}\n" for code, (title, url) in Listed.items()), encoding="utf-8")
    print("listed", len(Listed), "| blocks", len(Blocks), "| new keys", len(Added), "| pending", len(Pending), "| requests", len(Requested))


main()
