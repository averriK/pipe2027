"""Adds to the base the distance courses of the Computer Science subjects that the lot distance.1 found.

python3 -I -B dev/SoT/deep-research/recut/distance.py <root>

It reads the saved copies of evidence/distance/ and requests nothing. For each course it writes a row of
courses.tsv, the entry of its page in bib/<university>.bib and the fragment
_chapters/<chapter>.<university>.<course>.md, each text a line of the copy. The form of the fragment is that of
dev/SoT/deep-research/add_distance.py, which added the courses of the bio subjects of the same lot.

It runs once: it stops if courses.tsv lists a course of UCM.
"""
import html
import re
import sys
from pathlib import Path

# Each course: chapter, university, course, name, format, key of its page, copy, and the lines of the copy its
# fragment takes: paragraphs, requirements, objectives, topics and grading.
COURSES = (
    ("ai", "UB", "IAGenerativaProgramaR", "Bases para la Integración de la IA Generativa y el Programa R en Investigación de Medicina y Ciencias de la Salud", "Online", "UB2026d", "30-UB",
     (118,), (), (124, 126, 128, 130, 132, 134), tuple(range(158, 197)), ()),
    ("data", "UB", "CienciadelosDatos", "Ciencia de los Datos (Data Science), Aplicaciones en Biología y Medicina con Python y R", "Online", "UB2026e", "33-UB",
     (104,), (187, 188, 189), (119, 121, 123, 125, 127, 129), tuple(range(146, 180)), ()),
    ("data", "UCM", "M0682702", "Análisis de datos con Python", "Online", "UCM2026c", "05-UCM", (35,), (), (), (39, 40, 41, 42), ()),
    ("ai", "UCM", "M0702701", "Fundamentos de Inteligencia Artificial", "Online", "UCM2026d", "06-UCM", (35,), (), (), (36, 37, 38), ()),
    ("data", "UCM", "C8732701", "Data Science: Python para análisis de datos e Inteligencia Artificial", "VIRTUAL", "UCM2026e", "07-UCM", (35, 36, 37), (), (), (), ()),
    ("security", "UCM", "M1982702", "Ciberseguridad y Hacking Ético", "Online", "UCM2026f", "35-UCM", (37, 38), (), (), (), ()),
    ("ai", "UCM", "M0672701", "Técnicas de aprendizaje automático con Python", "Online", "UCM2026g", "36-UCM", (35,), (), (), (37, 38, 39, 40, 41), ()),
    ("software", "UCM", "M0282701", "Contenerización de Aplicaciones Usando Docker en Linux", "Online", "UCM2026h", "37-UCM", (28, 29), (), (), (), ()),
    ("security", "UCM", "M0802701", "Introducción a la Ciberseguridad", "ONLINE", "UCM2026i", "42-UCM", (37, 39), (), (), (), ()),
    ("ai", "UPF", "AIforLeaders", "Microcredential in AI for Leaders", "Online", "UPF2026b", "49-UPF",
     (237,), (), (310, 311, 312), (328, 332, 336, 340, 344, 348, 352, 356, 360, 364), (324,)),
)
# What the conversion of a page leaves around a line: a list marker or a number before it, an empty link after it.
MARK = r"^(-\s+|•\s+|[\d.]+\s+)|\[\]$"


def readLines(Lines, Numbers):
    """Returns the lines `Numbers` of a copy that carry text, without the marks of the conversion and with Markdown punctuation escaped."""
    AUX = [re.sub(MARK, "", Lines[i - 1].strip()).strip() for i in Numbers]
    return [re.sub(r"([*_\[\]<>@$|`~^])", r"\\\1", s) for s in AUX if s]


def main():
    ROOT = Path(sys.argv[1])
    Registry = ROOT / "courses.tsv"
    Rows = Registry.read_text(encoding="utf-8")
    if "\tUCM\t" in Rows:
        sys.exit("distance: courses.tsv already lists a course of UCM")
    sys.path.insert(0, str(ROOT / "scripts" / "lot"))
    import copies
    Folder = ROOT / "evidence" / "distance"
    Index = {s.split("\t")[4]: s.split("\t") for s in (Folder / "index.tsv").read_text(encoding="utf-8").splitlines()}
    OUT = {}

    for chapter, university, course, name, mode, key, copy, About, Required, Objectives, Topics, Grading in COURSES:
        Lines = (Folder / "text" / f"{copy}.txt").read_text(encoding="utf-8").split("\n")
        if not any(name in s for s in Lines) or not any(mode in s for s in Lines):
            sys.exit(f"distance: {copy} does not print the name or the format of {course}")
        Rows += "\t".join([chapter, university, course, name, "", mode, key, "TRUE", "TRUE"]) + "\n"

        FILE = ROOT / "bib" / f"{university}.bib"
        text = OUT.get(FILE) or FILE.read_text(encoding="utf-8")
        Fields = Index[f"raw/{copy}.html"]
        if Fields[2] != "200" or key in text or Fields[1] in text:
            sys.exit(f"distance: {key} or its page is already in {FILE.name}, or its copy is not a page")
        author = re.search(r"author\s*=\s*\{\{(.*?)\}\}", text).group(1)
        title = re.search(r"<title[^>]*>(.*?)</title>", (Folder / "raw" / f"{copy}.html").read_text(encoding="utf-8"), flags=re.S).group(1)
        title = " ".join(html.unescape(title).split()).replace("&", r"\&")
        OUT[FILE] = text.rstrip("\n") + "\n\n" + copies.bibEntry(key, author, title, Fields[1], Fields[0][:10]) + "\n"

        AUX = [f"{s} [@{key}]" for s in readLines(Lines, About)]
        if Required:
            AUX.append("**Requirements.** " + " ".join(f"{s} [@{key}]" for s in readLines(Lines, Required)))
        for label, Numbers in (("Objectives", Objectives), ("Topics", Topics), ("Grading", Grading)):
            if Numbers:
                AUX.append("\n".join([f"**{label}** [@{key}]", ""] + ["- " + s for s in readLines(Lines, Numbers)]))
        OUT[ROOT / "_chapters" / f"{chapter}.{university}.{course}.md"] = "\n\n".join(AUX) + "\n"

    OUT[Registry] = Rows
    for FILE, text in OUT.items():
        FILE.write_text(text, encoding="utf-8")
    print(len(COURSES), "courses,", sum(1 for x in OUT if x.parent.name == "bib"), "bib files,", sum(1 for x in OUT if x.parent.name == "_chapters"), "fragments")


if __name__ == "__main__":
    main()
