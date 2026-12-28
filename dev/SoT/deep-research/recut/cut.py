"""Cuts the blocks of one subject into one fragment per course and adds its courses to the registry.

python3 -I -B dev/SoT/deep-research/recut/cut.py <root> <chapter>

It reads the blocks _chapters/<chapter>.{courses,syllabus,bibliography}.<university>.md. For each course
bullet it writes _chapters/<chapter>.<university>.<course>.md, what the file of the course shows and no title
(the description, the requirements, the lists and the books, without quotation marks and with their
citations), and one row of courses.tsv, what the page of the subject prints about the course. A course with
nothing to show gets its row and no fragment. It requests nothing: a requirement the block does not name is
known by its label in the saved copy of its page, read as checks/lines.py reads it.

It runs once for a chapter: it stops if courses.tsv already lists it. The blocks it reads stay in place: the
page a course links is chosen over the course blocks of the whole book, so they are removed after the last
subject is cut.
"""
import importlib.util
import re
import sys
import unicodedata
from pathlib import Path

CITE = r"\[[^\]]*(?<!\\)@[^\]]*\]"
KEY = r"(?<!\\)@([\w:.-]+)"
FIELDS = ("chapter", "university", "course", "name", "level", "format", "page", "own", "confirmed")
LISTS = ("Objectives", "Topics", "Examinations", "Grading")
# A book list keeps this word of its page; any other list of the bibliography is printed as Books.
BOOKS = ("Required", "Recommended", "Mandatory", "Optional")
# A bookstore notice is not a book.
NOTICE = r"no textbook|software required|no cost|\bn/a\b|open education resource|find textbooks|purchase via|canvas"
REQUIRED = r"prereq|pre-requisite|corequisite|preparation|co-enrollment|should have knowledge of|conocimientos previos|prerrequisito"
# A paragraph that opens with the label of a requirement is never the description.
OPENS = r'"?(\w+ )?(prereq|pre-requisite|co-?requisite|requisite|preparation)'
# The end of the text a page prints before a requirement, without whitespace: its label.
LABEL = r"(requisites?|requisite\(s\)|prereqs?|requisitosprevios|preparation):?$"
# The longest label, in characters.
REACH = 40
LEVEL = r"graduate|master|lower division|upper division|scqf|doctoral"
FORMAT = r"online|\bonl\b|web conference|synchronous|self-paced|distance|virtual|remote|live"
# The first paragraph this long is the description of the course.
WORDS = 20
# A format has at most this many words; a longer element that names one is a sentence.
WIDTH = 5


def readCode(head):
    """Returns the code of a course, which ends at the last of its first four words that holds a digit, or else its title."""
    Words = head.split()
    k = max([i + 1 for i, x in enumerate(Words[:4]) if re.search(r"\d", x)], default=0)
    return " ".join(Words[:k]) if k else head


def readEntries(path):
    """Returns, for each course title of the block `path`, its paragraphs and its labelled lists."""
    OUT = {}
    if not path.exists():
        return OUT
    label = None
    for s in path.read_text(encoding="utf-8").splitlines():
        Title = re.fullmatch(r"\*\*(.+?)\*\*", s.strip())
        if Title:
            ENTRY = OUT[Title.group(1)] = {"paragraphs": [], "lists": {}}
            label = None
        elif not s.strip() or not OUT:
            continue
        elif s.startswith("- "):
            ENTRY["lists"].setdefault(label, []).append(s[2:])
        elif re.fullmatch(r"[A-Z][A-Za-z ]+", s.strip()):
            label = s.strip()
        else:
            ENTRY["paragraphs"].append(s)
            label = None
    return OUT


def findEntry(Entries, head):
    code = readCode(head)
    return next((v for k, v in Entries.items() if k == code or k.startswith(code + " ") or k == head), {"paragraphs": [], "lists": {}})


