"""Desde la raíz, python3 -I -B dev/SoT/deep-research/books.3/sources.py
con un argumento (read, sources o guides). Redirigir a <argumento>.tsv.
"""
import csv
import hashlib
import html
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote_plus, urljoin, urlsplit

from bs4 import BeautifulSoup


ARCHIVE = Path("evidence/sources/2026-12-26")
DIGEST = "c4e7a28e5974f37a60801442e842f1383efb0b7669fbc485c5f29464ea8c1130"

# Lectura manual por bloque. Cada intervalo incluye ambos extremos. En las
# líneas seleccionadas, los cursos sin anotación quedan sin materia. ? indica
# duda. En una pareja con decisiones distintas se indica el código completo.
Reading = {
    "cs.Edinburgh": ("5-17 21-22", {
        "theory?": [6], "algorithms": [8], "architecture?": [9], "data": [10],
        "software": [11], "discrete": [12], "security": [14], "programming": [21],
    }),
    "cs.Harvard": ("", {}),
    "cs.JHU": ("5 7-10 14-44", {
        "programming": [7, 39, 40], "algorithms?": [8], "architecture?": [9],
        "algorithms": [10], "ai?": [25, 26], "data?": [35, 36],
        "discrete?": [41], "discrete": [42, 43], "theory": [44],
    }),
    "cs.MIT": ("7-12 16-48", {
        "programming": [7, 11, 36, "6.100A"], "software": [8], "discrete?": [9],
        "algorithms": [10, 40], "architecture?": [12], "data": ["6.100B"],
        "theory": [39], "os?": [41], "os": [42], "databases": [43], "data?": [45],
    }),
    "cs.Stanford": ("5-12 16-37", {
        "discrete?": [5], "programming": [10], "os": [11], "algorithms": [12],
        "architecture": [26], "architecture?": [27], "ai?": [28],
    }),
    "cs.UTAustin": ("5 10-11 13-14 16-54", {
        "programming": [5], "discrete": [45, 46], "algorithms": [47, 48],
        "algorithms?": [49, 50], "architecture": [51, 52], "os?": [53, 54],
    }),
    "bioengineering.Harvard": ("5-8 13-21", {
        "genetics": [5], "physio": [6, 7], "transport?": [8], "biostat?": [16],
        "biology": [19], "orgchem": [20],
    }),
    "bioengineering.JHU": ("7 11-12 22-26 30-37 41-51 57-63", {
        "biostat?": ["EN.553.311", "EN.553.430", "EN.553.431", "EN.553.413"],
        "physio": [42], "biology?": [43], "biochem": [44, 45], "bioinf?": [46],
        "sysbio?": [48], "signals": [49], "signals?": [50], "sysbio": [51],
        "instrum": ["EN.580.471"],
    }),
    "bioengineering.MIT": ("5-6 13-23 29-40 44-49", {
        "orgchem": [6, 29], "biochem": [13, 14, 48, 49], "transport?": [15, 23, 39],
        "biostat?": [17, 20], "biomech": [21], "biotech?": [22], "genetics": [32],
        "biochem?": [34], "biology": [35, 47], "instrum": [37], "sysbio?": [38],
    }),
    "bioengineering.Stanford": ("5-18 22-40", {
        "physio": [8, 15], "orgchem?": [9], "biotech?": [12], "sysbio": [13],
        "biology": [14], "biostat?": [26, 27], "biostat": [28], "genetics": [29],
        "biochem?": [30],
    }),
    "bioengineering.UF": ("7-29 34-35 37-39 41-42 44-47 49-52", {
        "biology": [8], "transport?": [15, 52], "transport": [18], "sysbio?": [24],
        "instrum?": [27, "CGN 3710"], "biomat?": ["ABE 3652C"], "orgchem?": ["BCH 3023"],
        "orgchem": ["CHM 2200", 51],
    }),
    "bioengineering.UOC": ("5-25", {
        "biostat": [8], "physio": [9], "bioinf": [10], "biomech": [12],
        "pathology": [14], "imaging": [20], "sysbio?": [21], "biomat": [22],
        "instrum?": [23], "bioinf?": [24],
    }),
    "bioengineering.UPC": ("5-37 41-53", {
        "biology": [7, 14], "transport?": [18, 51], "biostat?": [19, 47],
        "biochem": [20], "transport": [22, 29], "biology?": [23],
        "biotech?": [24, 26, 27, 31], "instrum": [25], "genetics?": [28],
        "biotech": [35], "sysbio?": [36], "biomat?": [52], "instrum?": [53],
    }),
    "bioengineering.UTAustin": ("5-36 40-41", {
        "biostat?": [12], "signals": [13], "biomech": [14], "instrum": [15],
        "biomat": [16], "transport": [17], "biotech?": [18], "physio": [19, 20],
        "biochem": [23], "biology": [24, 25], "orgchem": [40, 41],
    }),
    "bioinformatics.JHU": ("5-7 11-37", {
        "biology": [5], "genetics": [6, 25], "bioinf": [11, 12, 13, 15, 17, 18, 24, 31, 32, 36],
        "genetics?": [19, 23, 26, 27, 28], "bioinf?": [20, 21, 22, 33],
        "biostat?": [34], "sysbio?": [35], "sysbio": [37],
    }),
    "bioinformatics.NYU": ("5-11 15-17", {
        "bioinf": [5, 6, 7, 10, 15], "biostat?": [8], "biotech?": [9],
        "genetics?": [16], "bioinf?": [17],
    }),
    "bioinformatics.Northeastern": ("5-8 12-13", {
        "bioinf": [5, 6], "biostat?": [7],
    }),
    "bioinformatics.UCSD": ("5-19 23-26", {
        "orgchem": [7], "biology": [9, 14], "genetics": [13], "bioinf?": [15],
        "bioinf": [16, 18], "genetics?": [17], "biostat?": [19],
        "biochem": [23, 24, 25, 26],
    }),
    "bioinformatics.UNER": ("5-38", {
        "bioinf": [9, 21, 25, 30, 31], "biostat?": [14, 23, 27], "biology": [16],
        "biochem": [18], "genetics": [22], "sysbio?": [29], "bioinf?": [32, 33],
    }),
    "bioinformatics.UPC": ("5-25", {
        "biostat": [5], "genetics": [6, 16], "physio?": [10], "bioinf?": [11, 20],
        "sysbio": [12], "biostat?": [14, 17], "bioinf": [19, 21], "genetics?": [22],
    }),
    "biotechnology.Edinburgh": ("5-19", {
        "biology": [5, 6, 7, 8], "biostat?": [9], "genetics": [10, 14],
        "sysbio?": [11], "biotech": [12], "biology?": [13], "biochem?": [17],
    }),
    "biotechnology.Harvard": ("5-6 10-13 20", {
        "biotech": [5], "biotech?": [6], "biostat?": [12],
    }),
    "biotechnology.JHU": ("5-8 10-15 17-24", {
        "biology?": [5], "biotech": [6, 7, 8, 10, 11], "pathology?": [12, 18],
        "bioinf": [13], "biotech?": [17, 19, 21], "genetics?": [20], "biology": [22],
    }),
    "biotechnology.Northeastern": ("6-34 38-39", {
        "biology": ["BIO 1100", "BIO 1200", 22],
        "biology?": ["BIO 1101", "BIO 1201", 21, 26, 29],
        "biotech": ["BTC 1300", "BTC 4300"], "biotech?": ["BTC 1301", "BTC 4301"],
        "orgchem": ["CHM 2110", "CHM 2200"], "orgchem?": ["CHM 2111", "CHM 2201"],
        "genetics?": [23], "biochem": ["BIO 3100"], "biochem?": ["BIO 3101"],
    }),
    "biotechnology.Rutgers": ("6-35 39-51", {
        "biology": [7, 8, 9, 23], "bioinf?": [14], "biology?": [15, 33, 34],
        "orgchem": [17], "biochem": [18, 19], "genetics": [20, 21, 44, 45],
        "biotech": [22, 43], "biotech?": [24, 35, 42, 46, 47], "bioinf": [27, 50],
        "biostat?": [39, 41], "physio": [48, 49], "genetics?": [51],
    }),
    "biotechnology.UAB": ("5-32", {
        "biology": [5], "physio": [6], "genetics": [7], "instrum?": [10, 31],
        "genetics?": [11], "biotech?": [12, 14, 19, 20, 23, 24, 29],
        "biology?": [17, 18, 26, 32], "bioinf": [22], "bioinf?": [25], "biochem?": [30],
    }),
    "biotechnology.UCSD": ("3-10 14-47", {
        "orgchem": [5, 6, 9, 10], "biostat": [25], "biology": [26],
        "transport?": [28], "biotech": [29, 47], "transport": [30],
        "biotech?": [31, 32, 37, 38, 39], "biomat": [33, 35], "genetics": [34],
        "sysbio?": [40, 46],
    }),
    "biotechnology.UGR": ("5-10", {
        "histology": [6], "biotech": [7], "instrum?": [8], "biotech?": [9],
    }),
    "biotechnology.UNL": ("3-36", {
        "biology": [8, 17], "biotech": [9, 26, 28, 31, 34], "orgchem": [10, 13],
        "biostat?": [16], "biochem": [18, 21], "bioinf": [20], "biology?": [23, 25],
        "physio": [24], "genetics?": [30], "biotech?": [32, 33], "biochem?": [35],
    }),
    "biotechnology.UNQ": ("5-34 38-43", {
        "orgchem": [13], "instrum?": [15], "biology": [18, 43], "biology?": [19, 29],
        "biochem": [21, 22, 25], "genetics": [26], "genetics?": [27, 42],
        "bioinf": [28], "physio?": [30], "biotech?": [31, 33, 40, 41], "biochem?": [32],
    }),
    "biotechnology.UPM": ("5-36 40-65", {
        "histology?": [9], "biology": [10, 11, 30], "biostat?": [13],
        "biochem": [14], "instrum?": [16], "genetics": [18, 19, 49, 58],
        "biology?": [20, 29, 33, 42, 65], "bioinf": [21, 52],
        "biotech?": [22, 27], "physio": [23, 41], "biotech": [24, 31, 45, 47, 48, 61, 62, 63],
        "biochem?": [25, 35], "genetics?": [28, 53], "bioinf?": [32, 57],
        "pathology": [46, 60], "sysbio?": [51, 55], "biomat": [59], "pathology?": [64],
    }),
    "biotechnology.USC": ("5-30", {
        "bioinf": [5], "biotech?": [6, 12, 17], "biotech": [7, 8, 9, 10, 11],
        "biochem?": [15, 24], "physio": [16], "genetics": [18, 19],
        "genetics?": [20], "biology?": [21, 22, 23], "transport": [27, 28],
    }),
}


