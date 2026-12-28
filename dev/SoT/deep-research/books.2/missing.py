"""Lists the books that the old blocks and the saved copies print and that no bibliography of the book lists.

python3 -I -B dev/SoT/deep-research/books.2/missing.py <root> > dev/SoT/deep-research/books.2/missing.tsv

It requests nothing and writes nothing: the rows of missing.tsv go to standard output, and the counts and what is
left to read go to standard error.

A bibliography is a file _chapters/<chapter>.bibliography.md. An item of an old block, a bibliography block of
commit da85820, is listed when the bibliography of its subject prints one of its ISBNs or the same text without
quotation marks or spaces; otherwise it is a notice that recut/cut.py or recut/books.py dropped, an item under the
UOC label Resources, or missing. A saved copy is a text of a route the handoff names, or a copy of the source
registry whose address no such route saved, read as checks/lines.py reads it. It prints one book for each ISBN of
a line with that word, and the books that read.tsv found in the passages after the words of WORDS. Such a book is
listed when a bibliography prints one of its ISBNs or when one of the two texts holds the other.

read.tsv holds what was read in the pages: a book of a passage, as the page prints it, or a piece of the text of a
missing item or book that is a notice or that a bibliography lists with another text. ISBNs are compared in their
thirteen-digit form. A missing book gets the courses tied to its page: the course whose page in courses.tsv it is,
and the courses under whose heading an old block cites it.
"""
import ast
import csv
import importlib.util
import re
import subprocess
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit

COMMIT = "da85820"
# The routes whose texts the handoff names: those that print ISBN, then those that only print a word of WORDS.
ROUTES = ("oregon.ecampus", "ucla.extension", "berkeley.extension", "ucsd.extended", "purdue.online", "uf.edge", "uoc.libres", "utaustin.nondegree", "edinburgh.ppd", "jhu.ep", "uf.mso", "harvard.extension.cs", "uw.certificates")
REGISTRY = Path("evidence/sources/2026-12-26")
CITE = r"\[[^\]]*(?<!\\)@[^\]]*\]"
KEY = r"(?<!\\)@([\w:.-]+)"
# The words after which a page prints its books when it prints no ISBN (the handoff).
WORDS = r"textbook|required text|required reading|reading list|bibliograf"
# An ISBN as a page prints it, with or without hyphens and of any length, or an ASIN.
NUMBER = r"\d[\d-]{8,15}[\dX]|B0[A-Z0-9]{8}"
# The lines that the UCLA and Berkeley pages print above their books and that are no title.
FURNITURE = r"Course Requirements|Section Materials|Internet access required to retrieve course materials\.|Refunds only available .*"
FIELDS = ("source", "path", "line", "url", "key", "university", "course", "subject", "link", "isbn", "text")
# The lines of a page that a book of read.tsv may span from its line.
SPAN = 6


def readNotice(path):
    """Returns the pattern NOTICE of the script `path`, taken from its source without running it."""
    Tree = ast.parse(path.read_text(encoding="utf-8"))
    return next(ast.literal_eval(x.value) for x in Tree.body if isinstance(x, ast.Assign) and [getattr(t, "id", "") for t in x.targets] == ["NOTICE"])


def readIsbn(x):
    """Returns the thirteen-digit form of the ISBN `x`, or None for an ASIN or a number of another length; ten digits take the prefix 978 and their own check digit."""
    x = x.replace("-", "")
    if len(x) == 10 and x[:9].isdigit():
        x = "978" + x[:9]
        return x + str(-sum(int(c) * (3 if i % 2 else 1) for i, c in enumerate(x)) % 10)
    return x if len(x) == 13 and x.isdigit() else None


def readIsbns(s):
    """Returns the ISBNs that `s` prints after the word ISBN: each as printed, without hyphens, with its thirteen-digit form."""
    return {x.replace("-", ""): isbn for x in re.findall(NUMBER, s.partition("ISBN")[2]) if (isbn := readIsbn(x))}


def readUnits(s):
    """Returns the books of a line with the word ISBN, one (text, isbns) for each number after it; a number joins the book before it when it repeats one of its ISBNs or when only numbers, marks and words of up to three letters precede it."""
    off = s.index("ISBN")
    OUT = []
    start = 0
    for x in re.finditer(NUMBER, s[off:]):
        text = s[start:off + x.end()]
        start = off + x.end()
        isbn = readIsbn(x.group())
        Isbns = {x.group().replace("-", ""): isbn} if isbn else {}
        if OUT and (set(Isbns.values()) & set(OUT[-1][1].values()) or not re.search(r"[^\W\d_]{4,}", re.sub(r"ISBN|ASIN", "", text))):
            OUT[-1][0] += text
            OUT[-1][1].update(Isbns)
        else:
            OUT.append([text, Isbns])
    if OUT:
        OUT[-1][0] += s[start:]
    return [(text.strip(" ,;•/"), Isbns) for text, Isbns in OUT]


