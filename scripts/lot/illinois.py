"""Downloads the section pages of Illinois Online courses and writes lot candidates.

For each course of the list (chapter stems, code; tab separated) it asks the course
search of Illinois Online for the online sections of its subject, takes the for-credit
section of the course in the first term that has not ended, requests the page of that
section, saves each response in the route's evidence folder with its line in index.tsv
and its plain text, and writes the candidate blocks in the form of route.rules.md. A
section closed to non-degree students is not published. One attempt per URL: a URL
already in index.tsv is not requested again.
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
from copies import YEAR, bibEntry, copyName, fetch, nextSuffix, readCopy, readIndex, readKeys, writeLot  # noqa: E402

ROOT = Path(sys.argv[1])
LOT = ROOT / sys.argv[2]
COPIES = ROOT / sys.argv[3]
COURSES = Path(sys.argv[4])

SEARCH = "https://api.citl.illinois.edu/catalog/api/course-search/sections?Subj=%s&IsOnline=true"
PAGE = "https://online.illinois.edu/online-courses/section/%s/"
# The key of the university in params.yml: it names its blocks, its bibliography file
# and, with the year, its citation keys.
UNIV = "UIUC"
AUTHOR = "University of Illinois Urbana-Champaign"
ROUTE = "Illinois Online, campus-wide non-degree registration"
HEADS = ["Summary", "Course Description", "Tuition and Fees", "Special Instructions", "General Education Requirements", "Register Now",
         "Degree Seeking Students at Illinois", "Nondegree Students", "Learn more about how to enroll in an online course."]
# The lines of the summary that say when the section runs, and those of the course bullet.
WHEN = ["Part of Term", "Start Date", "End Date", "Meeting Time"]
BULLET = ["Credit Hours", "Delivery Method", "Term", "Part of Term"]


def between(Lines, start):
    """Returns the lines after the first line equal to `start`, up to the next heading of the page; none if it is missing."""
    if start not in Lines:
        return []
    i = Lines.index(start)
    j = next((k for k in range(i + 1, len(Lines)) if Lines[k] in HEADS), len(Lines))
    return Lines[i + 1:j]


def readSection(name):
    """Returns what the saved section page raw/`name` prints: its head, the lines of its summary and its paragraphs."""
    text, page = readCopy(COPIES, name)
    Lines = [s.strip() for s in text.split("\n") if s.strip()]
    Summary = dict(re.match(r"^- ([^:]+): (.+)$", s).groups() for s in between(Lines, "Summary") if re.match(r"^- ([^:]+): (.+)$", s))
    return {"head": Lines[0], "summary": Summary, "description": between(Lines, "Course Description"), "instructions": between(Lines, "Special Instructions"),
            "nondegree": between(Lines, "Nondegree Students"), "flat": " ".join(text.split()),
            "page": " ".join(html.unescape(re.search(r"<title>(.*?)</title>", page, flags=re.S).group(1)).split())}


def main():
    Index = readIndex(COPIES)
    Keys, suffix = readKeys(ROOT, UNIV)

    Blocks, Pending, Added, Requested = {}, [], [], []
    for s in COURSES.read_text(encoding="utf-8").splitlines():
        stems, code = s.split("\t")
        subject = code.split()[0]
        asked = SEARCH % subject
        status, _, date = fetch(COPIES, Index, asked, f"course-search.subj-{subject.lower()}.json")
        Requested.append(f"{code}\tsearch\t{asked}\t{status}")
        Listed = json.loads((COPIES / "raw" / copyName(COPIES, asked)).read_text(encoding="utf-8"))["Data"] if status == "200" else []
        # The for-credit sections of the course whose term had not ended when the search was asked, the earliest term first.
        Sections = sorted((x for x in Listed if x["Rubric"].startswith(code + " ") and not x["NonCredit"] and x["TermEndDate"][:10] >= date), key=lambda x: x["TermStartDate"])
        Open = [x for x in Sections if x["IsOpenToNonDegree"]]
        if not Open:
            Pending.append(f"- {code} — online section open to non-degree students — the course search lists {len(Sections)} section(s) of a term that has not ended, none open to non-degree students — {asked}")
            print(code, "| sections", len(Sections), "| none open to non-degree students")
            continue
        Pending += [f"- {code} — section {x['Rubric']} of {x['TermTitle']} — not read: " + ("closed to non-degree students" if not x["IsOpenToNonDegree"] else "another section of the course")
                    + f" — {PAGE % x['SectionId']}" for x in Sections if x is not Open[0]]
        url, name = PAGE % Open[0]["SectionId"], f"section.{Open[0]['SectionId']}.html"
        status, final, date = fetch(COPIES, Index, url, name)
        Requested.append(f"{code}\tsection\t{url}\t{status}")
        if status != "200" or final != url:
            Pending.append(f"- {code} — section page — HTTP {status}, final URL {final} — {url}")
            continue
        DATA = readSection(name)
        if not DATA["head"].startswith(code + " "):
            raise SystemExit(f"{name}: the page is the section {DATA['head']}")
        if url not in Keys:
            suffix = nextSuffix(suffix)
            Keys[url] = f"{UNIV}{YEAR}{suffix}"
            Added.append(bibEntry(Keys[url], AUTHOR, DATA["page"], url, date))
        key, head, Summary = Keys[url], f"{code} {DATA['head'].split(': ', 1)[1]}", DATA["summary"]

        Facts = [("Description", x) for x in DATA["description"]]
        Facts += [("Meetings", f"{label}: {Summary[label]}") for label in WHEN if Summary.get(label, "Not set") != "Not set"]
        Facts += [("Meetings", x) for x in DATA["instructions"]] + [("Credit", x) for x in DATA["nondegree"]]
        Kept = []
        for label, x in Facts:
            reason = "holds a straight quote" if '"' in x else "is not in the text copy as it is" if x not in DATA["flat"] else ""
            if reason:
                Pending.append(f"- {head} — {label} — the text {reason} and was left out — {url}")
            else:
                Kept.append((label, "", f'"{x}" [@{key}]'))
        Elements = [f"{label}: {Summary[label]}" for label in BULLET if label in Summary]
        print(head, "|", ", ".join(Elements), "|", {label: sum(x[0] == label for x in Kept) for label in dict.fromkeys(x[0] for x in Kept)}, "|", key)

        for stem in stems.split(","):
            Blocks.setdefault(f"{stem}.courses.{UNIV}.md", [f"**{ROUTE}**", ""]).append(f"- {head}, {', '.join(Elements)} [@{key}]")
            Lines = Blocks.setdefault(f"{stem}.syllabus.{UNIV}.md", [])
            Lines += ([""] if Lines else []) + composeCourse(head, Kept)
        Pending.append(f"- {head} — syllabus: prerequisites, objectives, examinations, grading, workload and topics — not printed in the pages read — {url}")
        Pending.append(f"- {head} — books — not printed in the pages read — {url}")

    writeLot(LOT, Blocks, Added, Pending, Requested)
    print("blocks", len(Blocks), "| new keys", len(Added), "| pending", len(Pending), "| requests", len(Requested))


main()
