"""Audit only the 2026-12-26 snapshot. Run from the repository root.

One row per URL key. cited counts distinct lines, mentions counts occurrences.
hits and missed use subject/code or quotation matches, not fact verification.
Course markers: C code, N name, T name in title or H1, H name in H1-H3.
For mixed targets the verdict flags the failure; scope identifies affected uses.
"""
import csv
import hashlib
import json
import re
import subprocess
import unicodedata
from collections import Counter, defaultdict
from html import unescape
from html.parser import HTMLParser
from pathlib import Path


Folder = Path(__file__).parent
Copies = Path("evidence/sources/2026-12-26")
Key = re.compile(r"@([A-Za-z]+\d{4}[a-z]+)")
Code = re.compile(r"^(?:[A-Z]{1,10}(?:[.-][A-Z]+)?[ .-]*(?:[EX]L?[- ]?)?\d+(?:\.\d+)*[A-Za-z]*|[0-9]+\.[0-9A-Z]+|\d{5,})\b")
Fields = re.compile(r"^\s*(url|title)\s*=\s*\{(.*)\},?\s*$", re.M | re.I)

# Decisions for this book and these copies only. A shared reference can be
# appropriate for one passage but fail for the next.
Review = {
    "UIUC2026f": ("other", "BIOE 432 SBO, Spring 2027. Correct for sysbio, wrong for HK 209.",
                  "biostat.courses.UIUC.md:3", "kb/A1/uiuc.md:82"),
    "UIUC2026g": ("generic", "Catalog JSON response with 100 records. Neither cited course is present.",
                  "both courses", "kb/A1/uiuc.md:83"),
    "Columbia2026b": ("generic", "13 of 14 codes. BMCH E4500 and Biological Transport are absent. BMEN E4500 is a different course.",
                      "transport.courses.Columbia.md:5", "kb/A1/columbia.md:67"),
    "UMD2026c": ("generic", "BIOE654 present. BIOE658B/F/G absent. BIOE658W is a former code. UMD2026b lists all five.",
                 "bioinf, biotech, signals and instrum courses, line 3", "kb/A1/umd.md:46"),
    "UW2026a": ("generic", "Program FAQ supports the online format and route rules. PHARBE 500 and 505 are in UW2026c.",
                "biology and histopath courses, line 3", "kb/A1/uw.md:48"),
    "UPM2026a": ("generic", "Degree overview supports the heading. The detailed plan is UPM2026b.",
                 "bio.technology.UPM.md:1", ""),
    "Stanford2026e": ("empty", "Bulletin loading screen, no BMDS 210, 214, 224 or 260. Stanford2026f lists 210, 214 and 260.",
                      "all", "kb/A1/stanford.md:95"),
    "UCLA2026b": ("exact", "Course numbering and credit rules. PATH X 406 is cited separately with UCLA2026e.", "", ""),
    "JHU2026g": ("exact", "Academic calendar includes the three referenced dates.", "", ""),
    "OSU2026a": ("exact", "BI 254 detail. Bibliography explicitly reports no list and quotes the store referral.", "", ""),
    "Harvard2026aq": ("exact", "Redirect preserves the BIOT E-206 code and full course title.", "",
                      "dev/SoT/deep-research/harvard.extension.2/references.add.bib:81"),
    "UTArlington2026b": ("list", "BIOL 5335 appears as Genomics. The full title is in the companion catalog.", "", ""),
    "Stanford2026f": ("list", "Program and remote study rules. BMDS 210, 214 and 260 appear, with some title variations.", "", ""),
    "UCSD2026d": ("list", "Department curriculum contains the Biotechnology BS and the technical elective requirement.", "", ""),
}
Store = {"OSU2026t": 81, "OSU2026u": 88, "OSU2026v": 95, "OSU2026w": 102,
         "OSU2026x": 109, "OSU2026y": 116, "OSU2026z": 123, "OSU2026aa": 130}


