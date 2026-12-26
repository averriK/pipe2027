"""Downloads the pages of UC Berkeley Extension courses and writes lot candidates.

For each course of the list (chapter stems, code; tab separated) it asks the public
course search for the code, takes from the result the address of the course page,
requests it, saves each response in the route's evidence folder with its line in
index.tsv and its plain text, and writes, for the courses with an online section, the
candidate blocks in the form of route.rules.md. One attempt per URL: a URL already in
index.tsv is not requested again.
"""
import html
import re
import sys
from pathlib import Path
from urllib.parse import quote_plus

# The script reads downloaded pages and runs with -I, which leaves its own folder out of
# the import path.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from block import composeCourse  # noqa: E402
from copies import YEAR, bibEntry, copyName, fetch, nextSuffix, readCopy, readIndex, readKeys, writeLot  # noqa: E402

ROOT = Path(sys.argv[1])
LOT = ROOT / sys.argv[2]
COPIES = ROOT / sys.argv[3]
COURSES = Path(sys.argv[4])

SITE = "https://extension.berkeley.edu/search/"
SEARCH = (SITE + "publicCourseAdvancedSearch.do?method=doPaginatedSearch&showInternal=false&cspIndex=true&isPageDisplayed=true"
          "&courseSearch.courseDescriptionKeyword=%s&courseSearch.disciplineCode=&courseSearch.partialCourseNumber=&courseSearch.courseCategoryStringArray=0"
          "&courseSearch.sectionSemesterIdString=&courseSearch.deliveryMethodString=&courseSearch.sectionInstructorName="
          "&courseSearch.sectionAccreditingAssociationStringArray=0&courseSearch.sectionDayOfWeekStringArray=0&courseSearch.sectionStartTimeStringArray=0"
          "&courseSearch.sectionStartMonthStringArray=0&courseSearch.filterString=all-courses")
PAGE = SITE + "publicCourseSearchDetails.do?method=load&courseId=%s"
RESULT = r'courseId=(\d+)">\s*(.*?)\s*</a>\s*</span>\s*<span class="courseCode">\s*(.*?)\s*</span>'
# The key of the university in params.yml: it names its blocks, its bibliography file
# and, with the year, its citation keys.
UNIV = "Berkeley"
AUTHOR = "University of California, Berkeley"
# The route of a course is the series of its number: XB, or X.
ROUTES = {" XB": "UC Berkeley Extension open enrollment in online XB courses", " X": "UC Berkeley Extension open enrollment in online X courses"}
BOOKS = {"(Mandatory)": "Mandatory", "(Optional)": "Optional"}
# The order of the classes in a block: the single facts, then the lists.
ORDER = ["Description", "Prerequisites", "Meetings", "Examinations", "Topic", "Mandatory", "Optional", "Listed"]


def readCourse(text):
    """Returns what the text of a course page prints: the facts of its overview and, for each section, its fixed lines, its notes and its books."""
    Raw = [s.rstrip() for s in text.split("\n") if s.strip()]
    Lines = [s.strip() for s in Raw]
    i, j = Lines.index("Sections available for enrollment"), Lines.index("Sections")
    # The overview mixes paragraphs with lists under headings: what is learned is the list of topics, and of how it is learned only the examinations have a class.
    Facts, kind = [], "Description"
    for s in Lines[i + 1:j]:
        if s.startswith("Prerequisites:"):
            kind = "Prerequisites"
            if s != "Prerequisites:":
                Facts.append((kind, s.removeprefix("Prerequisites:").strip()))
        elif s.startswith("- "):
            if kind == "Topic" or (kind == "Examinations" and re.search(r"(?i)quiz|exam|test", s)):
                Facts.append((kind, s[2:].strip()))
        elif s.endswith((".", "!", "?")):
            Facts.append(("Prerequisites" if kind == "Prerequisites" else "Description", s))
        else:
            kind = {"What You Learn": "Topic", "How You Learn": "Examinations"}.get(s, "Description")
    OUT = {"facts": Facts, "sections": []}
    Starts = [k for k in range(j, len(Lines)) if re.match(r"^Section \d+$", Lines[k])]
    for a, b in zip(Starts, Starts[1:] + [len(Lines)]):
        Part = Lines[a:b]
        after = lambda label: Part[Part.index(label) + 1] if label in Part[:-1] else ""
        Section = {"number": Part[0].removeprefix("Section "), "when": Part[1], "type": next((s for s in Part if s.startswith("Type: ")), ""),
                   "delivery": after("Delivery Options"), "units": after("Available for Credit"), "dates": after("Dates"), "notes": [], "books": []}
        if "Section Notes" in Part:
            n = Part.index("Section Notes")
            Section["notes"] = Part[n + 1:Part.index("Section Materials") if "Section Materials" in Part else n + 1]
        if "Section Materials" in Part:
            # A material is a list item whose lines after the first are indented; the list ends at the first line that is neither.
            for s in Raw[a + Part.index("Section Materials") + 1:b]:
                if s.startswith("- "):
                    Section["books"].append([s[2:].strip()])
                elif s.startswith("  ") and Section["books"]:
                    Section["books"][-1].append(s.strip())
                else:
                    break
        OUT["sections"].append(Section)
    return OUT


