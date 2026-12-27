"""Reads the pages of the Columbia School of Nursing OPEN program and writes lot candidates.

The school lists its courses on one page, which links the page of each course; that page
prints the title, the description, the identifier and the credits of the course. What the
program prints for every one of its courses goes once, in Routes, and not under each
course; the course bullet takes from it the level, the format, the length and the terms.
For each course of the list (chapter stems, code; tab separated) it writes the course
bullet and the syllabus block in the form of route.rules.md. One attempt per URL: a URL
already in index.tsv is not requested again.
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

HOST = "https://www.nursing.columbia.edu"
LISTING = HOST + "/academics/courses"
PROGRAM = HOST + "/academics/academic-programs/online-prerequisites-entry-nursing"
FAQ = PROGRAM + "/faq-open-program"
# The key of the university in params.yml: it names its blocks, its bibliography file
# and, with the year, its citation keys.
UNIV = "Columbia"
AUTHOR = "Columbia University"
ROUTE = "Online Prerequisites for Entry to Nursing (OPEN)"
# What the program prints for every one of its courses, as a course bullet carries it:
# the level is in the program page and the rest in its questions page.
OFFER = "undergraduate-level, fully online, 10 weeks, every spring, summer, and fall semester"


def main():
    Index = readIndex(COPIES)
    Keys, suffix = readKeys(ROOT, UNIV)
    Courses = [s.split("\t") for s in COURSES.read_text(encoding="utf-8").splitlines()]

    status, final, _ = fetch(COPIES, Index, LISTING, "courses.html")
    Requested = [f"all\tcourse listing\t{LISTING}\t{status}\t{final}"]
    Links = re.findall(r'href="(/courses/[^"]+)"', readCopy(COPIES, copyName(COPIES, LISTING))[1])
    # The address of a course page ends in the identifier of the course.
    Urls = {code: next((HOST + x for x in Links if x.endswith("-" + code.lower())), "") for _, code in Courses}

    Pages, Added = {}, []
    Sources = [("all", "program", PROGRAM, "open.program.html"), ("all", "questions", FAQ, "open.faq.html")]
    Sources += [(code, "course", Urls[code], f"{code.lower()}.html") for _, code in Courses if Urls[code]]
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

    Blocks, Pending = {}, []
    for stems, code in Courses:
        url = Urls[code]
        if url not in Pages:
            Pending.append(f"- {code} — course page — not linked from the course listing or not answered — {url or LISTING}")
            print(code, "| no page")
            continue
        Lines = Pages[url]
        if Lines[Lines.index("Course Identifier") + 1] != code:
            raise SystemExit(f"{url}: the page is the course {Lines[Lines.index('Course Identifier') + 1]}")
        head, key, credits = f"{code} {Lines[0]}", Keys[url], Lines[Lines.index("Credits") + 1]
        # The description is every line between the title and the status of the course.
        Facts = [("Description", "", f'"{x}" [@{key}]') for x in Lines[1:Lines.index("Status")]]
        print(head, "| Credits", credits, "|", key)
        for stem in stems.split(","):
            Block = Blocks.setdefault(f"{stem}.courses.{UNIV}.md", [f"**{ROUTE}**", ""])
            Block.append(f"- {head}, Credits {credits}, {OFFER} [@{key}; @{Keys[PROGRAM]}; @{Keys[FAQ]}]")
            Block = Blocks.setdefault(f"{stem}.syllabus.{UNIV}.md", [])
            Block += ([""] if Block else []) + composeCourse(head, Facts)
        Pending.append(f"- {head} — syllabus: objectives, topics and the schedule of its live classes — not printed in the pages read — {url}")
        Pending.append(f"- {head} — books — not printed in the pages read — {url}")

    writeLot(LOT, Blocks, Added, Pending, Requested)
    print("blocks", len(Blocks), "| new keys", len(Added), "| pending", len(Pending), "| requests", len(Requested))


main()
