"""Downloads the pages of UOC free-standing subjects and writes lot candidates.

For each subject of the list (chapter stems, slug of its page; tab separated) it requests
the page of the subject in the catalogue of asignaturas libres, saves the response in the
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

HOST = "https://www.uoc.edu/es/estudios/formacion-continua/asignatura-"
# The key of the university in params.yml: it names its blocks, its bibliography file
# and, with the year, its citation keys.
UNIV = "UOC"
AUTHOR = "Universitat Oberta de Catalunya"
ROUTE = "Asignaturas libres"
TITLE = "Asignatura online de "
PROGRAM = r"Esta asignatura pertenece (?:al|a la|a los|a las) (.+)"
ITEM = r"^(-|\d+\.)\s+"


def section(Lines, head, stops):
    """Returns the lines under the last line equal to `head`, up to the first line in `stops`; none if the page lacks it."""
    if head not in Lines:
        return []
    i = len(Lines) - 1 - Lines[::-1].index(head)
    j = next(k for k in range(i + 1, len(Lines)) if Lines[k] in stops)
    return Lines[i + 1:j]


def listItems(Lines):
    """Returns the list items among `Lines`, without their markers: a section mixes them with subheadings and lead-ins."""
    return [re.sub(ITEM, "", s) for s in Lines if re.match(ITEM, s)]


def readSubject(slug):
    """Returns what the saved page of `slug` prints for the subject."""
    text, page = readCopy(COPIES, f"asignatura-{slug}.html")
    Lines = [s.strip() for s in text.split("\n") if s.strip()]
    i = Lines.index("Presentación")
    j = next(k for k in range(i, len(Lines)) if re.match(PROGRAM, Lines[k]))
    return {"url": HOST + slug, "title": next(s for s in Lines if s.startswith(TITLE)).removeprefix(TITLE),
            "page": html.unescape(re.search(r"<title>(.*?)</title>", page, flags=re.S).group(1)).strip(),
            "description": Lines[i + 1:j], "program": Lines[j].removesuffix("[]").strip(),
            "start": Lines[Lines.index("- Inicio") + 1], "mode": "100% " + Lines[Lines.index("- 100%") + 1],
            "contents": listItems(section(Lines, "Contenidos", ["Objetivos y competencias"])),
            "objectives": listItems(section(Lines, "Objetivos y competencias", ["Leer más", "Recursos para el aprendizaje", "Profesorado"])),
            "prerequisites": [re.sub(ITEM, "", s) for s in section(Lines, "Requisitos previos", ["Requisitos tecnológicos", "Requisitos técnicos", "Titulación"])],
            # The first paragraph says what passing the subject awards; the rest describes the document.
            "certificate": section(Lines, "Titulación", ["La UOC, la mejor universidad online"])[:1],
            "brochure": next(iter(re.findall(r'href="([^"]*\.brochure\.pdf)"', page)), "")}


def main():
    Index = readIndex(COPIES)
    Keys, suffix = readKeys(ROOT, UNIV)

    Blocks, Pending, Added, Requested = {}, [], [], []
    for s in COURSES.read_text(encoding="utf-8").splitlines():
        stems, slug = s.split("\t")
        status, final, date = fetch(COPIES, Index, HOST + slug, f"asignatura-{slug}.html")
        Requested.append(f"{slug}\tsubject page\t{HOST}{slug}\t{status}\t{final}")
        # A subject without a page of its own answers with the page the site redirects to.
        if status != "200" or final != HOST + slug:
            Pending.append(f"- {slug} — subject page — HTTP {status}, final URL {final} — {HOST}{slug}")
            print(slug, "no page of its own:", status, final)
            continue
        DATA = readSubject(slug)
        Facts = ([("Description", x) for x in DATA["description"]] + [("Prerequisites", x) for x in DATA["prerequisites"]]
                 + [("Credit", x) for x in [DATA["program"]] + DATA["certificate"]]
                 + [("Objectives", x) for x in DATA["objectives"]] + [("Topic", x) for x in DATA["contents"]])
        if any('"' in x for _, x in Facts):
            raise SystemExit(f"{slug}: a field holds a straight quote")
        if DATA["url"] not in Keys:
            suffix = nextSuffix(suffix)
            Keys[DATA["url"]] = f"{UNIV}{YEAR}{suffix}"
            Added.append(bibEntry(Keys[DATA["url"]], AUTHOR, DATA["page"], DATA["url"], date))
        key, head, term = Keys[DATA["url"]], DATA["title"], f"Inicio {DATA['start']}"
        print(head, "|", DATA["program"], "|", term, "|", {label: sum(x == label for x, _ in Facts) for label in dict(Facts)}, "|", key)

        Block = composeCourse(head, [(label, term, f'"{value}" [@{key}]') for label, value in Facts])
        for stem in stems.split(","):
            Blocks.setdefault(f"{stem}.courses.{UNIV}.md", [f"**{ROUTE}**", ""]).append(
                f"- {head}, {re.match(PROGRAM, DATA['program']).group(1)}, {DATA['mode']}, {term} [@{key}]")
            Lines = Blocks.setdefault(f"{stem}.syllabus.{UNIV}.md", [])
            Lines += ([""] if Lines else []) + Block
        Pending.append(f"- {head} — credits, {term} — not printed in the pages read — {DATA['url']}")
        Pending.append(f"- {head} — books, {term} — not printed in the pages read — {DATA['url']}")
        if DATA["brochure"]:
            Pending.append(f"- {head} — programme in PDF, {term} — not read — {DATA['brochure']}")

    writeLot(LOT, Blocks, Added, Pending, Requested)
    print("blocks", len(Blocks), "| new keys", len(Added), "| pending", len(Pending), "| requests", len(Requested))


main()