def _splitCourses(block, line, text):
    # Códigos abreviados que comparten título en la misma línea.
    if block == "bioengineering.MIT" and 44 <= line <= 47:
        Codes, Title = text.rsplit(" ", 1)
        for s in re.findall(r"\d+\.\w+", Codes):
            yield s + " " + Title
        return
    if block == "bioinformatics.UCSD" and 5 <= line <= 10:
        Prefix, Codes, Title = text.split(" ", 2)
        if line == 10:
            Codes, Title = text[len(Prefix) + 1:].split("* ", 1)
            Codes += "*"
        elif line in (5, 9):
            Codes, Title = text[len(Prefix) + 1:].rsplit(" ", 1)
        for s in re.findall(r"\d+[A-C]?(?:-B(?:-C)?)?\*?", Codes):
            x, *LIST = s.split("-")
            yield f"{Prefix} {x} {Title}"
            for v in LIST:
                yield f"{Prefix} {x[:-1]}{v} {Title}"
        return
    if block == "biotechnology.Rutgers" and 16 <= line <= 18:
        x, y, Title = re.fullmatch(r"(\d+:\d+:\d+)-(\d+) (.+)", text).groups()
        yield x + " " + Title
        yield x.rsplit(":", 1)[0] + ":" + y + " " + Title
        return
    if block == "bioengineering.UF" and " or " in text:
        x, y, a, b = re.fullmatch(r"(\w+ \w+) or (\w+ \w+) (.+) or (.+)", text).groups()
        yield x + " " + a
        yield y + " " + b
        return
    for s in text.split(", or "):
        Pair = re.fullmatch(
            r"([A-Z]{2}\.\d+\.\d+|\d+\.\w+|[A-Z]+ \w+) (?:&|and) "
            r"((?:[A-Z]{2}\.\d+\.|\d+\.|[A-Z]+ )?\d+\w*(?:\[J\])?|16\.C20\[J\]) (.+)", s)
        if not Pair:
            yield s
            continue
        x, y, Title = Pair.groups()
        if y[0].isdigit() and "." not in y:
            y = x.split()[0] + " " + y
        if block == "biotechnology.Northeastern":
            a, b = Title.rsplit(" and ", 1)
        else:
            a, b = Title.split(" and ", 1)
        yield x + " " + a
        yield y + " " + b