def readKeys(ENTRY):
    return re.findall(KEY, " ".join(ENTRY["paragraphs"] + [x for v in ENTRY["lists"].values() for x in v]))


def readCourse(s, Titles):
    """Returns the name, the other elements and the keys of a course bullet. The name is the title of its entry in `Titles`; without an entry it runs to the first element that opens with a number or names a level or a format."""
    text = re.sub(r"\s*" + CITE, "", s[2:])
    name = max((x for x in Titles if text == x or text.startswith((x + ", ", x + " ("))), key=len, default=None)
    if name is None:
        Pieces = text.split(", ")
        k = next((i for i, x in enumerate(Pieces) if i and re.search(r"^\d|" + LEVEL + "|" + FORMAT, x, flags=re.I)), len(Pieces))
        name = re.sub(r" \(\d[\d.-]*\)$", "", ", ".join(Pieces[:k]))
    return name, text[len(name):].split(", "), re.findall(KEY, " ".join(re.findall(CITE, s)))


def readCitations(root):
    """Returns, for each key, the courses of the book whose bullet, programme or books cite it."""
    OUT = {}
    for FILE in sorted((root / "_chapters").glob("*.courses.*.md")):
        chapter, _, university, _ = FILE.name.split(".")
        Blocks = [readEntries(root / "_chapters" / f"{chapter}.{x}.{university}.md") for x in ("syllabus", "bibliography")]
        for s in FILE.read_text(encoding="utf-8").splitlines():
            if not s.startswith("- "):
                continue
            name, _, Keys = readCourse(s, [k for x in Blocks for k in x])
            for k in Keys + [k for x in Blocks for k in readKeys(findEntry(x, name))]:
                OUT.setdefault(k, set()).add((university, readCode(name).lower()))
    return OUT


def unquote(s):
    """Returns the text of a block line without its quotation marks: the pieces it quotes, in order, and its citation."""
    Quotes = re.findall(r'"([^"]+)"', s)
    Cites = re.findall(CITE, s)
    return (", ".join(Quotes) if Quotes else re.sub(r"\s*" + CITE, "", s)) + (" " + Cites[-1] if Cites else "")


def printList(label, Items):
    """Returns the lines of a labelled list; a citation every item shares goes once, on the label."""
    Items = [unquote(x) for x in Items]
    Cites = {x for s in Items for x in re.findall(CITE, s)}
    if len(Cites) == 1:
        return [f"**{label}** {Cites.pop()}", ""] + ["- " + re.sub(r"\s*" + CITE, "", s) for s in Items] + [""]
    return [f"**{label}**", ""] + ["- " + s for s in Items] + [""]


def openChecks(root):
    """Returns the module checks/lines.py of the project, which reads the saved copies and compares their text."""
    Spec = importlib.util.spec_from_file_location("lines", root / "checks" / "lines.py")
    OUT = importlib.util.module_from_spec(Spec)
    Spec.loader.exec_module(OUT)
    return OUT


def printCourse(Program, Books, isLabelled):
    """Returns the lines of the fragment of a course from its programme entry and its book entry. `isLabelled` says whether the page of a paragraph prints it under the label of a requirement."""
    OUT = []
    Description = next((x for x in Program["paragraphs"] if len(x.split()) >= WORDS and not re.match(OPENS, x, flags=re.I) and not isLabelled(x)), None)
    if Description:
        OUT += [unquote(Description), ""]
    AUX = [unquote(x) for x in Program["paragraphs"] if x != Description and (re.search(REQUIRED, x, flags=re.I) or isLabelled(x))]
    if AUX:
        OUT += ["**Requirements.** " + " ".join(AUX), ""]
    for label in LISTS:
        if label in Program["lists"]:
            OUT += printList(label, Program["lists"][label])
    Lists = {}
    for label, Items in Books["lists"].items():
        Lists.setdefault(label + " books" if label in BOOKS else "Books", []).extend(x for x in Items if not re.search(NOTICE, x, flags=re.I))
    for label, Items in Lists.items():
        if Items:
            OUT += printList(label, Items)
    return OUT


