"""Downloads the pages of UC San Diego Extended Studies courses and writes lot candidates.

For each course of the list (chapter stems, code, title; tab separated) it requests the
page of the course, whose address is its title and its code, saves the response in the
route's evidence folder with its line in index.tsv and its plain text, and writes the
candidate blocks in the form of route.rules.md. One attempt per URL: a URL already in
index.tsv is not requested again.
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

HOST = "https://extendedstudies.ucsd.edu/courses/"
# The key of the university in params.yml: it names its blocks, its bibliography file
# and, with the year, its citation keys.
UNIV = "UCSD"
AUTHOR = "University of California San Diego"
ROUTE = "Extended Studies, open enrollment in online 400-series courses"
PROGRAMS = "This course applies to these programs"
ITEM = r"^(-|\d+\.)\s+"
SESSION = r"^(\d+/\d+/\d{4} - \d+/\d+/\d{4}) (.+?) \$"
# The order of the classes in a block: the single facts, then the lists.
ORDER = ["Description", "Meetings", "Credit", "Objectives", "Topic", "Listed"]


def between(Lines, start, stops):
    """Returns the lines after the first line equal to `start`, up to the first line in `stops`; none if it is missing."""
    if start not in Lines:
        return []
    i = Lines.index(start)
    j = next((k for k in range(i + 1, len(Lines)) if Lines[k] in stops), len(Lines))
    return Lines[i + 1:j]


def readCourse(name):
    """Returns what the saved course page raw/`name` prints: title, code, units, facts of its overview and sessions."""
    text, page = readCopy(COPIES, name)
    Lines = [s.strip() for s in text.split("\n")]
    Lines = [s for s in Lines if set(s) - set("[] ")]
    i = Lines.index("Course")
    a = next(k for k, s in enumerate(Lines) if s.startswith("Overview "))
    b = Lines.index("Course Information")
    c = Lines.index("Course sessions") if "Course sessions" in Lines else len(Lines)
    Facts, kind = [], "Topic"
    for s in Lines[a + 1:b]:
        if re.match(ITEM, s):
            Facts.append((kind, re.sub(ITEM, "", s)))
        elif s.endswith((".", "!", "?")):
            Facts.append(("Description", s))
        else:
            # A heading or a lead-in names the list that follows it.
            kind = "Objectives" if re.search(r"(?i)objectives?|outcomes?|you will learn|you'll learn", s) else "Topic"
    Info = Lines[b + 1:c]
    if PROGRAMS in Info:
        Facts.append(("Credit", " ".join(Info[Info.index(PROGRAMS):])))
    Sessions = []
    for k in range(c + 1, len(Lines)):
        Found = re.match(SESSION, Lines[k])
        if Found:
            Sessions.append({"dates": Found.group(1), "mode": Found.group(2), "status": Lines[k - 1], "lines": []})
        elif Sessions:
            Sessions[-1]["lines"].append(Lines[k])
    for x in Sessions:
        x["format"] = between(x["lines"], "Class type:", ["Textbooks:", "Policies:", "Note:", "Schedule:"])[1:]
        x["books"] = between(x["lines"], "Textbooks:", ["Policies:", "Note:", "Schedule:"])
    return {"title": Lines[i + 1], "code": Lines[i + 2], "facts": Facts, "sessions": Sessions,
            "units": next((s for s in Info if re.match(r"^\d+(\.\d+)? units?$", s)), ""), "delivery": Info[0] if Info else "",
            "page": html.unescape(re.search(r"<title>(.*?)</title>", page, flags=re.S).group(1)).strip(), "flat": " ".join(text.split())}


def main():
    Index = readIndex(COPIES)
    Keys, suffix = readKeys(ROOT, UNIV)

    Blocks, Pending, Added, Requested = {}, [], [], []
    for s in COURSES.read_text(encoding="utf-8").splitlines():
        stems, code, title = s.split("\t")
        slug = re.sub(r"[^a-z0-9]+", "-", f"{title} {code}".lower()).strip("-")
        url, name = HOST + slug, f"course.{slug}.html"
        status, final, date = fetch(COPIES, Index, url, name)
        Requested.append(f"{code}\tcourse\t{url}\t{status}\t{final}")
        if status != "200" or final != url:
            Pending.append(f"- {code} {title} — course page — HTTP {status}, final URL {final} — {url}")
            print(code, "| no page at the address of its title:", status, final)
            continue
        DATA = readCourse(name)
        if DATA["code"] != code:
            raise SystemExit(f"{name}: the page is the course {DATA['code']}")
        if url not in Keys:
            suffix = nextSuffix(suffix)
            Keys[url] = f"{UNIV}{YEAR}{suffix}"
            Added.append(bibEntry(Keys[url], AUTHOR, DATA["page"], url, date))
        key, head, Sessions = Keys[url], f"{code} {DATA['title']}", DATA["sessions"]

        Facts = DATA["facts"] + [("Meetings", x) for x in dict.fromkeys(f"{x['dates']} {x['mode']}" for x in Sessions)]
        Facts += [("Meetings", x) for x in dict.fromkeys(s for x in Sessions for s in x["format"])]
        Facts += [("Listed", x) for x in dict.fromkeys(s for x in Sessions for s in x["books"])]
        Kept = []
        for label, x in sorted(Facts, key=lambda x: ORDER.index(x[0])):
            reason = "holds a straight quote" if '"' in x else "is not in the text copy as it is" if x not in DATA["flat"] else ""
            if reason:
                Pending.append(f"- {head} — {label} — the text {reason} and was left out — {url}")
            else:
                Kept.append((label, "", f'"{x}" [@{key}]'))
        Parts = {"syllabus": [x for x in Kept if x[0] != "Listed"], "bibliography": [x for x in Kept if x[0] == "Listed"]}
        Elements = [x for x in (DATA["units"], DATA["delivery"]) if x] + list(dict.fromkeys(x["dates"] for x in Sessions))
        print(head, "|", ", ".join(Elements), "|", {label: sum(x[0] == label for x in Kept) for label in dict.fromkeys(x[0] for x in Kept)}, "|", key)

        for stem in stems.split(","):
            Blocks.setdefault(f"{stem}.courses.{UNIV}.md", [f"**{ROUTE}**", ""]).append(f"- {head}, {', '.join(Elements)} [@{key}]")
            for section, Part in Parts.items():
                if Part:
                    Lines = Blocks.setdefault(f"{stem}.{section}.{UNIV}.md", [])
                    Lines += ([""] if Lines else []) + composeCourse(head, Part)
        Pending += [f"- {head} — session {x['dates']} — enrollment {x['status'].lower()} — {url}" for x in Sessions if x["status"] == "Closed"]
        if not Sessions:
            Pending.append(f"- {head} — sessions — not printed in the pages read — {url}")
        if not DATA["units"]:
            Pending.append(f"- {head} — units — not printed in the pages read — {url}")
        Pending.append(f"- {head} — syllabus: examinations, grading and workload — not printed in the pages read — {url}")
        if not Parts["bibliography"]:
            Pending.append(f"- {head} — books — not printed in the pages read — {url}")

    writeLot(LOT, Blocks, Added, Pending, Requested)
    print("blocks", len(Blocks), "| new keys", len(Added), "| pending", len(Pending), "| requests", len(Requested))


main()
