"""Checks every cited line of the book against the saved copies of its pages.

python3 -I -B scripts/check/lines.py <root> <output.csv>

Nothing is requested: the page of a key is read from the route folders of evidence/ and from the source
registry. A quoted phrase is searched in the pages of the first citation that follows it on its line, compared
as scripts/check/sources.R compares it. The head of a bullet that quotes nothing, its code and title, and each of its
other elements are searched as scripts/check/lot.py searches them. Any other cited line that quotes nothing gets no
verdict.

A fragment, the file of a course of _local/courses.tsv, quotes nothing: the text before each citation is searched
whole in the pages of that citation, and an item of a list without one in the pages of the citation of its
label. The name and the format of each course of courses.tsv are searched in its page as a head and an element.

Each row of _local/books.tsv is a book as one page prints it: its text is searched whole in the page of its key. The
reference of a work is checked once: each of its fields, reduced to its letters and digits, has to be in the
text of one of the rows of the work, so no field of a reference comes from outside the pages.
"""
import csv
import html
import re
import sys
import unicodedata
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

# The run of scripts/check/sources.R whose index.csv lists each page with its key, the name of its copy.
REGISTRY = Path("evidence/sources/2026-12-26")
# Bold and italics do not break a word of the page (scripts/lot/copies.py takes the same tags out).
TAGS = r"</?(strong|b|em|i)(\s[^>]*)?>"
READABLE = ("200", "browser")
# An escaped @ is text of the page, not a citation.
CITE = r"\[[^\]]*(?<!\\)@[^\]]*\]"
KEY = r"(?<!\\)@([\w:.-]+)"
# A quoted phrase or a citation, in the order of the line.
TOKEN = r'"[^"]+"|' + CITE
# The fields of the reference of a book of books.tsv.
REFERENCE = ("author", "title", "edition", "publisher", "year", "isbn")
# The words with which a head joins several codes or titles.
JOIN = r" (?:&|and|or) "


def readEntries(path):
    return re.findall(r"^@\w+\{(\w+),.*?^\s*url\s*=\s*\{(.*?)\}", path.read_text(encoding="utf-8"), flags=re.M | re.S)