def _normalize(s):
    s = unicodedata.normalize("NFKD", s.casefold().replace("&", " and "))
    return " ".join(re.findall(r"\w+", re.sub("[\u0300-\u036f]", "", s)))


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = ""
        self.heading = ""
        self.text = []
        self.headings = defaultdict(list)

    def handle_starttag(self, tag, attrs):
        if self.skip:
            return
        if tag in ("script", "style", "template", "svg", "noscript"):
            self.skip = tag
        if tag in ("title", "h1", "h2", "h3"):
            self.heading = tag
            self.headings[tag].append("")

    def handle_endtag(self, tag):
        if tag == self.skip:
            self.skip = ""
        if tag == self.heading:
            self.heading = ""

    def handle_data(self, data):
        if self.skip:
            return
        if self.heading:
            self.headings[self.heading][-1] += data
        if self.heading != "title":
            self.text.append(data)


def _readPage(source):
    FILE = Copies / source["key"]
    if source["state"] not in ("read", "unread"):
        return "", "", "", ""
    DATA = FILE.read_bytes()
    if source["state"] == "unread" and hashlib.sha256(DATA).hexdigest() != source["sha256"]:
        raise ValueError(f"Checksum mismatch: {FILE}")
    if DATA.startswith(b"%PDF"):
        DATA = subprocess.run(["pdftotext", "-", "-"], input=DATA, capture_output=True)
        if DATA.returncode:
            raise ValueError(f"pdftotext failed: {FILE} ({DATA.returncode})")
        return "", "", "", " ".join(DATA.stdout.decode().split())
    if source["state"] == "unread":
        assert source["key"] == "UIUC2026g" and len(json.loads(DATA)["Data"]) == 100
        return "", "", "", DATA.decode()
    Document = Page()
    try:
        DATA = DATA.decode("utf-8")
    except UnicodeDecodeError:
        DATA = DATA.decode("cp1252", errors="replace")
    Document.feed(DATA)
    Document.close()
    Titles = Document.headings
    return tuple(" ".join(s.split()) for s in (
        next(iter(Titles["title"]), ""), next(iter(Titles["h1"]), ""),
        " ".join(Titles["h1"] + Titles["h2"] + Titles["h3"]), " ".join(Document.text)))


def _readBook():
    Entries = {}
    for FILE in Path("bib").glob("*.bib"):
        for s in FILE.read_text().split("@online{")[1:]:
            k = s.split(",", 1)[0]
            if k in Entries:
                raise ValueError(f"Duplicate reference: {k}")
            Entries[k] = dict(Fields.findall(s), university=FILE.stem)
    Quotes = defaultdict(list)
    with open("ledgers/quotes.csv", newline="") as FILE:
        for v in csv.DictReader(FILE):
            Quotes[v["file"], int(v["line"]), v["key"]].append(v["quote"])
    Citations = defaultdict(list)
    Chapters = set()
    for s in ("cs", "bio"):
        for x in re.findall(r"_book/(\w+)\.qmd", Path(f"_master/book.{s}.en.qmd").read_text()):
            if f'.printChapter("{x}",' in Path(f"_book/{x}.qmd").read_text():
                Chapters.add(x)
    Blocks = sorted(Path("_chapters").glob("*.md"))
    for FILE in Blocks:
        Chapter, Section, University = FILE.stem.split(".")
        assert Chapter in Chapters, FILE
        Label = ""
        for i, s in enumerate(FILE.read_text().splitlines(), 1):
            if m := re.match(r"^\*\*(.+?)\*\*(?:\s*\[.*\])?\.?$", s):
                Label = m[1]
            for k in dict.fromkeys(Key.findall(s)):
                assert Entries[k]["university"] == University
                AUX = Quotes.pop((FILE.name, i, k), [])
                assert all(x in s for x in AUX)
                Citations[k].append((FILE.name, i, Section, Label, s, AUX))
    assert not Quotes
    print("chapters, blocks, entries, cited, line-key pairs", len(Chapters), len(Blocks),
          len(Entries), len(Citations), sum(map(len, Citations.values())))
    return Entries, Citations


