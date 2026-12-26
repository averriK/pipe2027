"""Downloads the pages of UOC free-standing subjects and writes lot candidates.

For each subject of the list (chapter stems, slug of its page; tab separated) it requests
the page of the subject in the catalogue of asignaturas libres, saves the response in the
route's evidence folder with its line in index.tsv and its plain text, and writes the
candidate blocks in the form of route.rules.md. One attempt per URL: a URL already in
index.tsv is not requested again.
"""
import hashlib
import html
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

# The script reads downloaded pages and runs with -I, which leaves its own folder out of
# the import path.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from block import composeCourse  # noqa: E402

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
PAUSE = 2


def fetch(slug, Index):
    """Returns the HTTP status, the final URL and the date of the page of `slug`, requesting it only if index.tsv lacks it."""
    url = HOST + slug
    if url not in Index:
        FILE = COPIES / "raw" / f"asignatura-{slug}.html"
        time.sleep(PAUSE)
        OUT = subprocess.run(["curl", "-sS", "-L", "--max-time", "60", "-o", str(FILE), "-w", "%{http_code}\t%{url_effective}", url],
                             capture_output=True, text=True, check=True).stdout
        DATA = FILE.read_bytes()
        t = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        with open(COPIES / "index.tsv", "a", encoding="utf-8") as stream:
            stream.write("\t".join([t, url, OUT, f"raw/{FILE.name}", str(len(DATA)), hashlib.sha256(DATA).hexdigest()]) + "\n")
        Index[url] = (*OUT.split("\t"), t[:10])
    return Index[url]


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
    """Writes the plain text of the saved page of `slug` and returns what it prints for the subject."""
    page = (COPIES / "raw" / f"asignatura-{slug}.html").read_text(encoding="utf-8")
    # pandoc writes bold in capitals and italics between underscores, which would alter a
    # quote; without --sandbox it requests the iframes of the page from their own hosts.
    subprocess.run(["pandoc", "--sandbox", "-f", "html", "-t", "plain", "--wrap=none", "-o", str(COPIES / "text" / f"asignatura-{slug}.txt")],
                   input=re.sub(r"</?(strong|b|em|i)(\s[^>]*)?>", "", page), text=True, check=True)
    text = (COPIES / "text" / f"asignatura-{slug}.txt").read_text(encoding="utf-8")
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


def nextSuffix(s):
    n = sum((ord(x) - 96) * 26 ** k for k, x in enumerate(reversed(s))) + 1
    OUT = ""
    while n:
        n, r = divmod(n - 1, 26)
        OUT = chr(97 + r) + OUT
    return OUT


def main():
    Index = {}
    for s in (COPIES / "index.tsv").read_text(encoding="utf-8").splitlines():
        Fields = s.split("\t")
        Index[Fields[1]] = (Fields[2], Fields[3], Fields[0][:10])
    Entries = re.findall(r"^@\w+\{(\w+),.*?^\s*url\s*=\s*\{(.*?)\}", (ROOT / "bib" / f"{UNIV}.bib").read_text(encoding="utf-8"), flags=re.M | re.S)
    Keys = {url: key for key, url in Entries}
    suffix = max((key.removeprefix(f"{UNIV}2026") for key, _ in Entries if key.startswith(f"{UNIV}2026")), key=lambda s: (len(s), s))

    Blocks, Pending, Added, Requested = {}, [], [], []
    for s in COURSES.read_text(encoding="utf-8").splitlines():
        stems, slug = s.split("\t")
        status, final, date = fetch(slug, Index)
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
            Keys[DATA["url"]] = f"{UNIV}2026{suffix}"
            Added.append("@online{%s,\n  author  = {{%s}},\n  title   = {{%s}},\n  url     = {%s},\n  urldate = {%s}\n}" % (
                Keys[DATA["url"]], AUTHOR, DATA["page"], DATA["url"], date))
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

    (LOT / "_chapters").mkdir(parents=True, exist_ok=True)
    for name, Lines in Blocks.items():
        (LOT / "_chapters" / name).write_text("\n".join(Lines) + "\n", encoding="utf-8")
    (LOT / "references.add.bib").write_text("\n\n".join(Added) + "\n", encoding="utf-8")
    (LOT / "PENDING.md").write_text("\n".join(Pending) + "\n", encoding="utf-8")
    (LOT / "urls.tsv").write_text("\n".join(Requested) + "\n", encoding="utf-8")
    print("blocks", len(Blocks), "| new keys", len(Added), "| pending", len(Pending), "| requests", len(Requested))


main()
