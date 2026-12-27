"""Checks the cited lines of the book that quote nothing against the saved copies of their pages.

python3 -I -B lines.py <root> <output.csv>

A line of a block of _chapters/ that carries a citation [@Key...] and no straight double quote is a bullet
when it starts with "- " and prose otherwise; prose gets no verdict. The head of a bullet, its code and title,
and each of its other elements are searched as checks/lot.py searches them, in the saved copies of the pages
of the keys of the line. Nothing is requested: a page is read from the route folders of evidence/ and, when
none of them has it, from the source registry.
"""
import csv
import hashlib
import html
import re
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

# The run of checks/sources.R whose index.csv lists each page with its key, the name of its copy.
REGISTRY = Path("evidence/sources/2026-12-26")
# pandoc writes bold in capitals and italics between underscores (scripts/lot/copies.py).
TAGS = r"</?(strong|b|em|i)(\s[^>]*)?>"
# The plain text of a registry copy is kept outside the repository, named by the hash of the copy.
CACHE = Path(tempfile.gettempdir()) / "lines-check"
READABLE = ("200", "browser")
CITE = r"\[@[^\]]+\]"


def readEntries(path):
    return re.findall(r"^@\w+\{(\w+),.*?^\s*url\s*=\s*\{(.*?)\}", path.read_text(encoding="utf-8"), flags=re.M | re.S)


def readTable(path):
    with open(path, encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def flat(s):
    return " ".join(s.split())


def isPrinted(x, Pages):
    return any(flat(x).lower() in text for text in Pages)


def convertPage(path):
    """Returns the plain text of the saved HTML page `path`, made as scripts/lot/copies.py makes the text of a route copy."""
    DATA = path.read_bytes()
    FILE = CACHE / (hashlib.sha256(DATA).hexdigest() + ".txt")
    if FILE.exists():
        return FILE.read_text(encoding="utf-8")
    # Without --sandbox pandoc requests the iframes of the page from their own hosts.
    s = subprocess.run(["pandoc", "--sandbox", "-f", "html", "-t", "plain", "--wrap=none"], input=re.sub(TAGS, "", DATA.decode("utf-8")),
                       capture_output=True, encoding="utf-8", check=True).stdout
    FILE.write_text(s, encoding="utf-8")
    return s


def openCopies(root):
    """Returns a function that gives, for a key, the flattened lowercase texts of the readable copies of its page and, when there is none, the reason."""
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
    CACHE.mkdir(exist_ok=True)

    def readPage(url):
        Texts = [FILE.read_text(encoding="utf-8") for status, FILE in Routes.get(url, []) if status in READABLE and FILE.exists()]
        ROW = Registry.get(url)
        if not Texts and ROW is not None:
            if ROW["status"] != "200":
                return [], "registry request failed: " + (ROW["error"] or "status " + ROW["status"])
            if "html" not in ROW["type"]:
                return [], "registry copy " + ROW["type"]
            try:
                Texts = [convertPage(root / REGISTRY / ROW["key"])]
            except UnicodeDecodeError:
                return [], "registry copy not UTF-8"
            except subprocess.CalledProcessError:
                return [], "pandoc failed on the registry copy"
        if Texts:
            return [flat(x).lower() for x in Texts], ""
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
            Pages[Url] = readPage(Url)
        return Pages[Url]

    return readKey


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


def main():
    ROOT = Path(sys.argv[1])
    OUTPUT = Path(sys.argv[2])
    readKey = openCopies(ROOT)
    Counts = Counter()
    with open(OUTPUT, "w", encoding="utf-8", newline="") as stream:
        OUT = csv.writer(stream, lineterminator="\n")
        OUT.writerow(["file", "line", "kind", "keys", "role", "text", "found", "reason"])
        for FILE in sorted((ROOT / "_chapters").glob("*.md")):
            Group = classify(FILE.name)
            for i, s in enumerate(FILE.read_text(encoding="utf-8").splitlines(), start=1):
                Cites = re.findall(CITE, s)
                if not Cites or '"' in s:
                    continue
                Keys = list(dict.fromkeys(re.findall(r"@([\w:.-]+)", " ".join(Cites))))
                if not s.startswith("- "):
                    OUT.writerow([FILE.name, i, "prose", ";".join(Keys), "", s, "", "prose"])
                    Counts.update([(Group, "prose", ""), ("all", "prose", "")])
                    continue
                Pages = []
                Missing = []
                for k in Keys:
                    Texts, reason = readKey(k)
                    Pages += Texts
                    if reason:
                        Missing.append(f"{k}: {reason}")
                # The final citation goes, and so does the backslash with which Markdown escapes a punctuation mark; a
                # block writes a non-ASCII character as an HTML entity, which the page prints as the character.
                s = html.unescape(re.sub(r"\\([^\w\s])", r"\1", re.sub(r"\s*" + CITE + "$", "", s[2:].rstrip())))
                head, *LIST = [x.strip() for x in re.split(r", | \(|\)", s) if x.strip()]
                Words = head.split()
                # A page prints the code and the title apart, and a code has one to four words.
                Cuts = [(" ".join(Words[:k]), " ".join(Words[k:])) for k in range(1, min(len(Words), 5))]
                Rows = [("head", head, isPrinted(head, Pages) or any(isPrinted(code, Pages) and isPrinted(title, Pages) for code, title in Cuts))]
                Rows += [("element", x, isPrinted(x, Pages)) for x in LIST]
                for role, x, found in Rows:
                    v = ("TRUE" if found else "FALSE") if Pages else ""
                    OUT.writerow([FILE.name, i, "bullet", ";".join(Keys), role, x, v, "" if v == "TRUE" else "; ".join(Missing)])
                    Counts.update([(Group, role, v), ("all", role, v)])
                Counts.update([(Group, "bullet", ""), ("all", "bullet", "")])
    for (group, role, v), n in sorted(Counts.items()):
        print(group, role, v or "none", n)


if __name__ == "__main__":
    main()