def _subject(section, label, line):
    line = unescape(line)
    if section in ("syllabus", "bibliography") and label:
        return unescape(label)
    if line.startswith("**"):
        return line.split("**")[1]
    s = line.removeprefix("- ").split("[@")[0].strip()
    if section in ("courses", "syllabus"):
        return re.split(r", (?:[Cc]redit|\d|[Oo]nline|[Ff]all|[Ss]pring|[Ss]ummer|[Ww]inter|master's|upper-division|catalogue|graduate|undergraduate)", s)[0]
    return re.split(r"[,;(]", s)[0]


def _classify(row):
    k = row["key"]
    if not row["cited"]:
        return "uncited", "No target in the chapter blocks.", "", ""
    if row["state"] == "refused":
        return "unverified", "Access refused. No copy.", "all", ""
    if row["state"] == "browser":
        return "unverified", "Browser required. No copy.", "all", ""
    if not row["chars"]:
        return "unverified", "No extractable PDF text.", "all", ""
    if k in Review:
        return Review[k]
    if k in Store:
        return ("empty", "Identical visible store text across eight sections. No matching material or course.",
                "all", f"dev/SoT/deep-research/oregon.ecampus.cs.1/references.add.bib:{Store[k]}")
    if not row["hits"] or row["courses"] != row["courseHits"] or row["found"] < row["quotes"]:
        return "unverified", "Insufficient matching evidence. See missed and targets.", "check", ""
    if row["courses"]:
        if row["courses"] == 1 and (row["titles"] or "Course Detail" in row["title"]
                                    or k in ("ASU2026b", "UF2026d", "UF2026h")):
            return "exact", "Individual course or syllabus matches the cited subject.", "", ""
        return "list", "Official listing contains the cited courses.", "", ""
    if ("/courses/" in row["url"] and row["university"] == "UCSD") or k in (
            "MIT2026a", "MIT2026c", "MIT2026e", "UCSD2026m", "UCSD2026n", "UPF2026a"):
        return "list", "Shared curriculum, requirements or course listing contains the cited entries.", "", ""
    if "/assignatura/" in row["url"]:
        return "exact", "Individual guide matches the subject code and title in the degree plan.", "", ""
    if row["quotes"]:
        return "exact", "The target contains the cited wording. See missed for unmatched line anchors.", "", ""
    return "exact", "Degree or requirements page with the cited subject or curriculum entries.", "", ""


