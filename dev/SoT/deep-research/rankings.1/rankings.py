"""Reads the ranking tables of THE and ShanghaiRanking and writes the place of each university of the book.

python3 -I -B rankings.py <root>

It requests the pages of TABLES that evidence/rankings/index.tsv lacks, one attempt per URL, and writes
under <root>/dev/SoT/deep-research/rankings.1/ the file rankings.tsv: one row per university and table
that lists it, with the name, the country and the place as the table prints them. Each table read is
also written whole, one row per line, as evidence/rankings/text/<copy>.rows.txt.
"""
import gzip
import json
import re
import sys
from pathlib import Path

import brotli

TIMES = "https://www.timeshighereducation.com/world-university-rankings/"
SHANGHAI = "https://www.shanghairanking.com"
# Each table: its ranking, its edition, its name, the URL of its page and the copy of that page under raw/.
TABLES = (
    ("THE", "2027", "World University Rankings", TIMES + "latest/world-ranking", "the.html"),
    ("THE", "2026", "Computer Science", TIMES + "2026/subject-ranking/computer-science", "the.cs.html"),
    ("THE", "2026", "Engineering", TIMES + "2026/subject-ranking/engineering", "the.engineering.html"),
    ("THE", "2026", "Life Sciences", TIMES + "2026/subject-ranking/life-sciences", "the.life.html"),
    ("ARWU", "2026", "Academic Ranking of World Universities", SHANGHAI + "/rankings/arwu/2026", "arwu.html"),
    ("ARWU", "2026", "Biomedical Engineering", SHANGHAI + "/rankings/gras/2026/AS0208", "gras.AS0208.html"),
    ("ARWU", "2026", "Biotechnology", SHANGHAI + "/rankings/gras/2026/AS0220", "gras.AS0220.html"),
    ("ARWU", "2026", "Biological Sciences", SHANGHAI + "/rankings/gras/2026/AS0301", "gras.AS0301.html"),
    ("ARWU", "2026", "Human Biological Sciences", SHANGHAI + "/rankings/gras/2026/AS0302", "gras.AS0302.html"),
    ("ARWU", "2026", "Computer Science & Engineering", SHANGHAI + "/rankings/gras/2026/AS0210", "gras.AS0210.html"),
)
# A value of the ShanghaiRanking data file: a literal, or the name of an argument of its function.
TOKEN = r'"(?:[^"\\]|\\.)*"|[\w$.]+'
FIELDS = ("university", "ranking", "edition", "table", "name", "country", "place", "url")
RANKINGS = ("THE", "ARWU")
# The name each ranking prints for a university of the book, by its key in params.yml and in the order of
# RANKINGS; None where no table read of that ranking lists the university.
NAMES = {
    "ASU": ("Arizona State University (Tempe)", "Arizona State University"),
    "UB": ("University of Barcelona", "University of Barcelona"),
    "Berkeley": ("University of California, Berkeley", "University of California, Berkeley"),
    "Brandeis": ("Brandeis University", "Brandeis University"),
    "UNICAN": (None, None),
    "CWRU": ("Case Western Reserve University", "Case Western Reserve University"),
    "Columbia": ("Columbia University", "Columbia University"),
    "UCM": ("Complutense University of Madrid", "Complutense University of Madrid"),
    "Edinburgh": ("University of Edinburgh", "The University of Edinburgh"),
    "UF": ("University of Florida", "University of Florida"),
    "UGR": ("University of Granada", "University of Granada"),
    "Harvard": ("Harvard University", "Harvard University"),
    "JHU": ("Johns Hopkins University", "Johns Hopkins University"),
    "UNL": ("Universidad Nacional del Litoral", None),
    "UMD": ("University of Maryland, College Park", "University of Maryland, College Park"),
    "MIT": ("Massachusetts Institute of Technology", "Massachusetts Institute of Technology"),
    "Northeastern": ("Northeastern University, US", "Northeastern University (Boston)"),
    "NYU": ("New York University (NYU)", "New York University"),
    "OU": ("The Open University", None),
    "OSU": (None, "Oregon State University"),
    "Penn": ("University of Pennsylvania", "University of Pennsylvania"),
    "UPF": ("Pompeu Fabra University", "Pompeu Fabra University"),
    "Purdue": ("Purdue University West Lafayette", "Purdue University, West Lafayette"),
    "Queens": ("Queen’s University", "Queen's University"),
    "UNQ": ("National University of Quilmes", None),
    "Rutgers": ("Rutgers University–New Brunswick", "Rutgers, The State University of New Jersey - New Brunswick"),
    "USC": ("University of Santiago de Compostela", "University of Santiago Compostela"),
    "Stanford": ("Stanford University", "Stanford University"),
    "UAB": ("Universitat Autònoma de Barcelona (UAB)", "Autonomous University of Barcelona"),
    "UAM": ("Autonomous University of Madrid", "Autonomous University of Madrid"),
    "UBA": (None, "University of Buenos Aires"),
    "UCSD": ("University of California, San Diego", "University of California, San Diego"),
    "UCLA": ("University of California, Los Angeles", "University of California, Los Angeles"),
    "UIC": ("Universitat Internacional de Catalunya", None),
    "UIUC": ("University of Illinois at Urbana-Champaign", "University of Illinois Urbana, Champaign"),
    "UNER": (None, None),
    "UOC": ("Open University of Catalonia", None),
    "UPC": ("Universitat Politècnica de Catalunya", "Polytechnic University of Catalonia"),
    "UPM": ("Technical University of Madrid", "Polytechnic University of Madrid"),
    "SouthernCalifornia": ("University of Southern California", "University of Southern California"),
    "UTArlington": ("University of Texas at Arlington", "The University of Texas at Arlington"),
    "UTAustin": ("University of Texas at Austin", "The University of Texas at Austin"),
    "UTHealth": (None, "The University of Texas Health Science Center at Houston"),
    "UW": ("University of Washington", "University of Washington"),
}
# The 2026 subject tables of THE print this university without its initials.
ALSO = {"New York University (NYU)": "New York University"}


