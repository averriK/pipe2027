"""Reads the course pages of Penn LPS Online and writes lot candidates.

The page of a course prints its description and, under fixed labels, its credits, its
term format, its time commitment and, when it has one, the term it was last offered in.
The course guide prints, for each course of a subject area, the terms of the year in
which it is offered. For each course of the list (chapter stems, code; tab separated) it
writes the course bullet and the syllabus block in the form of route.rules.md: verified
with the terms of the guide, or under Candidates, with the term its page prints, when the
guide prints none for it. One attempt per URL: a URL already in index.tsv is not
requested again.
"""
import html
import re
import sys
from pathlib import Path

# The script reads downloaded pages and runs with -I, which leaves its own folder out of
# the import path.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from block import composeCourse  # noqa: E402
from copies import YEAR, bibEntry, copyName, fetch, nextSuffix, readCopy, readIndex, readKeys, writeLot  # noqa: E402

ROOT = Path(sys.argv[1])
LOT = ROOT / sys.argv[2]
COPIES = ROOT / sys.argv[3]
COURSES = Path(sys.argv[4])

HOST = "https://lpsonline.sas.upenn.edu"
LISTING = HOST + "/academics/courses"
# The results of the course guide for the subject area Physical and Life Sciences.
GUIDE = HOST + "/academics/course-guide-results?field_subject_area_target_id=139"
CERTIFICATE = HOST + "/academics/certificates/science-foundations"
# The key of the university in params.yml: it names its blocks, its bibliography file
# and, with the year, its citation keys.
UNIV = "Penn"
AUTHOR = "University of Pennsylvania"
ROUTE = "Penn LPS Online, individual online courses"
CANDIDATES = "**Candidates**"
# What the certificate page prints for every course of Penn LPS Online.
OFFER = "undergraduate level, online"
TERM = r"^\d{4} Term Offered:$"
# Lines of the description that are not about the course.
SKIP = ("Watch instructor", "If you are having trouble viewing", "See Course Tuition")
# The single facts of a block after its description, each under its label of the page.
SINGLE = [("Synchronous Session:", "Meetings"), ("Estimated Time Commitment:", "Workload"), ("Course Availability:", "Availability")]


def readCourse(Lines, code, url):
    """Returns the title of the course `code` and the lines under each label of its page."""
    i = next((k for k, s in enumerate(Lines) if s.startswith(code + ": ")), None)
    if i is None:
        raise SystemExit(f"{url}: the page does not name the course {code}")
    Fields, label = {}, ""
    for s in Lines[i + 1:]:
        # The footnote of the credit unit closes the record of the course.
        if s.startswith("*"):
            break
        # A label is a short line that ends in a colon; a lead-in of the description is longer.
        if s.endswith(":") and len(s.split()) <= 4:
            label = s
        elif label:
            Fields.setdefault(label, []).append(s)
    return Lines[i][len(code) + 2:], Fields


def readTerms(Guide, code):
    """Returns the terms the course guide prints for the course `code`: the lines `Offered:` that open its record."""
    i = next((k for k, s in enumerate(Guide) if s.startswith(code + ": ")), len(Guide))
    OUT = []
    for s in Guide[i + 1:]:
        if not s.startswith("Offered: "):
            break
        OUT.append(s.removeprefix("Offered: "))
    return OUT


