"""Checks every cited line of the book against the saved copies of its pages.

python3 -I -B checks/lines.py <root> <output.csv>

Nothing is requested: the page of a key is read from the route folders of evidence/ and from the source
registry. A quoted phrase is searched in the pages of the first citation that follows it on its line, compared
as checks/sources.R compares it. The head of a bullet that quotes nothing, its code and title, and each of its
other elements are searched as checks/lot.py searches them. Any other cited line that quotes nothing gets no
verdict.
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

# The run of checks/sources.R whose index.csv lists each page with its key, the name of its copy.
REGISTRY = Path("evidence/sources/2026-12-26")
# Bold and italics do not break a word of the page (scripts/lot/copies.py takes the same tags out).
TAGS = r"</?(strong|b|em|i)(\s[^>]*)?>"
READABLE = ("200", "browser")
# An escaped @ is text of the page, not a citation.
CITE = r"\[[^\]]*(?<!\\)@[^\]]*\]"
KEY = r"(?<!\\)@([\w:.-]+)"
# A quoted phrase or a citation, in the order of the line.
TOKEN = r'"[^"]+"|' + CITE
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
    """Returns `s` without whitespace or format characters, the form in which checks/sources.R compares a page and a phrase."""
    s = "".join(x for x in unicodedata.normalize("NFKC", s) if not x.isspace() and unicodedata.category(x) != "Cf")
    return s.replace("\u2019", "'")


def readText(s):
    """Returns the text a block writes in `s`: a non-ASCII character is an HTML entity and Markdown punctuation is escaped."""
    return re.sub(r"\\([!-/:-@\[-`{-~])", r"\1", html.unescape(s))


def isPrinted(x, Pages):
    return any(flat(x).lower() in text for text in Pages)


def isHead(x, Pages):
    Words = x.split()
    # A page prints the code and the title apart, and a code has one to four words.
    return isPrinted(x, Pages) or any(isPrinted(" ".join(Words[:k]), Pages) and isPrinted(" ".join(Words[k:]), Pages) for k in range(1, min(len(Words), 5)))


class PageText(HTMLParser):
    """Collects the text of an HTML page outside script and style, the text checks/sources.R compares."""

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
    """Returns the class of the block `name`: degree plans, course lists, routes or other."""
    Parts = name.split(".")
    if Parts[0] == "bio" or Parts[:2] == ["cs", "programs"]:
        return "plans"
    if Parts[1:2] == ["courses"]:
        return "courses"
    if Parts[0] == "routes":
        return "routes"
    return "other"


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
    # A head that joins several courses is in the page when each joined part is.
    Rows.append((Keys, "head", head, (isHead(head, Lower) or all(isHead(x, Lower) for x in re.split(JOIN, head, flags=re.I))) if Lower else None, reason))
    Rows += [(Keys, "element", x, isPrinted(x, Lower) if Lower else None, reason) for x in LIST]
    return "bullet", Rows


def main():
    ROOT = Path(sys.argv[1])
    OUTPUT = Path(sys.argv[2])
    readKeys = openCopies(ROOT)
    Counts = Counter()
    with open(OUTPUT, "w", encoding="utf-8", newline="") as stream:
        OUT = csv.writer(stream, lineterminator="\n")
        OUT.writerow(["file", "line", "kind", "keys", "role", "text", "found", "reason"])
        for FILE in sorted((ROOT / "_chapters").glob("*.md")):
            Group = classify(FILE.name)
            for i, s in enumerate(FILE.read_text(encoding="utf-8").splitlines(), start=1):
                # A Pandoc attribute block carries quoted values that are not text of the book (checks/sources.R).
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
