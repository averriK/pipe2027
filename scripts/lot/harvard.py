"""Downloads the section pages of Harvard Extension courses and writes lot candidates.

For each course of the list (chapter stems, code, title; tab separated) it requests the
title page of the course browser and its numbered section pages until one is missing,
saves each response in the route's evidence folder with its line in index.tsv and its
plain text, and writes, for the distance sections that carry the course's own code, the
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

HOST = "https://coursebrowser.dce.harvard.edu/course/"
# The key of the university in params.yml: it names its blocks, its bibliography file
# and, with the year, its citation keys.
UNIV = "Harvard"
AUTHOR = "Harvard University"
ROUTE = "Harvard Extension School course registration"
LABELS = ["Term", "Part of Term", "Format", "Credit Status", "Section Status", "Meeting Info", "Deadlines",
          "Additional Time Commitments", "Prerequisites", "Notes", "Syllabus"]
BUTTONS = ["View Course Details", "Begin Registration"]
TAIL = " See minimum technology requirements."
MAXN = 8


def readSection(slug):
    """Returns what the saved page of `slug` prints for the section it shows."""
    text, page = readCopy(COPIES, f"coursebrowser.{slug}.html")
    Lines = [s.strip() for s in text.split("\n") if s.strip()]
    i = Lines.index("/ Courses")
    OUT = {"url": HOST + slug + "/", "title": Lines[i + 2], "code": Lines[i + 3], "crn": Lines[i + 5].removeprefix("CRN "),
           "description": Lines[i + 7] if Lines[i + 6] in BUTTONS else Lines[i + 6],
           "credits": next((s for s in Lines if s.startswith("Credits: ")), "")}
    for label in LABELS:
        value = next((s for s in Lines[Lines.index(label) + 1:] if s != label), "") if label in Lines else ""
        OUT[label] = "" if value in LABELS else value
    OUT["option"] = next((s.removeprefix("Participation Option: ") for s in Lines if s.startswith("Participation Option: ")), "")
    Row = next((s for s in Lines if s.startswith(OUT["crn"] + " ")), "")
    OUT["term"] = OUT["Term"] or re.split(r"\s{2,}", Row)[-1]
    OUT["page"] = html.unescape(re.search(r"<title>(.*?)</title>", page, flags=re.S).group(1)).strip()
    OUT["syllabus"] = next(iter(re.findall(r'href="(https://harvard\.simplesyllabus\.com/[^"]+)"', page)), OUT["url"])
    if re.search(r"(?i)textbook|isbn|required text", text):
        print("LOOK: the page may print books:", slug)
    return OUT


def main():
    Index = readIndex(COPIES)
    Keys, suffix = readKeys(ROOT, UNIV)

    Blocks, Pending, Added, Requested = {}, [], [], []
    for s in COURSES.read_text(encoding="utf-8").splitlines():
        stems, code, title = s.split("\t")
        slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
        Sections = []
        for n in range(1, MAXN + 1):
            name = slug if n == 1 else f"{slug}-{n}"
            status = fetch(COPIES, Index, f"{HOST}{name}/", f"coursebrowser.{name}.html")[0]
            Requested.append(f"{code}\tsection page\t{HOST}{name}/\t{status}")
            if status != "200":
                break
            DATA = readSection(name)
            if DATA["code"].lower() == code.lower() and ("Online" in DATA["option"] or (not DATA["option"] and "web conference" in DATA["Notes"])):
                Sections.append(DATA)
        if not Sections:
            Pending.append(f"- {code} {title} — distance section of 2026-27 — not printed in the pages read — {HOST}{slug}/")
            print(code, "no distance section")
            continue
        if any('"' in "".join(x.values()) for x in Sections):
            raise SystemExit(f"{code}: a field holds a straight quote")
        Offered = [x for x in Sections if x["credits"] and x["Credit Status"] and x["option"]]
        if len({(x["credits"], x["Credit Status"]) for x in Offered}) > 1:
            raise SystemExit(f"{code}: sections differ in credits or level")
        for x in Sections:
            if x["url"] not in Keys:
                suffix = nextSuffix(suffix)
                Keys[x["url"]] = f"{UNIV}{YEAR}{suffix}"
                Added.append(bibEntry(Keys[x["url"]], AUTHOR, x["page"], x["url"], Index[x["url"]][2]))
            x["key"] = Keys[x["url"]]
            print(code, x["code"], "CRN", x["crn"], "|", x["term"], "|", x["option"], "|", x["key"])

        head = f"{code} {Sections[0]['title']}"
        offer = ", ".join(f"{x['option']} ({x['term']})" for x in Offered) if len(Offered) > 1 else "".join(f"{x['option']}, {x['term']}" for x in Offered)
        cites = "; ".join("@" + x["key"] for x in Offered)
        Pending += [f"- {head} — credits, level and participation option, {x['term']} — not printed in the pages read — {x['url']}" for x in Sections if x not in Offered]
        Facts = []
        for x in Sections:
            Values = [("Description", x["description"]), ("Prerequisites", x["Prerequisites"]), ("Meetings", x["Meeting Info"]),
                      ("Meetings", x["Notes"].removesuffix(TAIL)), ("Sections and laboratories", x["Additional Time Commitments"])]
            Facts += [(label, x["term"], f'"{value}" [@{x["key"]}]') for label, value in Values if value]
            Pending.append(f"- {head} — syllabus (objectives, examinations, grading, workload, topics), {x['term']} — JavaScript page not read — {x['syllabus']}")
            Pending.append(f"- {head} — books, {x['term']} — not printed in the pages read — {x['url']}")
        Block = composeCourse(head, Facts)
        for stem in stems.split(","):
            if Offered:
                Blocks.setdefault(f"{stem}.courses.{UNIV}.md", [f"**{ROUTE}**", ""]).append(
                    f"- {head}, {Offered[0]['credits']}, {Offered[0]['Credit Status']}, {offer} [{cites}]")
            Lines = Blocks.setdefault(f"{stem}.syllabus.{UNIV}.md", [])
            Lines += ([""] if Lines else []) + Block

    writeLot(LOT, Blocks, Added, Pending, Requested)
    print("blocks", len(Blocks), "| new keys", len(Added), "| pending", len(Pending), "| requests", len(Requested))


main()