def main():
    ROOT = Path(sys.argv[1])
    CHAPTER = sys.argv[2]
    Registry = ROOT / "courses.tsv"
    Rows = Registry.read_text(encoding="utf-8").splitlines() if Registry.exists() else ["\t".join(FIELDS)]
    if any(s.split("\t")[0] == CHAPTER for s in Rows[1:]):
        sys.exit(f"cut: courses.tsv already lists {CHAPTER}")
    Cited = readCitations(ROOT)
    Checks = openChecks(ROOT)
    readPages = Checks.openCopies(ROOT)

    def isLabelled(s):
        """Says whether a saved copy of the page of the block line `s` prints its text right after the label of a requirement."""
        Quotes = re.findall(r'"([^"]+)"', s)
        if not Quotes:
            return False
        x = Checks.fold(Checks.readText(Quotes[0]))
        return any(re.search(LABEL, text[max(0, i - REACH):i], flags=re.I) for text in readPages(re.findall(KEY, s))[1] for i in [text.find(x)] if i >= 0)

    Fragments = {}
    for university in re.findall(r"- key: (\w+)\n", (ROOT / "params.yml").read_text(encoding="utf-8").split("chapters:")[0]):
        FILE = ROOT / "_chapters" / f"{CHAPTER}.courses.{university}.md"
        if not FILE.exists():
            continue
        Syllabus = readEntries(ROOT / "_chapters" / f"{CHAPTER}.syllabus.{university}.md")
        Books = readEntries(ROOT / "_chapters" / f"{CHAPTER}.bibliography.{university}.md")
        route = ""
        for s in FILE.read_text(encoding="utf-8").splitlines():
            Title = re.fullmatch(r"\*\*(.+?)\*\*", s.strip())
            if Title:
                route = Title.group(1)
            if not s.startswith("- "):
                continue
            name, Elements, Keys = readCourse(s, list(Syllabus) + list(Books))
            course = re.sub(r"[^A-Za-z0-9]+", "", unicodedata.normalize("NFKD", readCode(name)).encode("ascii", "ignore").decode())[:40]
            FILE = ROOT / "_chapters" / f"{CHAPTER}.{university}.{course}.md"
            if FILE in Fragments or FILE.exists():
                sys.exit(f"cut: two courses of {university} give {FILE.name}")
            Program = findEntry(Syllabus, name)
            Fragments[FILE] = printCourse(Program, findEntry(Books, name), isLabelled)
            Keys += readKeys(Program)
            text = " ".join(x for x in Elements if re.search(LEVEL, x, flags=re.I)).lower()
            Level = [x for x, found in (("UG", "undergraduate" in text or "lower division" in text), ("G", re.search(r"(?<!under)graduate|master|scqf", text))) if found]
            # An element may close with the terms of the format in parentheses.
            Format = next((x for x in (x.split(" (")[0] for x in Elements) if re.search(FORMAT, x, flags=re.I) and len(x.split()) <= WIDTH), "")
            # The page of a course is the first key it cites that no other course of the book cites; without one, the first page that lists it.
            Page = next((k for k in Keys if len(Cited[k]) == 1), None)
            Rows.append("\t".join([CHAPTER, university, course, name, ", ".join(Level), Format, Page or next(iter(Keys), ""), str(Page is not None).upper(), str(route != "Candidates").upper()]))
    if not Fragments:
        sys.exit(f"cut: no course block of {CHAPTER} in _chapters/")
    for FILE, Lines in Fragments.items():
        if Lines:
            FILE.write_text("\n".join(Lines), encoding="utf-8")
    Registry.write_text("\n".join(Rows) + "\n", encoding="utf-8")
    print(CHAPTER, len(Fragments), "courses,", sum(1 for x in Fragments.values() if x), "fragments")


if __name__ == "__main__":
    main()