def main():
    Index = readIndex(COPIES)
    Keys, suffix = readKeys(ROOT, UNIV)

    def citeKey(url, page):
        nonlocal suffix
        if url not in Keys:
            suffix = nextSuffix(suffix)
            Keys[url] = f"{UNIV}{YEAR}{suffix}"
            Added.append(bibEntry(Keys[url], AUTHOR, " ".join(html.unescape(re.search(r"<title>(.*?)</title>", page, flags=re.S).group(1)).split()), url, Index[url][2]))
        return Keys[url]

    Courses, Blocks, Pending, Added, Requested = {}, {}, [], [], []
    for s in COURSES.read_text(encoding="utf-8").splitlines():
        stems, code = s.split("\t")
        slug = re.sub(r"[^a-z0-9]+", "-", code.lower())
        asked = SEARCH % quote_plus(code)
        status = fetch(COPIES, Index, asked, f"search.{slug}.html")[0]
        Requested.append(f"{code}\tsearch\t{asked}\t{status}")
        Results = (COPIES / "raw" / copyName(COPIES, asked)).read_text(encoding="utf-8") if status == "200" else ""
        Found = {x: (cid, name) for cid, name, x in re.findall(RESULT, Results, flags=re.S)}
        if code not in Found:
            Pending.append(f"- {code} — course page — the course search does not list it (HTTP {status}) — {SITE}")
            print(code, "| not in the course search")
            continue
        cid, title = Found[code][0], " ".join(html.unescape(Found[code][1]).split())
        url, name = PAGE % cid, f"course.{cid}.html"
        status, final, date = fetch(COPIES, Index, url, name)
        Requested.append(f"{code}\tcourse\t{url}\t{status}")
        if status != "200" or final != url:
            Pending.append(f"- {code} {title} — course page — HTTP {status}, final URL {final} — {url}")
            continue
        text, page = readCopy(COPIES, name)
        Flat = " ".join(text.split())
        if code not in Flat and title not in Flat:
            raise SystemExit(f"{name}: the page names neither {code} nor {title}")
        DATA = readCourse(text)
        head = f"{code} {title}"
        Sections = [x for x in DATA["sections"] if "Online" in x["delivery"]]
        Pending += [f"- {head} — section {x['number']} ({x['when']}) — left out: {x['delivery'] or x['type']} — {url}" for x in DATA["sections"] if x not in Sections]
        if not Sections:
            Pending.append(f"- {head} — online section — not offered in the sections the page lists — {url}")
            print(head, "| no online section")
            continue
        key = citeKey(url, page)
        # A page that prints the title of its course and not its code: the code is in the result of the search.
        cites = f"@{key}" if code in Flat else f"@{key}; @{citeKey(asked, Results)}"

        Facts = DATA["facts"] + [("Meetings", x) for x in dict.fromkeys(s for x in Sections for s in [x["type"], x["dates"]] + x["notes"] if s)]
        Facts += [(BOOKS[Book[1]] if len(Book) > 1 and Book[1] in BOOKS else BOOKS.get(Book[0], "Listed"), " ".join(x for x in Book if x not in BOOKS and x != "Textbook"))
                  for Book in dict.fromkeys(tuple(Book) for x in Sections for Book in x["books"])]
        Kept = []
        for label, x in sorted(Facts, key=lambda x: ORDER.index(x[0])):
            reason = "holds a straight quote" if '"' in x else "is not in the text copy as it is" if x not in Flat else ""
            if reason:
                Pending.append(f"- {head} — {label} — the text {reason} and was left out — {url}")
            else:
                Kept.append((label, "", f'"{x}" [@{key}]'))
        Listed = [x for x in Kept if x[0] in ("Mandatory", "Optional", "Listed")]
        Parts = {"syllabus": [x for x in Kept if x not in Listed], "bibliography": Listed}
        Elements = list(dict.fromkeys([x["units"] for x in Sections if x["units"]] + [x["delivery"] for x in Sections] + [x["when"] for x in Sections]))
        print(head, "|", ", ".join(Elements), "|", {label: sum(x[0] == label for x in Kept) for label in dict.fromkeys(x[0] for x in Kept)}, "|", key)

        route = next(x for mark, x in ROUTES.items() if mark in code)
        for stem in stems.split(","):
            Courses.setdefault(f"{stem}.courses.{UNIV}.md", {}).setdefault(route, []).append(f"- {head}, {', '.join(Elements)} [{cites}]")
            for section, Part in Parts.items():
                if Part:
                    Lines = Blocks.setdefault(f"{stem}.{section}.{UNIV}.md", [])
                    Lines += ([""] if Lines else []) + composeCourse(head, Part)
        Pending.append(f"- {head} — syllabus: objectives, grading, workload and topics — not printed in the pages read — {url}")
        if not Parts["bibliography"]:
            Pending.append(f"- {head} — books — not printed in the pages read — {url}")

    for name, Routes in Courses.items():
        Blocks[name] = "\n\n".join(f"**{route}**\n\n" + "\n".join(Bullets) for route, Bullets in Routes.items()).split("\n")
    writeLot(LOT, Blocks, Added, Pending, Requested)
    print("blocks", len(Blocks), "| new keys", len(Added), "| pending", len(Pending), "| requests", len(Requested))


main()
