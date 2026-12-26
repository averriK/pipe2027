"""Reads the teaching plans of UOC subjects with a browser and writes lot candidates.

For each subject of the list (chapter stems, route, semester, code; tab separated) it
reads the page of its plan docente, which a browser builds, saves the page as built in
the route's evidence folder with its line in index.tsv and its plain text, and writes the
candidate blocks in the form of route.rules.md. One attempt per URL: a URL with a browser
copy in index.tsv is not read again.
"""
import html
import re
import sys
from pathlib import Path

# The script reads downloaded pages and runs with -I, which leaves its own folder out of
# the import path.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from block import composeCourse  # noqa: E402
from copies import YEAR, bibEntry, browse, nextSuffix, readCopy, readIndex, readKeys, writeLot  # noqa: E402

ROOT = Path(sys.argv[1])
LOT = ROOT / sys.argv[2]
COPIES = ROOT / sys.argv[3]
COURSES = Path(sys.argv[4])

HOST = "https://apps.uoc.edu/PlaDocent/PlaDocent?Semestre=%s&SignatureCode=%s&Context=3&Locale=es"
# The key of the university in params.yml: it names its blocks, its bibliography file
# and, with the year, its citation keys.
UNIV = "UOC"
AUTHOR = "Universitat Oberta de Catalunya"
# The headings of a plan docente, and the subheadings inside its learning outcomes.
HEADS = ["Descripción", "La asignatura en el conjunto del plan de estudios", "Campos profesionales en que se proyecta", "Conocimientos previos",
         "Información previa a la matrícula", "Resultados de aprendizaje", "Contenidos", "Recursos", "Evaluación", "Modelo de evaluación",
         "Dinámicas de la evaluación"]
SUBHEADS = ["Conocimientos, habilidades y competencias", "Conocimientos", "Habilidades", "Competencias", "Resultados de aprendizaje por materia"]
RESOURCES = ["Lista de los principales recursos de aprendizaje", "Material", "Soporte"]
LIBRARY = "Consulta la bibliografía disponible en la biblioteca"
BOOKS = ["Resources", "Listed"]
GRADES = ("Opción para superar la asignatura", "Nota final de asignatura")
ITEM = r"^[-●]\s*"


def section(Lines, head):
    """Returns the lines under the last line equal to `head`, up to the next heading of the page; none if the page lacks it."""
    if head not in Lines:
        return []
    i = len(Lines) - 1 - Lines[::-1].index(head)
    j = next((k for k in range(i + 1, len(Lines)) if Lines[k] in HEADS), len(Lines))
    return [re.sub(ITEM, "", s) for s in Lines[i + 1:j]]


def readPlan(name):
    """Returns what the saved plan docente raw/`name` prints for the subject."""
    text, page = readCopy(COPIES, name)
    Lines = [s.strip(" ​﻿\xa0") for s in text.split("\n")]
    Lines = [s for s in Lines if s]
    if Lines[0] != "Plan Docente" or Lines[2] != "|":
        raise SystemExit(f"{name}: not a plan docente")
    Model = section(Lines, "Modelo de evaluación")
    i = next((k for k, s in enumerate(Model) if s.startswith(GRADES)), len(Model))
    j = next((k for k in range(i, len(Model)) if Model[k].endswith(":") and not Model[k].startswith(GRADES)), len(Model))
    # The learning resources are pairs of material and support; the books of the library
    # come after their own line, each with its ISBN on the line that follows.
    Listed = section(Lines, "Recursos")
    k = Listed.index(LIBRARY) if LIBRARY in Listed else len(Listed)
    if Listed[:k] and (Listed[:3] != RESOURCES or k % 2 == 0):
        raise SystemExit(f"{name}: the list of resources has another shape")
    Books = []
    for s in Listed[k + 1:]:
        if s.startswith("ISBN:") and Books:
            Books[-1] += " " + s
        else:
            Books.append(s)
    after = lambda label: Lines[Lines.index(label) + 1] if label in Lines else ""
    return {"code": Lines[1], "title": Lines[3], "semester": next(s for s in Lines if s.startswith("Semestre ")),
            "page": html.unescape(re.search(r"<title>(.*?)</title>", page, flags=re.S).group(1)).strip(),
            "language": after("Idioma de docencia"), "credits": after("Créditos"),
            "dates": "" if after("Fechas:") == "Modelo evaluación:" else after("Fechas:"),
            "description": section(Lines, "Descripción"), "plan": section(Lines, "La asignatura en el conjunto del plan de estudios"),
            "prerequisites": section(Lines, "Conocimientos previos") + section(Lines, "Información previa a la matrícula"),
            "objectives": [s for s in section(Lines, "Resultados de aprendizaje") if s not in SUBHEADS],
            "topics": section(Lines, "Contenidos"), "examinations": Model[:i], "grading": Model[i:j], "resources": Listed[3:k:2], "books": Books}