def readTitle(Lines, i):
    """Returns the lines above line `i` that print the title of its book, when line `i` opens with its ISBN, its year or the publisher mark Ed., or follows a line that names an author: the line above it, and up to two more back to a line with an ISBN, a label, a heading or furniture, and up to a line that opens with Book:, a parenthesis or the number of an item."""
    Before = [t.strip().removeprefix("- ") for t in Lines[:i] if t.strip()]
    if not Before or not (re.match(r"ISBN|©|Ed\.", Lines[i].strip()) or " by " in Before[-1] and "ISBN" not in Before[-1]):
        return []
    OUT = []
    for t in reversed(Before):
        if "ISBN" in t or re.fullmatch(r"\(.*\)|.*:", t) or OUT and (re.fullmatch(FURNITURE, t) or re.search(WORDS, t, flags=re.I) and len(t.split()) <= 3):
            break
        OUT.insert(0, t)
        if re.match(r"Book:|\(|(\d+|[ivx]+)[.)]", t) or len(OUT) == 3:
            break
    return OUT


def readCourse(head):
    """Returns the key that recut/cut.py gives the course `head` in courses.tsv: its code, the words up to the last of the first four that holds a digit, or else its title, in ASCII letters and digits."""
    Words = head.split()
    k = max([i + 1 for i, x in enumerate(Words[:4]) if re.search(r"\d", x)], default=0)
    code = " ".join(Words[:k]) if k else head
    return re.sub(r"[^A-Za-z0-9]+", "", unicodedata.normalize("NFKD", code).encode("ascii", "ignore").decode())[:40]


def readUniversity(key):
    """Returns the university of a citation key: the name of its file in bib/, before the year and the letters."""
    return re.sub(r"\d{4}[a-z]+$", "", key)