def main():
    Index = readIndex(COPIES)
    Keys, suffix = readKeys(ROOT, UNIV)
    Courses = [s.split("\t") for s in COURSES.read_text(encoding="utf-8").splitlines()]

    status, final, _ = fetch(COPIES, Index, LISTING, "courses.html")
    Requested = [f"all\tcourse listing\t{LISTING}\t{status}\t{final}"]
    Links = re.findall(r'href="(/academics/courses/[^"]+)"', readCopy(COPIES, copyName(COPIES, LISTING))[1])
    # The address of a course page opens with the code of the course.
    Urls = {code: next((HOST + x for x in Links if x.startswith(f"/academics/courses/{code.lower().replace(' ', '-')}-")), "") for _, code in Courses}

    Pages, Added = {}, []
    Sources = [("all", "certificate", CERTIFICATE, "science.foundations.html"), ("all", "course guide", GUIDE, "guide.physical-life.html")]
    Sources += [(code, "course", Urls[code], f"{code.lower().replace(' ', '-')}.html") for _, code in Courses if Urls[code]]
    for code, kind, url, name in Sources:
        status, final, date = fetch(COPIES, Index, url, name)
        Requested.append(f"{code}\t{kind}\t{url}\t{status}\t{final}")
        if status != "200" or final != url:
            continue
        text, page = readCopy(COPIES, copyName(COPIES, url))
        Pages[url] = [s.strip() for s in text.split("\n") if s.strip()]
        if url not in Keys:
            suffix = nextSuffix(suffix)
            Keys[url] = f"{UNIV}{YEAR}{suffix}"
            title = html.unescape(re.search(r"<title>(.*?)</title>", page, flags=re.S).group(1)).strip()
            Added.append(bibEntry(Keys[url], AUTHOR, title, url, date))

    Blocks, Bullets, Pending = {}, {}, []
    for stems, code in Courses:
        url = Urls[code]
        if url not in Pages:
            Pending.append(f"- {code} — course page — not linked from the course listing or not answered — {url or LISTING}")
            print(code, "| no page")
            continue
        title, Fields = readCourse(Pages[url], code, url)
        head, key = f"{code} {title}", Keys[url]

        Facts, kind = [], "Topic"
        for s in Fields.get("Course Description:", []):
            if s.startswith(SKIP):
                continue
            if s.startswith("- "):
                Facts.append((kind, s[2:]))
            elif s.endswith(":"):
                # A lead-in names the list that follows it.
                kind = "Objectives" if re.search(r"(?i)outcomes|objectives", s) else "Topic"
            else:
                Facts.append(("Description", s))
        Facts += [(kind, s) for label, kind in SINGLE for s in Fields.get(label, [])]
        Lists = [x for x in Facts if x[0] in ("Objectives", "Topic")]
        Facts = [(label, "", f'"{x}" [@{key}]') for label, x in [x for x in Facts if x not in Lists] + Lists]

        Terms = readTerms(Pages[GUIDE], code)
        Past = [s for label, Values in Fields.items() if re.match(TERM, label) for s in Values]
        Elements = [Fields["Course Credits:"][0].rstrip("*"), OFFER] + Fields.get("Term Format:", []) + (Terms or Past)
        Cited = [key, Keys[CERTIFICATE]] + ([Keys[GUIDE]] if Terms else [])
        print(head, "|", ", ".join(Elements), "| facts", len(Facts), "|", key)
        for stem in stems.split(","):
            Verified, Listed = Bullets.setdefault(f"{stem}.courses.{UNIV}.md", ([], []))
            (Verified if Terms else Listed).append(f"- {head}, {', '.join(Elements)} [@{'; @'.join(Cited)}]")
            Block = Blocks.setdefault(f"{stem}.syllabus.{UNIV}.md", [])
            Block += ([""] if Block else []) + composeCourse(head, Facts)
        if not Terms:
            Pending.append(f"- {head} — term of the year of the course guide — the guide prints no term for it — {GUIDE}")
        Pending.append(f"- {head} — syllabus: topics by week, examinations and grading — not printed in the pages read — {url}")
        Pending.append(f"- {head} — books — not printed in the pages read — {url}")

    for name, (Verified, Listed) in Bullets.items():
        Blocks[name] = [f"**{ROUTE}**", ""] + Verified + ([""] if Verified and Listed else []) + ([CANDIDATES, ""] + Listed if Listed else [])
    writeLot(LOT, Blocks, Added, Pending, Requested)
    print("blocks", len(Blocks), "| new keys", len(Added), "| pending", len(Pending), "| requests", len(Requested))


main()