def main():
    Index = readIndex(COPIES)
    Keys, suffix = readKeys(ROOT, UNIV)

    Courses, Blocks, Pending, Added, Requested = {}, {}, [], [], []
    for s in COURSES.read_text(encoding="utf-8").splitlines():
        stems, route, semester, code = s.split("\t")
        url = HOST % (semester, code)
        name = f"pladocent.{semester}.{code}.dom.html"
        status, _, date = browse(COPIES, Index, url, name)
        Requested.append(f"{code}\tplan docente\t{url}\t{status}")
        DATA = readPlan(name)
        if DATA["code"] != code:
            raise SystemExit(f"{code}: the page is the plan of {DATA['code']}")
        term = DATA["semester"]
        Facts = ([("Description", x) for x in DATA["description"]] + [("Plan", x) for x in DATA["plan"]] + [("Prerequisites", x) for x in DATA["prerequisites"]]
                 + [("Objectives", x) for x in DATA["objectives"]] + [("Examinations", x) for x in DATA["examinations"]]
                 + [("Grading", x) for x in DATA["grading"]] + [("Topic", x) for x in DATA["topics"]])
        Facts += [("Resources", x) for x in DATA["resources"]] + [("Listed", x) for x in DATA["books"]]
        # A text with a straight quote inside cannot go between quotes: it is left out and said.
        Quoted = [label for label, x in Facts if '"' in x]
        Facts = [(label, x) for label, x in Facts if '"' not in x]
        if url not in Keys:
            suffix = nextSuffix(suffix)
            Keys[url] = f"{UNIV}{YEAR}{suffix}"
            Added.append(bibEntry(Keys[url], AUTHOR, DATA["page"], url, date))
        key, head = Keys[url], f"{code} {DATA['title']}"
        print(head, "|", term, "|", DATA["dates"], "|", {label: sum(x == label for x, _ in Facts) for label in dict(Facts)}, "| left out", len(Quoted), "|", key)

        Elements = [f"Créditos {DATA['credits']}", term, f"Idioma de docencia {DATA['language']}"] + ([f"Fechas: {DATA['dates']}"] if DATA["dates"] else [])
        Books = [(label, term, f'"{x}" [@{key}]') for label, x in Facts if label in BOOKS]
        Parts = {"syllabus": composeCourse(head, [(label, term, f'"{x}" [@{key}]') for label, x in Facts if label not in BOOKS]),
                 "bibliography": composeCourse(head, Books) if Books else []}
        for stem in stems.split(","):
            Courses.setdefault(f"{stem}.courses.{UNIV}.md", {}).setdefault(route, []).append(f"- {head}, {', '.join(Elements)} [@{key}]")
            for name, Part in Parts.items():
                if Part:
                    Lines = Blocks.setdefault(f"{stem}.{name}.{UNIV}.md", [])
                    Lines += ([""] if Lines else []) + Part
        Pending += [f"- {head} — {Quoted.count(label)} line(s) of {label} with a quotation mark inside, {term} — not copied — {url}" for label in dict.fromkeys(Quoted)]
        if not Books:
            Pending.append(f"- {head} — learning resources, {term} — not printed in the pages read — {url}")

    for name, Routes in Courses.items():
        Blocks[name] = "\n\n".join(f"**{route}**\n\n" + "\n".join(Bullets) for route, Bullets in Routes.items()).split("\n")
    writeLot(LOT, Blocks, Added, Pending, Requested)
    print("blocks", len(Blocks), "| new keys", len(Added), "| pending", len(Pending), "| requests", len(Requested))


main()