def main():
    ROOT = Path(sys.argv[1])
    Spec = importlib.util.spec_from_file_location("lines", ROOT / "checks" / "lines.py")
    Checks = importlib.util.module_from_spec(Spec)
    Spec.loader.exec_module(Checks)
    Notices = [readNotice(ROOT / "dev/SoT/deep-research/recut" / x) for x in ("cut.py", "books.py")]

    def fold(s):
        return Checks.fold(Checks.readText(s))

    def isNotice(s):
        return any(re.search(x, s, flags=re.I) for x in Notices)

    Bibliography = []
    for FILE in sorted((ROOT / "_chapters").glob("*.bibliography.md")):
        for s in FILE.read_text(encoding="utf-8").splitlines():
            if s.startswith("- "):
                text = re.sub(r"\s*" + CITE, "", s[2:])
                Bibliography.append((FILE.name.split(".")[0], fold(text), set(readIsbns(text).values())))

    def findListed(text, Isbns, isWhole):
        """Returns the subjects whose bibliography prints one of `Isbns` or the text `text`: the same text when `isWhole`, else a text that holds it or that it holds."""
        x = fold(text)
        return {subject for subject, y, Y in Bibliography if Isbns & Y or x == y or not isWhole and (x in y or y in x)}

    with open(ROOT / "courses.tsv", encoding="utf-8", newline="") as stream:
        Courses = list(csv.DictReader(stream, delimiter="\t", quoting=csv.QUOTE_NONE))
    Chapters = defaultdict(set)
    Pages = defaultdict(set)
    for ROW in Courses:
        Chapters[ROW["university"], ROW["course"]].add(ROW["chapter"])
        Pages[ROW["page"]].add((ROW["university"], ROW["course"], ROW["own"] == "TRUE"))
    Addresses = {}
    Citations = defaultdict(set)
    for FILE in sorted((ROOT / "bib").glob("*.bib")):
        if FILE.name != "verri.bib":
            for k, url in Checks.readEntries(FILE):
                Addresses[k] = url
                Citations[url].add(k)
    Hosts = defaultdict(set)
    for url, AUX in Citations.items():
        Hosts[urlsplit(url).hostname].update(readUniversity(k) for k in AUX)

    Read = defaultdict(list)
    with open(Path(__file__).with_name("read.tsv"), encoding="utf-8", newline="") as stream:
        for ROW in csv.DictReader(stream, delimiter="\t", quoting=csv.QUOTE_NONE):
            if not ROW["text"].strip():
                sys.exit(f"missing: read.tsv gives no text for {ROW['path']}:{ROW['line']}")
            Read[ROW["path"]].append((int(ROW["line"]), ROW["verdict"], Checks.flat(ROW["text"])))

    def takeVerdict(path, line, text):
        """Returns the verdict of read.tsv on the item or book `text` at `path` and `line`, and drops it from read.tsv, or None."""
        x = next((x for x in Read[path] if x[0] == line and x[1] != "book" and x[2] in text), None)
        if x:
            Read[path].remove(x)
        return x and x[1]

    def git(*Args):
        return subprocess.run(["git", "-C", str(ROOT), *Args], capture_output=True, text=True, check=True).stdout

    Items = []
    Cited = defaultdict(set)
    for name in git("ls-tree", "--name-only", COMMIT, "_chapters/").split():
        if ".bibliography." not in name:
            continue
        subject, _, university, _ = Path(name).name.split(".")
        head = label = None
        for i, s in enumerate(git("show", f"{COMMIT}:{name}").splitlines(), start=1):
            Title = re.fullmatch(r"\*\*(.+?)\*\*", s.strip())
            if Title:
                head, label = Title.group(1), None
            elif s.startswith("- "):
                Quotes = re.findall(r'"([^"]+)"', s)
                AUX = re.findall(KEY, s)
                Items.append((name, i, subject, university, readCourse(head), label, Checks.flat(", ".join(Quotes) if Quotes else re.sub(r"\s*" + CITE, "", s[2:])), AUX))
                for k in AUX:
                    Cited[k].add((university, readCourse(head)))
            elif re.fullmatch(r"[A-Z][A-Za-z ]+", s.strip()):
                label = s.strip()
            elif s.strip():
                label = None

    def findCourses(Keys):
        """Returns the courses tied to the pages `Keys` and how sure the tie is: one course whose own page one of them is, or under whose heading an old block cites one, is sure; several courses, or a page that several courses share, are doubtful."""
        Tied = {(u, c) for k in Keys for u, c, own in Pages.get(k, ()) if own} | {x for k in Keys for x in Cited.get(k, ())}
        AUX = Tied or {(u, c) for k in Keys for u, c, own in Pages.get(k, ())}
        return sorted(AUX), "unknown" if not AUX else "sure" if len(AUX) == 1 and Tied else "doubtful"

    Rows = []
    Blocks = Counter()
    Lost = Counter()
    Notes = Counter()
    for name, i, subject, university, course, label, text, AUX in Items:
        Isbns = readIsbns(text)
        Subjects = findListed(text, set(Isbns.values()), True)
        kind = "listed" if subject in Subjects else "notice" if isNotice(text) else "resources" if university == "UOC" and label == "Resources" else "missing"
        if kind == "missing" and Subjects:
            kind = "missing, listed in " + ",".join(sorted(Subjects))
        verdict = kind == "missing" and takeVerdict(f"{COMMIT}:{name}", i, text)
        if verdict:
            kind = "missing, read " + verdict
            print(f"block read {verdict}: {name}:{i} {text[:110]}", file=sys.stderr)
        Blocks[kind] += 1
        if kind == "notice":
            Notes[f"block notice {university}: {text[:120]}"] += 1
        if kind != "missing":
            continue
        Subject = sorted(Chapters.get((university, course), ())) or [subject]
        Lost["block", ";".join(Subject), (university, course) in Chapters] += 1
        Rows.append(("block", f"{COMMIT}:{name}", i, Addresses.get(AUX[0], "") if AUX else "", ";".join(AUX), university, course, ";".join(Subject), "sure", ";".join(Isbns), text))

    Stats = defaultdict(Counter)
    Passages = []

    def scanPage(route, path, Lines, Urls, Keys):
        """Adds a row for each book that the page `path` prints and no bibliography lists, and counts its books."""
        Stats[route]["texts"] += 1
        url = next((x for x in Urls if x in Citations), next(iter(Urls), ""))
        University = sorted({readUniversity(k) for k in Keys} or Hosts.get(urlsplit(url).hostname, set()))
        Units = []
        for i, s in enumerate(Lines):
            if "ISBN" in s:
                AUX = readUnits(s)
                Stats[route]["isbn lines"] += 1
                if not AUX:
                    Notes["no number: " + Checks.flat(s)[:140]] += 1
                Title = readTitle(Lines, i) if AUX else []
                Units += [(i + 1, " ".join(Title + [text]) if k == 0 else text, Isbns) for k, (text, Isbns) in enumerate(AUX)]
            elif m := re.search(WORDS, s, flags=re.I):
                Next = [t for t in Lines[i + 1:] if t.strip()][:4]
                # A heading of a few words above a book with an ISBN is the label of that book.
                if len(s.split()) <= 3 and any("ISBN" in t for t in Next):
                    continue
                Stats[route]["passages"] += 1
                Passages.append((Checks.flat(s[m.start():])[:200] + " || " + Checks.flat(Next[0] if Next else "")[:110], f"{path}:{i + 1}"))
        for x in [x for x in Read[path] if x[1] == "book"]:
            line, _, text = x
            if text.lower() not in Checks.flat(" ".join(Lines[line - 1:line - 1 + SPAN])).lower():
                sys.exit(f"missing: {path}:{line} does not print: {text}")
            Read[path].remove(x)
            Units.append((line, text, readIsbns(text)))
        Seen = set()
        for line, text, Isbns in Units:
            text = Checks.flat(text)
            if (frozenset(Isbns.values()) or fold(text)) in Seen:
                continue
            Seen.add(frozenset(Isbns.values()) or fold(text))
            if findListed(text, set(Isbns.values()), False):
                Stats[route]["listed"] += 1
            elif isNotice(text):
                Stats[route]["notices"] += 1
                Notes["notice: " + text[:140]] += 1
            elif verdict := takeVerdict(path, line, text):
                Stats[route]["read " + verdict] += 1
            else:
                Stats[route]["missing"] += 1
                AUX, link = findCourses(Keys)
                Subject = sorted({c for x in AUX for c in Chapters.get(x, ())})
                Lost["copy", ";".join(Subject), link] += 1
                Rows.append(("copy", path, line, url, ";".join(sorted(Keys)), ";".join(University), ";".join(c for _, c in AUX), ";".join(Subject), link, ";".join(Isbns), text))

    Covered = set()
    for route in ROUTES:
        Index = defaultdict(list)
        for s in (ROOT / "evidence" / route / "index.tsv").read_text(encoding="utf-8").splitlines():
            Fields = s.split("\t")
            Index[Path(Fields[4]).stem] += [Fields[1], Fields[3]]
        for FILE in sorted((ROOT / "evidence" / route / "text").glob("*.txt")):
            AUX = [x for x in dict.fromkeys(Index.get(FILE.stem, [])) if x]
            Covered.update(AUX)
            scanPage(route, str(FILE.relative_to(ROOT)), FILE.read_text(encoding="utf-8").splitlines(), AUX, {k for x in AUX for k in Citations.get(x, ())})
    Unread = Counter()
    for ROW in Checks.readTable(ROOT / REGISTRY / "index.csv"):
        FILE = ROOT / REGISTRY / "text" / (ROW["key"] + ".txt")
        if ROW["url"] in Covered or ROW["final"] in Covered:
            Unread["saved by a route"] += 1
        elif ROW["status"] == "200" and "html" in ROW["type"]:
            Charset = re.search(r"charset=([\w-]+)", ROW["type"])
            try:
                text = Checks.readPage(ROOT / REGISTRY / ROW["key"], Charset.group(1) if Charset else "utf-8")
            except (UnicodeDecodeError, LookupError) as e:
                Unread[f"{ROW['key']} {e.__class__.__name__}"] += 1
                continue
            scanPage("registry", str(REGISTRY / ROW["key"]), text.splitlines(), [ROW["url"]], {ROW["key"]})
        elif FILE.exists():
            scanPage("registry", str(FILE.relative_to(ROOT)), FILE.read_text(encoding="utf-8").splitlines(), [ROW["url"]], {ROW["key"]})
        else:
            Unread[f"{ROW['key']} {ROW['status'] or 'no status'} {ROW['type'] or ROW['error']}"] += 1
    if any(Read.values()):
        sys.exit(f"missing: read.tsv holds verdicts that no item or book took: {dict((k, v) for k, v in Read.items() if v)}")

    print("\t".join(FIELDS))
    for x in Rows:
        print("\t".join(str(v) for v in x))
    print("blocks:", len(Items), "items;", dict(Blocks), file=sys.stderr)
    for route, x in Stats.items():
        print("route:", route, dict(x), file=sys.stderr)
    for (source, subject, link), n in sorted(Lost.items(), key=str):
        print("missing:", source, subject or "-", link, n, file=sys.stderr)
    for x, n in sorted(Unread.items()):
        print("unread:", x, n, file=sys.stderr)
    for x, n in sorted(Notes.items()):
        print(f"note: {n}x {x}", file=sys.stderr)
    Groups = defaultdict(list)
    for x, where in Passages:
        Groups[re.sub(r"[A-Z]{2,4} ?\d{3}[A-Z]?|\d", "9", x)].append((where, x))
    for AUX in sorted(Groups.values()):
        Where = [where for where, _ in AUX]
        print(f"passage: {len(AUX)}x {' '.join(Where[:3])}{' +' + str(len(Where) - 3) if len(Where) > 3 else ''}: {AUX[0][1]}", file=sys.stderr)


if __name__ == "__main__":
    main()