def _readCourses(files):
    for FILE in files:
        Block = FILE.stem.replace(".programs.", ".")
        Ranges, Decisions = Reading[Block]
        Lines = set()
        for s in Ranges.split():
            v = s.split("-")
            Lines.update(range(int(v[0]), int(v[-1]) + 1))
        for i, s in enumerate(FILE.read_text().splitlines(), 1):
            s = html.unescape(s.replace("\\", ""))
            if i == 1 or (Block == "bioengineering.MIT" and i == 25):
                Program = s.split("**")[1]
            if i not in Lines:
                continue
            Title, Page = re.fullmatch(r"- (.+?) \[@(\w+)\]", s).groups()
            Title = re.sub(r", [\d.,-]+(?: Units| credits?| CRED| ECTS)?$|, [0-9-]+ credits?(?=, or )", "", Title)
            for Course in dict.fromkeys(_splitCourses(Block, i, Title)):
                LIST = [k for k, v in Decisions.items()
                        if i in v or any(Course.startswith(x + " ") for x in v if isinstance(x, str))]
                Subject = LIST[0] if LIST else ""
                Match = ("doubtful" if Subject.endswith("?") else "sure") if Subject else ""
                yield str(FILE), str(i), Program, Course, Page, Subject.rstrip("?"), Match