def saveCopy(copies, folder, Index, url, name):
    """Requests `url` unless index.tsv has it and returns its copy as text; a host may send it compressed without being asked."""
    try:
        copies.fetch(folder, Index, url, name)
    except UnicodeDecodeError:
        # The copy and its index line are written before the text copy fails on the compressed bytes.
        Index.update(copies.readIndex(folder))
    assert Index[url][0] == "200", (url, Index[url])
    DATA = (folder / "raw" / name).read_bytes()
    if DATA[:2] == b"\x1f\x8b":
        return gzip.decompress(DATA).decode("utf-8")
    try:
        return DATA.decode("utf-8")
    except UnicodeDecodeError:
        return brotli.decompress(DATA).decode("utf-8")


def readTimes(page):
    """Returns the place, the name and the country of each row of a THE table, which its page holds as JSON."""
    DATA = json.loads(re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', page, flags=re.S).group(1))
    return [(x["rank"], x["name"], x["location"]) for x in DATA["props"]["pageProps"]["page"]["rankingsTableConfig"]["rankingsData"]["data"]]


def readShanghai(script):
    """Returns the place, the name and the country of each row of a ShanghaiRanking table from the data file of its page: a function whose arguments are the values its body repeats."""
    Head = re.match(r'__NUXT_JSONP__\("[^"]*", \(function\(([^)]*)\)\{', script)
    assert script.endswith(")));"), script[-40:]
    # The body closes at the brace that returns the depth to zero, outside string literals.
    n = 0
    for Mark in re.finditer(r'"(?:[^"\\]|\\.)*"|[{}]', script[Head.end() - 1:]):
        n += {"{": 1, "}": -1}.get(Mark.group(), 0)
        if n == 0:
            break
    k = Head.end() - 1 + Mark.end()
    assert script[k] == "(", script[k - 20:k + 20]
    # The arguments are split at the commas outside strings, lists and objects.
    Args = script[k + 1:-4]
    Values = []
    i = 0
    for Mark in re.finditer(r'"(?:[^"\\]|\\.)*"|[\[\]{},]', Args):
        s = Mark.group()
        n += {"[": 1, "{": 1, "]": -1, "}": -1}.get(s, 0)
        if s == "," and n == 0:
            Values.append(Args[i:Mark.start()])
            i = Mark.end()
    Values.append(Args[i:])
    Names = Head.group(1).split(",")
    assert len(Names) == len(Values), (len(Names), len(Values))
    Values = dict(zip(Names, Values))
    # The body holds the rows in more than one list; univList has the whole table, in its order.
    Rows = re.findall(rf"ranking:({TOKEN}),univNameEn:({TOKEN}),univUp:(?:{TOKEN}),univLogo:(?:{TOKEN}),region:({TOKEN})", script[script.index("univList:["):k])
    return [tuple(str(json.loads(Values.get(x, x))) for x in ROW) for ROW in dict.fromkeys(Rows)]


def readTables(root):
    """Returns the rows of each table of TABLES, after saving the copies index.tsv lacks, and writes each table as text."""
    sys.path.insert(0, str(root / "scripts" / "lot"))
    import copies
    Folder = root / "evidence" / "rankings"
    Index = copies.readIndex(Folder)
    OUT = {}
    for TABLE in TABLES:
        ranking, _, _, url, name = TABLE
        Page = saveCopy(copies, Folder, Index, url, name)
        if ranking == "ARWU":
            # The page prints its first rows; its own code requests the whole table from this address.
            Address = re.search(r'/_nuxt/static/\d+/rankings/[\w/]+/payload\.js', Page).group()
            name = name.replace(".html", ".payload.js")
            OUT[TABLE] = readShanghai(saveCopy(copies, Folder, Index, SHANGHAI + Address, name))
        else:
            OUT[TABLE] = readTimes(Page)
        (Folder / "text" / (Path(name).stem + ".rows.txt")).write_text("".join("\t".join(x) + "\n" for x in OUT[TABLE]), encoding="utf-8")
    return OUT


def main():
    ROOT = Path(sys.argv[1])
    Labels = dict(re.findall(r"- key: (\w+)\n\s+label: (.+)", (ROOT / "params.yml").read_text(encoding="utf-8").split("chapters:")[0]))
    assert set(Labels) == set(NAMES), set(Labels) ^ set(NAMES)
    Tables = readTables(ROOT)
    Rows = []
    Places = {key: [] for key in Labels}
    for (ranking, edition, table, url, _), Listed in Tables.items():
        for key in Labels:
            name = NAMES[key][RANKINGS.index(ranking)]
            AUX = [x for x in Listed if name and x[1] in (name, ALSO.get(name))]
            assert len(AUX) <= 1, (key, table, AUX)
            Rows += [(key, ranking, edition, table, printed, country, place, url) for place, printed, country in AUX]
            Places[key].append(AUX[0][0] if AUX else "")
    # A name of NAMES that no table prints is a name this script got wrong.
    Found = {(x[0], x[1]) for x in Rows}
    Missing = [(key, x) for key in Labels for x in RANKINGS if NAMES[key][RANKINGS.index(x)] and (key, x) not in Found]
    assert not Missing, Missing
    LOT = ROOT / "dev" / "SoT" / "deep-research" / "rankings.1"
    LOT.mkdir(exist_ok=True)
    (LOT / "rankings.tsv").write_text("".join("\t".join(x) + "\n" for x in [FIELDS] + Rows), encoding="utf-8")
    (LOT / "urls.tsv").write_text("".join("\t".join((f"{x[0]} {x[1]} {x[2]}", x[4], x[3])) + "\n" for x in TABLES), encoding="utf-8")
    AUX = ["| University | " + " | ".join(f"{x[0]} {x[1]} {x[2]}" for x in TABLES) + " |", "|:--|" + "--:|" * len(TABLES)]
    AUX += [f"| {label} | " + " | ".join(Places[key]) + " |" for key, label in Labels.items()]
    (LOT / "places.md").write_text("\n".join(AUX) + "\n", encoding="utf-8")
    print(len(Rows), "rows;", sum(1 for x in Places.values() if not any(x)), "universities in no table")


if __name__ == "__main__":
    main()