def _inspect(source, entry, citations):
    Title, Heading, Headings, Text = _readPage(source)
    Body = _normalize(Text)
    Identity = _normalize(Title + " " + Heading)
    Headings = _normalize(Headings)
    Compact = Body.replace(" ", "")
    Subjects = {}
    Misses = []
    Courses = {}
    Anchors = Quotes = Found = 0
    for File, i, Section, Label, Line, Phrases in citations:
        Subject = _subject(Section, Label, Line)
        Match = Code.match(Subject)
        Number = _normalize(Match[0]).replace(" ", "") if Match else ""
        Name = _normalize(Subject[Match.end():] if Match else Subject)
        Coded = bool(Number and Number in Compact)
        Named = bool(Name and Name.replace(" ", "") in Compact)
        if source["key"] == "UOC2026a" and Section == "courses":
            Named = all(_normalize(x) in Body for x in re.split(", | and ", Subject.replace(" (optional)", "")))
        if "/assignatura/" in source["url"]:
            assert Named and Coded and "codigo " + Number in Body
            assert ("biotecnologia" if Section == "technology" else "ciencias biomedicas") in Body
        Located = bool(Name and Name in Identity)
        Listed = bool(Name and Name in Headings)
        Quoted = sum(_normalize(unescape(x)).replace(" ", "") in Compact for x in Phrases)
        Quotes += len(Phrases)
        Found += Quoted
        Anchors += Coded or Named
        if not (Quoted or Coded or Named):
            Misses.append(f"{File}:{i}")
        Subjects[Subject] = "".join(k for k, v in zip("CNTH", (Coded, Named, Located, Listed)) if v)
        if Section in ("courses", "syllabus", "bibliography") and (Match or Line.startswith("- ")):
            Courses[Subject] = Subjects[Subject]
    k = source["key"]
    if k in Store:
        assert not Anchors and not Found
    if k == "UIUC2026f":
        assert "bioe 432" in Identity and "systems biology" in Identity and "hk209" not in Compact
    if k == "UIUC2026g":
        assert not any(x in Text.casefold() for x in ("209", "biostatistics", "bioe", "432", "systems biology"))
    if k == "Columbia2026b":
        assert "bmche4500" not in Compact and "biologicaltransport" not in Compact and "bmene4500" in Compact
    if k == "UMD2026c":
        assert "formerlybioe658w" in Compact and not re.search("bioe658[bfg]", Compact)
    if k == "Stanford2026e":
        assert "loading page" in Body and not Anchors and not Found
    return dict(key=source["key"], university=entry["university"], state=source["state"],
                url=source["url"], final=source["final"], bib=entry["title"].removeprefix("{").removesuffix("}"),
                title=Title, h1=Heading,
                textHash=hashlib.sha256(Text.encode()).hexdigest() if Text else "",
                chars=len(Text), cited=len(citations), mentions=source["cited"], anchors=Anchors,
                hits=len(citations) - len(Misses), quotes=Quotes, found=Found,
                chapters=" ".join(sorted({v[0].split(".")[0] for v in citations})),
                sections=" ".join(sorted({v[2] for v in citations})),
                lines=" ".join(f"{v[0]}:{v[1]}" for v in citations),
                subjects=len(Subjects), codes=sum("C" in v for v in Subjects.values()),
                names=sum("N" in v for v in Subjects.values()),
                titles=sum("T" in v for v in Subjects.values()),
                headings=sum("H" in v for v in Subjects.values()),
                missed=" ".join(Misses),
                courses=len(Courses), courseHits=sum("C" in x or "N" in x for x in Courses.values()),
                targets=" | ".join(f"{k} [{v}]" for k, v in Courses.items()),
                first=next(iter(Subjects), ""))


def _audit():
    Entries, Citations = _readBook()
    with open("ledgers/sources.csv", newline="") as FILE:
        Sources = {v["key"]: v for v in csv.DictReader(FILE)}
    with (Copies / "index.csv").open(newline="") as FILE:
        Index = {v["key"]: v for v in csv.DictReader(FILE)}
    assert Sources.keys() == Entries.keys() and Citations.keys() <= Sources.keys()
    for k, s in Sources.items():
        assert Entries[k]["url"] == s["url"], k
        assert int(s["cited"]) == sum(Key.findall(v[4]).count(k) for v in Citations.get(k, [])), k
        if s["state"] in ("read", "unread"):
            assert all(Index[k][x] == s[x] for x in ("url", "final", "status")), k
            assert Index[k]["fetched"] == Copies.name, k
    Rows = [_inspect(s, Entries[k], Citations.get(k, [])) for k, s in Sources.items()]
    assert len({v["textHash"] for v in Rows if v["key"] in Store}) == 1
    for v in Rows:
        v["type"] = Index.get(v["key"], {}).get("type", "")
        v["verdict"], v["reason"], v["scope"], v["origin"] = _classify(v)
    with (Folder / "urls.tsv").open("w", newline="") as FILE:
        Writer = csv.DictWriter(FILE, fieldnames=Rows[0], delimiter="\t", lineterminator="\n")
        Writer.writeheader()
        Writer.writerows(Rows)
    print(Counter(v["verdict"] for v in Rows))
    for v in sorted(Rows, key=lambda x: -x["cited"]):
        if v["verdict"] in ("generic", "other", "empty"):
            print(v["key"], v["cited"], v["verdict"], v["scope"], v["reason"][:160])


if __name__ == "__main__":
    _audit()