def _documents(files, index):
    Pages = defaultdict(set)
    for FILE in files:
        for k in re.findall(r"\[@(\w+)\]", FILE.read_text()):
            Pages[k].add(FILE.name.split(".")[0])
    for k, Books in sorted(Pages.items()):
        if "html" in index[k]["type"]:
            Data = (ARCHIVE / k).read_bytes()
            Doc = BeautifulSoup(Data, "html.parser")
            yield k, Books, Doc, Doc.get_text("\n", strip=True)
        else:
            Text = ARCHIVE / "text" / (k + ".txt")
            yield k, Books, None, Text.read_text() if Text.exists() else ""


def _mentions(documents):
    n = 0
    for k, Books, Doc, Text in documents:
        for s in Text.splitlines():
            if re.search(r"accredit|Society|Association|Institute of", s, re.I):
                n += 1
                yield k, Books, Doc, s.strip()
                if n == 200:
                    return


def _courseUrl(course, links, base):
    # Los códigos cortos de UPC se cotejan con el título completo.
    Code = re.match(
        r"((?:C S|BI-GY|[A-Z]{2,}|Life Sciences|Chemistry) \d+\w*|"
        r"[A-Z]{2}\.\d+\.\d+|\d+\.\w+|\d+:\d+:\d+|[A-Z]+\d+|\d{6,})"
        r"(?:\[J\]|\*)? ", course)
    Title = course[Code.end():] if Code else course
    Key = Code[1].lower() if Code else ""
    Pattern = re.compile(r"(?<!\w)" + re.escape(Key).replace(r"\ ", "[- ]?").replace(":", "[:-]") + r"(?!\w)")
    Candidates = {}
    for Label, Url, Address in links:
        if Key and (Pattern.search(Address) or f"cx{Key}.htm" in Address):
            Rank = 3
        elif Key and Label.removesuffix("[j]") == Key:
            Rank = 2
        elif re.sub(r" (?:\(\d+\)|\d+ ects)$", "", Label) in (Title.lower(), course.lower()):
            Rank = 1
        else:
            continue
        Url = urljoin(base, Url)
        if Url == base:
            return Url
        Candidates[Url] = max(Candidates.get(Url, 0), Rank)
    if not Candidates:
        return ""
    Best = max(Candidates.values())
    LIST = [x for x, v in Candidates.items() if v == Best]
    return LIST[0] if len(LIST) == 1 else ""


def _sources(rows, documents, index):
    with Path("ledgers/hosts.csv").open() as FILE:
        Hosts = {x["host"]: x["access"] for x in csv.DictReader(FILE)}
    Copies = {}
    for FILE in sorted(Path("evidence").glob("*/index.tsv")):
        with FILE.open() as DATA:
            for _, x, _, y, Name, _, _ in csv.reader(DATA, delimiter="\t"):
                Text = FILE.parent / "text" / (Path(Name).stem + ".txt")
                if Text.is_file() and Text.stat().st_size:
                    Copies[x] = Copies[y] = str(Text)
    for k, v in index.items():
        Text = ARCHIVE / "text" / (k + ".txt")
        if not Text.is_file() and "html" in v["type"]:
            Text = ARCHIVE / k
        if Text.is_file() and Text.stat().st_size:
            for x in (v["url"], v["final"]):
                Copies.setdefault(x, str(Text))

    Links = {}
    for k, _, Doc, _ in documents:
        Links[k] = [] if Doc is None else [
            (" ".join(a.get_text(" ", strip=True).lower().split()), a["href"],
             unquote_plus(a["href"]).lower())
            for a in Doc.select("a[href]") if a["href"] and a["href"] != "#"
        ]
    for File, _, Program, Course, Page, Subject, Match in rows:
        if not Subject:
            continue
        Book, _, University, _ = Path(File).name.split(".")
        Url = _courseUrl(Course, links=Links[Page], base=index[Page]["final"])
        Access = Hosts.get(urlsplit(Url).hostname, "")
        yield Subject, Match, Book, University, Program, Course, Page, Url, Access, Copies.get(Url, "") if Url else ""