def readTable(path):
    with open(path, encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def flat(s):
    return " ".join(s.split())


def fold(s):
    """Returns `s` without whitespace or format characters, the form in which scripts/check/sources.R compares a page and a phrase."""
    s = "".join(x for x in unicodedata.normalize("NFKC", s) if not x.isspace() and unicodedata.category(x) != "Cf")
    return s.replace("\u2019", "'")


def squash(s):
    """Returns the letters and digits of `s` in lowercase, the form in which a field of a reference is compared with the text a page prints."""
    return "".join(x for x in unicodedata.normalize("NFKC", readText(s)).lower() if x.isalnum())


def readText(s):
    """Returns the text a block writes in `s`: a non-ASCII character is an HTML entity and Markdown punctuation is escaped."""
    return re.sub(r"\\([!-/:-@\[-`{-~])", r"\1", html.unescape(s))


def isPrinted(x, Pages):
    return any(flat(x).lower() in text for text in Pages)


def isHead(x, Pages):
    Words = x.split()
    # A page prints the code and the title apart, and a code has one to four words.
    return isPrinted(x, Pages) or any(isPrinted(" ".join(Words[:k]), Pages) and isPrinted(" ".join(Words[k:]), Pages) for k in range(1, min(len(Words), 5)))


def isCourse(x, Pages):
    # A head that joins several courses is in the page when each joined part is.
    return isHead(x, Pages) or all(isHead(y, Pages) for y in re.split(JOIN, x, flags=re.I))


class PageText(HTMLParser):
    """Collects the text of an HTML page outside script and style, the text scripts/check/sources.R compares."""

    def __init__(self):
        super().__init__()
        self.Chunks = []
        self.depth = 0

    def handle_starttag(self, tag, attrs):
        self.depth += tag in ("script", "style")

    def handle_endtag(self, tag):
        self.depth -= tag in ("script", "style") and self.depth > 0

    def handle_data(self, data):
        if not self.depth:
            self.Chunks.append(data)


def readPage(path, charset):
    """Returns the text of the saved HTML page `path`, one line for each run of text between two tags."""
    OUT = PageText()
    OUT.feed(re.sub(TAGS, "", path.read_bytes().decode(charset)))
    OUT.close()
    return "\n".join(OUT.Chunks)


def openCopies(root):
    """Returns a function that gives, for a list of keys, the texts of the readable copies of their pages, flattened in lowercase and folded, and why a key has none."""
    # A citation key is the key of its university, the year and letters; bib/verri.bib holds no page of a university.
    Bibs = {FILE.stem: FILE for FILE in (root / "bib").glob("*.bib") if FILE.name != "verri.bib"}
    Routes = {}
    for FILE in sorted(root.glob("evidence/*/index.tsv")):
        for s in FILE.read_text(encoding="utf-8").splitlines():
            Fields = s.split("\t")
            for url in {Fields[1], Fields[3]}:
                Routes.setdefault(url, []).append((Fields[2], FILE.parent / "text" / (Path(Fields[4]).stem + ".txt")))
    Registry = {url: ROW for ROW in readTable(root / REGISTRY / "index.csv") for url in (ROW["url"], ROW["final"]) if url}
    Hosts = readTable(root / "ledgers" / "hosts.csv")
    Urls = {}
    Pages = {}

    def readCopies(url):
        Texts = [FILE.read_text(encoding="utf-8") for status, FILE in Routes.get(url, []) if status in READABLE and FILE.exists()]
        ROW = Registry.get(url)
        if ROW is not None and ROW["status"] == "200" and "html" in ROW["type"]:
            # The registry saves the bytes the host sent, in the charset its content type declares.
            Charset = re.search(r"charset=([\w-]+)", ROW["type"])
            Texts.append(readPage(root / REGISTRY / ROW["key"], Charset.group(1) if Charset else "utf-8"))
        # The text of a PDF of the registry that has a text layer is beside the copies, written by pdf2md.
        FILE = root / REGISTRY / "text" / (ROW["key"] + ".txt") if ROW is not None else None
        if FILE is not None and FILE.exists():
            Texts.append(FILE.read_text(encoding="utf-8"))
        if Texts:
            return Texts, ""
        if ROW is not None:
            return [], "registry copy " + ROW["type"] if ROW["status"] == "200" else "registry request failed: " + (ROW["error"] or "status " + ROW["status"])
        if url in Routes:
            return [], "route copy " + ", ".join(sorted({"without text" if status in READABLE else status for status, _ in Routes[url]}))
        s = urlsplit(url).hostname or ""
        for ROW in Hosts:
            if s == ROW["host"] or s.endswith("." + ROW["host"]):
                return [], "host " + ROW["access"]
        return [], "no copy"

    def readKey(key):
        University = re.sub(r"\d{4}[a-z]+$", "", key)
        if University not in Bibs:
            return [], "no bib of its university"
        if University not in Urls:
            Urls[University] = dict(readEntries(Bibs[University]))
        Url = Urls[University].get(key)
        if Url is None:
            return [], f"no url in bib/{University}.bib"
        if Url not in Pages:
            Texts, reason = readCopies(Url)
            Pages[Url] = [(flat(x).lower(), fold(x)) for x in Texts], reason
        return Pages[Url]

    def readKeys(Keys):
        Lower = []
        Folded = []
        Missing = []
        for k in Keys:
            Texts, reason = readKey(k)
            Lower += [x for x, _ in Texts]
            Folded += [x for _, x in Texts]
            if reason:
                Missing.append(f"{k}: {reason}")
        return Lower, Folded, "; ".join(Missing)

    return readKeys


def classify(name):
    """Returns the class of the block `name`: degree plans or routes."""
    return "routes" if name.startswith("routes.") else "plans"


def checkLine(s, readKeys):
    """Returns the kind of the cited line `s` and one row (keys, role, text, verdict, reason) for each thing compared in it."""
    Tokens = re.findall(TOKEN, s)
    Rows = []
    if any(x.startswith('"') for x in Tokens):
        LIST = []
        for x in Tokens:
            if x.startswith('"'):
                LIST.append(x[1:-1])
                continue
            Keys = re.findall(KEY, x)
            _, Folded, reason = readKeys(Keys)
            Rows += [(Keys, "quote", q, any(fold(readText(q)) in text for text in Folded) if Folded else None, reason) for q in LIST]
            LIST = []
        return "quote", Rows + [([], "quote", q, None, "no citation after the quote") for q in LIST]
    Keys = list(dict.fromkeys(k for x in Tokens for k in re.findall(KEY, x)))
    if not s.startswith("- "):
        return "prose", [(Keys, "", s, None, "prose")]
    Lower, _, reason = readKeys(Keys)
    head, *LIST = [x.strip() for x in re.split(r", | \(|\)", readText(re.sub(r"\s*" + CITE, "", s[2:]))) if x.strip()]
    Rows.append((Keys, "head", head, isCourse(head, Lower) if Lower else None, reason))
    Rows += [(Keys, "element", x, isPrinted(x, Lower) if Lower else None, reason) for x in LIST]
    return "bullet", Rows


def checkFragment(Lines, readKeys):
    """Returns, for each text of a page that the lines of a fragment carry, its line and one row (keys, role, text, verdict, reason)."""
    OUT = []
    Label = []
    for i, s in enumerate(Lines, start=1):
        Bold = re.match(r"\*\*[^*]+\*\*\s*", s)
        text = s[Bold.end():] if Bold else s
        Tokens = re.split("(" + CITE + ")", text[2:] if text.startswith("- ") else text)
        if Bold and not "".join(Tokens[0::2]).strip():
            # The label of a list carries the citation of its items.
            Label = re.findall(KEY, text)
            continue
        Pairs = [(x, re.findall(KEY, c)) for x, c in zip(Tokens[0::2], Tokens[1::2])] + [(Tokens[-1], Label if s.startswith("- ") else [])]
        for x, Keys in Pairs:
            if not x.strip():
                continue
            _, Folded, reason = readKeys(Keys)
            found = any(fold(readText(x)) in y for y in Folded) if Folded else None
            OUT.append((i, Keys, "item" if s.startswith("- ") else "paragraph", x.strip(), found, reason if Keys else "no citation"))
    return OUT


def main():
    ROOT = Path(sys.argv[1])
    OUTPUT = Path(sys.argv[2])
    readKeys = openCopies(ROOT)
    with open(ROOT / "_local" / "courses.tsv", encoding="utf-8", newline="") as stream:
        Courses = list(csv.DictReader(stream, delimiter="\t", quoting=csv.QUOTE_NONE))
    Fragments = {".".join([ROW["chapter"], ROW["university"], ROW["course"], "md"]) for ROW in Courses}
    with open(ROOT / "_local" / "books.tsv", encoding="utf-8", newline="") as stream:
        Books = list(csv.DictReader(stream, delimiter="\t", quoting=csv.QUOTE_NONE))
    Texts = {}
    for ROW in Books:
        Texts.setdefault(ROW["work"], []).append(squash(ROW["text"]))
    Counts = Counter()
    with open(OUTPUT, "w", encoding="utf-8", newline="") as stream:
        OUT = csv.writer(stream, lineterminator="\n")
        OUT.writerow(["file", "line", "kind", "keys", "role", "text", "found", "reason"])
        for i, ROW in enumerate(Courses, start=2):
            Keys = [ROW["page"]] if ROW["page"] else []
            Lower, _, reason = readKeys(Keys)
            Rows = [("head", readText(ROW["name"]), isCourse(readText(ROW["name"]), Lower) if Lower else None)]
            if ROW["format"]:
                Rows.append(("element", ROW["format"], isPrinted(ROW["format"], Lower) if Lower else None))
            for role, x, found in Rows:
                v = "" if found is None else str(found).upper()
                OUT.writerow(["courses.tsv", i, "course", ";".join(Keys), role, x, v, "" if found else reason])
                Counts.update([("subjects", "course", role, v or "none"), ("all", "course", role, v or "none")])
        Seen = set()
        for i, ROW in enumerate(Books, start=2):
            _, Folded, reason = readKeys([ROW["page"]])
            Rows = [("text", ROW["text"], any(fold(readText(ROW["text"])) in y for y in Folded) if Folded else None, reason)]
            if ROW["work"] not in Seen:
                Seen.add(ROW["work"])
                Rows += [(x, ROW[x], any(squash(ROW[x]) in y for y in Texts[ROW["work"]]), "not in a text of its work") for x in REFERENCE if ROW[x]]
            for role, x, found, reason in Rows:
                v = "" if found is None else str(found).upper()
                OUT.writerow(["books.tsv", i, "book", ROW["page"], role, x, v, "" if found else reason])
                Counts.update([("subjects", "book", role, v or "none"), ("all", "book", role, v or "none")])
        for FILE in sorted((ROOT / "_chapters").glob("*.md")):
            if FILE.name in Fragments:
                for i, Keys, role, x, found, reason in checkFragment(FILE.read_text(encoding="utf-8").splitlines(), readKeys):
                    v = "" if found is None else str(found).upper()
                    OUT.writerow([FILE.name, i, "text", ";".join(Keys), role, x, v, "" if found else reason])
                    Counts.update([("subjects", "text", role, v or "none"), ("all", "text", role, v or "none")])
                continue
            Group = classify(FILE.name)
            for i, s in enumerate(FILE.read_text(encoding="utf-8").splitlines(), start=1):
                # A Pandoc attribute block carries quoted values that are not text of the book (scripts/check/sources.R).
                s = re.sub(r"\{[^}]*\}", "", s)
                if not re.search(CITE, s):
                    continue
                kind, Rows = checkLine(s, readKeys)
                Counts.update([(Group, kind, "lines", ""), ("all", kind, "lines", "")])
                for Keys, role, x, found, reason in Rows:
                    v = "" if found is None else str(found).upper()
                    OUT.writerow([FILE.name, i, kind, ";".join(Keys), role, x, v, "" if found else reason])
                    if role:
                        Counts.update([(Group, kind, role, v or "none"), ("all", kind, role, v or "none")])
    for (group, kind, role, v), n in sorted(Counts.items()):
        print(group, kind, role, v, n)


if __name__ == "__main__":
    main()
