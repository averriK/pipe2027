"""Adds to the base the distance courses of the bio subjects that the lot distance.1 found.

python3 -I -B dev/SoT/deep-research/add_distance.py <root>

It reads the saved copies of evidence/distance/ and requests nothing. For each course it writes a row of
courses.tsv, the entry of its page in bib/<university>.bib and, when its page prints a programme, the
fragment _chapters/<chapter>.<university>.<course>.md, each text a line of the copy. It also writes the
enrollment block of UBA XXI. It runs once: it stops if courses.tsv already lists a course of UIC.
"""
import html
import re
import sys
from pathlib import Path

# Each course: chapter, university, course, name, format, key of its page, whether the page is its own,
# copy, and the lines of the copy the fragment takes: description, requirement, objectives, topics, grading.
COURSES = (
    ("bioinf", "UB", "InteligenciaArtificialSalud", "Inteligencia Artificial, Gestión de Datos y Bioinformática en el Ámbito de la Salud", "Online", "UB2026b", True,
     "04-UB", 123, None, (127, 129, 131, 133, 135, 137), (163, 165, 167, 169, 171, 173), ()),
    ("imaging", "UB", "RadioterapiaGuiadaporImagen", "Radioterapia Guiada por Imagen", "Online", "UB2026c", True,
     "41-UB", 122, None, (126, 128, 130, 132, 134, 136), tuple(range(152, 179)), ()),
    ("biostat", "UIC", "Bioestadistica1", "Bioestadística 1", "Modalidad totalmente online", "UIC2026b", True,
     "64-UIC", 43, 47, (51, 52, 53), tuple(range(72, 102)), (123, 125)),
    ("biostat", "UIC", "Bioestadistica2", "Bioestadística 2", "Modalidad totalmente online", "UIC2026c", True,
     "65-UIC", 41, 47, (51, 52, 53, 54), (73, 75, 77, 79, 80, 81), (115, 116, 120)),
    ("biology", "UBA", "Biologia008", "Biología (008)", "", "UBA2026b", False, "57-UBA", None, None, (), (), ()),
    ("biology", "UBA", "Biologia054", "Biología e Introducción a la Biología Celular (054)", "", "UBA2026b", False, "57-UBA", None, None, (), (), ()),
    ("biology", "UBA", "Biologia091", "Biología e Introducción a la Biología Celular B (091)", "", "UBA2026b", False, "57-UBA", None, None, (), (), ()),
)
# The pages cited: key and copy. UBA2026c is the page of the route, which the enrollment block quotes.
PAGES = (("UB2026b", "04-UB"), ("UB2026c", "41-UB"), ("UIC2026b", "64-UIC"), ("UIC2026c", "65-UIC"), ("UBA2026b", "57-UBA"), ("UBA2026c", "23-UBA"))
# The enrollment block of UBA XXI: what each quote says and its line in the copy of UBA2026c.
ROUTE = (("Courses", 11), ("Distance study", 13), ("Examinations", 15))


def readLine(Lines, i):
    """Returns the line `i` of a copy without the marker or the number its conversion gave a list item, with Markdown punctuation escaped."""
    s = re.sub(r"^(-\s+|[\d.]+\s+)", "", Lines[i - 1].strip())
    assert s, i
    return re.sub(r"([*_\[\]<>@$|`~^])", r"\\\1", s)


def main():
    ROOT = Path(sys.argv[1])
    Registry = ROOT / "courses.tsv"
    Rows = Registry.read_text(encoding="utf-8")
    if "\tUIC\t" in Rows:
        sys.exit("add: courses.tsv already lists a course of UIC")
    sys.path.insert(0, str(ROOT / "scripts" / "lot"))
    import copies
    Folder = ROOT / "evidence" / "distance"
    Index = {s.split("\t")[4]: s.split("\t") for s in (Folder / "index.tsv").read_text(encoding="utf-8").splitlines()}
    OUT = {}

    for key, copy in PAGES:
        university = re.sub(r"\d{4}[a-z]+$", "", key)
        FILE = ROOT / "bib" / f"{university}.bib"
        text = OUT.get(FILE) or FILE.read_text(encoding="utf-8")
        Fields = Index[f"raw/{copy}.html"]
        assert Fields[2] == "200" and key not in text and Fields[1] not in text, key
        Author = re.search(r"author\s*=\s*\{\{(.*?)\}\}", text).group(1)
        Title = re.search(r"<title[^>]*>(.*?)</title>", (Folder / "raw" / f"{copy}.html").read_text(encoding="utf-8"), flags=re.S).group(1)
        title = " ".join(html.unescape(Title).split()).replace("&", r"\&")
        OUT[FILE] = text.rstrip("\n") + "\n\n" + copies.bibEntry(key, Author, title, Fields[1], Fields[0][:10]) + "\n"

    for chapter, university, course, name, mode, key, isOwn, copy, about, required, Objectives, Topics, Grading in COURSES:
        Lines = (Folder / "text" / f"{copy}.txt").read_text(encoding="utf-8").split("\n")
        assert any(name in s for s in Lines), name
        Rows += "\t".join([chapter, university, course, name, "", mode, key, str(isOwn).upper(), "TRUE"]) + "\n"
        AUX = []
        if about:
            AUX += [f"{readLine(Lines, about)} [@{key}]", ""]
        if required:
            AUX += [f"**Requirements.** {readLine(Lines, required)} [@{key}]", ""]
        for label, Items in (("Objectives", Objectives), ("Topics", Topics), ("Grading", Grading)):
            Items = [readLine(Lines, i) for i in Items if Lines[i - 1].strip()]
            if Items:
                AUX += [f"**{label}** [@{key}]", ""] + ["- " + s for s in Items] + [""]
        if AUX:
            OUT[ROOT / "_chapters" / f"{chapter}.{university}.{course}.md"] = "\n".join(AUX)

    Lines = (Folder / "text" / "23-UBA.txt").read_text(encoding="utf-8").split("\n")
    FILE = ROOT / "_chapters" / "routes.open.UBA.md"
    assert not FILE.exists() and any("UBA XXI" in s for s in Lines)
    OUT[FILE] = "**UBA XXI**\n\n" + "".join(f'- {label}: "{Lines[i - 1].strip()}" [@UBA2026c]\n' for label, i in ROUTE)
    assert not any('"' in Lines[i - 1] or "@" in Lines[i - 1] for _, i in ROUTE)

    OUT[Registry] = Rows
    for FILE, text in OUT.items():
        FILE.write_text(text, encoding="utf-8")
    print(len(COURSES), "courses,", len(PAGES), "pages,", sum(1 for x in OUT if x.parent.name == "_chapters"), "files in _chapters")


if __name__ == "__main__":
    main()