# Las menciones identifican organismos. Una celda guide vacía no atribuye
# a la entidad una recomendación que la página no hizo.
def _guides(documents):
    Names = {"cs": "Computer Science", "bioengineering": "Bioengineering",
             "biotechnology": "Biotechnology", "bioinformatics": "Bioinformatics"}
    Criteria = {
        "JHU2026h": "General Criteria and Program Criteria for Bioengineering and Biomedical and Similarly Named Engineering Programs",
        "JHU2026l": "General Criteria and the Program Criteria for Computer Science and similarly named computing programs",
        "UF2026i": "General Criteria and the Program Criteria for Biological and Similarly Named Engineering Programs",
        "UCSD2026d": "General Criteria and Program Criteria for Bioengineering and Biomedical Engineering and Similarly Named Engineering Programs",
    }
    for k, Books, Doc, s in _mentions(documents):
        Guide = ""
        if k in Criteria and s.startswith(("The B.S. in Biomedical Engineering degree Program is accredited",
                                          "The Bachelor of Science in Computer Science degree program is accredited",
                                          "The bioengineering (BS), bioengineering: biosystems (BS) and",
                                          "The Biological Engineering BS Program is accredited")):
            Guide = Criteria[k]
            Society = "Computing Accreditation Commission of ABET" if k == "JHU2026l" else "Engineering Accreditation Commission of ABET"
        elif k in ("Stanford2026a", "Stanford2026b") and s.startswith("Stanford University is accredited"):
            Society = "Accrediting Commission of Senior Colleges and Universities of the Western Association of Schools and Colleges"
        elif k == "JHU2026i" and "Regulatory Affairs Professional Society" in s:
            Society = "Regulatory Affairs Professional Society"
        elif k == "UAB2026n" and "Microbial Society" in s:
            Society = "Microbial Society"
        elif k == "UCSD2026f" and "American Chemical Society" in s:
            Society = "American Chemical Society"
        else:
            continue
        if Guide or k.startswith("Stanford"):
            # Un enlace en línea separa el nombre de la comisión de sus criterios.
            s = next(x.get_text(" ", strip=True) for x in Doc.select("p")
                     if x.get_text(" ", strip=True).startswith(s))
        if Society not in s or Guide not in s:
            raise ValueError(k)
        for x in sorted(Books):
            yield Names[x], Society, Guide, "page", k, s

    for x, Society, Guide in (
        ("cs", "ACM, IEEE Computer Society, AAAI", "Computer Science Curricula"),
        ("bioengineering", "ABET", "Criteria for Accrediting Engineering Programs"),
        ("biotechnology", "American Society for Microbiology", "Curriculum Guidelines for Undergraduate Microbiology"),
        ("bioinformatics", "International Society for Computational Biology", "ISCB Competency Framework for Bioinformatics"),
    ):
        yield Names[x], Society, Guide, "memory", "", ""


Files = sorted(Path("_chapters").glob("*.programs.*.md"))
if hashlib.sha256(b"".join(x.read_bytes() for x in Files)).hexdigest() != DIGEST:
    raise ValueError("Cambió un bloque de Programs. Revisar la lectura por renglón.")
with (ARCHIVE / "index.csv").open() as FILE:
    Index = {x["key"]: x for x in csv.DictReader(FILE)}

if sys.argv[1:] == ["read"]:
    Header = "path line program course page subject match"
    Rows = _readCourses(Files)
elif sys.argv[1:] == ["sources"]:
    Header = "subject match book university program course page url host copy"
    Rows = _sources(_readCourses(Files), _documents(Files, Index), Index)
elif sys.argv[1:] == ["guides"]:
    Header = "discipline society guide source page text"
    Rows = _guides(_documents(Files, Index))
else:
    raise SystemExit(__doc__)
print(*Header.split(), sep="\t")
for Row in Rows:
    print(*Row, sep="\t")
