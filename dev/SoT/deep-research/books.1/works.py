"""Inventory the distinct works of the subject bibliographies (books.1, one use).

From the repository root:
    python3 -I -B dev/SoT/deep-research/books.1/works.py . dev/SoT/deep-research/books.1/works.tsv
"""
import re
import sys
from collections import Counter
from pathlib import Path

ROOT_DIR = Path(sys.argv[1])
OUTPUT_PATH = Path(sys.argv[2])

HANDOFF = "dev/handoff/HANDOFF-BOOKS-20261228.md"
TOTAL = 144
COLUMNS = ["subject", "line", "keys", "kind", "work", "match", "author", "title",
           "edition", "publisher", "year", "format", "isbn", "text"]
TYPED = ["kind", "lead", "author", "title", "edition", "publisher", "year", "format"]
PRINTED = ["author", "title", "edition", "publisher", "year", "format"]

# Fields separated by hand from each line, as the line prints them:
# subject|line|kind|lead|author|title|edition|publisher|year|format
# Two printed pieces of one field are joined with "; ". `lead` is the surname of
# the first printed author, given only where two lines print the same title; it
# decides the title match and is not written to works.tsv.
FIELDS = """
programming|1|book||Sweigart|Automate The Boring Stuff With Python|3rd Edition|No Starch Press, Incorporated|2025|
programming|2|book|||Murach’s Python Programming||||
programming|3|book||Cay S. Horstmann|Java For Everyone: Late Objects||||
programming|4|book||Kathy Sierra|Head First Java||||
discrete|1|book|Rosen|Rosen|Discrete Math & Its Appl|8th Edition|Mc Graw Hill Education|2018|Loose-Leaf
discrete|2|book|Rosen|Rosen|Discrete Math & Its Appl|8th Edition|Mc Graw Hill Higher Education (Us)|2018|Ebook (180 Days)
discrete|3|book||Epp|Discrete Mathematics W/Appl|5th Edition|Cengage Learning Us|2019|Ebook (180 Days)
algorithms|1|book||Cormen|Intro To Algorithms|4th Edition|Mit Press|2022|
algorithms|2|link||ERICKSON|||||FREE EBOOK
algorithms|3|book||Erickson|Algorithms||Independently Published|2019|Print Book
theory|1|book|Stallings|Stallings|Cryptography & Network Security|8th Edition|Pearson Education (Us)|2019|Ebook (Lifetime)
theory|2|book|Katz|Katz|Intro To Modern Cryptography|3rd Edition|Crc Press Llc|2020|
theory|3|book|Paar|Paar|Understanding Cryptography|2nd Edition|Springer Berlin / Heidelberg|2024|
networks|1|book||Kurose|Computer Networking|8th Edition|Pearson Education (Us)|2020|Ebook (Lifetime)
databases|1|book|||SQL in 10 Minutes, Sams Teach Yourself|4th Edition|||
databases|2|book|||Murach's SQL Server 2016 for Developers||Mike Murach & Associates||
databases|3|book||Tom White|Hadoop: The Definitive Guide||O'Reilly Media|2015|
software|1|book||Letaw|Handbook Of Software Engineering Methods|2nd Edition|||Ebook - No Cost (Cei); Digital
security|1|book|Stallings|Stallings|Cryptography & Network Security|8th Edition|Pearson Education (Us)|2019|Ebook (Lifetime)
security|2|book|Katz|Katz|Intro To Modern Cryptography|3rd Edition|Crc Press Llc|2020|
security|3|book|Paar|Paar|Understanding Cryptography|2nd Edition|Springer Berlin / Heidelberg|2024|
security|4|book||James Pengelly|The Official CompTIA Security+ Certification Self-Paced Study Guide (Exam SY0-701)||||
security|5|book||Isaca|CISM Review Manual||||
security|6|book||Kevin Cardwell|Building Virtual Pentesting Labs for Advanced Penetration Testing|Second Edition|||
data|1|book|||Data Science Concepts and Techniques with Applications||Springer|2023|
data|2|book||Winston Chang|R Graphics Cookbook: Practical Recipes for Visualizing Data||||
data|3|book||John Jay Hilfiger|Graphing Data with R: An Introduction||||
ai|1|book||Aurélien Géron|Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow: Concepts, Tools, and Techniques to Build Intelligent Systems||||
ai|2|book|||Feature Engineering for Machine Learning||||
ai|3|book|||The Hundred-Page Machine Learning Book||||
ai|4|book|||Deep Learning (Adaptive Computation and Machine Learning series)||||
ai|5|book|||Deep Learning with Python||||
biology|1|book||Lodish, Harvey et al.|Molecular Cell Biology|9th edition|W.H. Freeman|2021|
biology|2|access code||Carolina|Bi 204 Lab Kit Voucher Access Code||||Cei; Digital
biology|3|book||Morris|Bio: How Life Works|4th Edition|||Etext W/4-Term Achieve Access+Student Hb Writing In Bio(Cei); Digital
biology|4|book|Morris|Morris|Biology: How Life Works|4th Edition|Freeman & Company, W. H.|2022|Loose-Leaf
biology|5|book||Lisa Urry, Michael L. Cain, Steven A. Wasserman, Peter V Minorsky and Rebecca Orr|Campbell Biology|12th edition|Pearson||Modified Mastering Biology with Pearson eText --Instant Access
biology|6|book|||Biology: How Life Works||Macmillan|2023|
biology|7|book|||Molecular Biology of the Cell||Norton & Company, Incorporated, W. W.|2014|
biology|8|book||Dalton|Fundamentals Of Cell Biology||||Ebook - No Cost (Cei)
biochem|1|book|Cox|Cox|Lehninger Biochemistry||Freeman & Company, W. H.|2025|Ll
biochem|2|book|Cox|Cox|Lehninger Biochemistry|1st Edition|Macmillan Higher Education|2025|Ebook (180 Days)
biochem|3|book||Nelson|Lehninger Principles Of Biochemistry|8th Edition|Macmillan Higher Education|2021|Ebook (180 Days)
biochem|4|book||Tymoczko, John L. & Berg, Jeremy M|Biochemistry: A Short Course|4th|||
biochem|5|book||Voet, Donald, Voet, Judith G.|Biochemistry||Wiley & Sons, Incorporated, John||
genetics|1|book||Anthony J.F. Griffiths, et al.|Introduction to Genetic Analysis|12th edition|W.H. Freeman & Company|2020|
genetics|2|book|Pierce|Pierce|Genetics|7th Edition|Freeman & Company, W. H.|2019|
genetics|3|book|Pierce|Pierce|Genetics|7th Edition|Macmillan Higher Education|2024|Ebook (180 Days)
genetics|4|book||Klug, Cummings, Spencer|Essentials of Genetics|10th Ed.|||
genetics|5|book|||Biology: How Life Works||Macmillan|2023|
genetics|6|book|||Genetics: From Genes to Genomes||McGraw-Hill Education||
orgchem|1|kit||Swpeet|Organic Chemistry Model Kit (240 Pieces)||||
orgchem|2|book||David R. Klein|Organic Chemistry as a Second Language|5th|||
orgchem|3|book|Klein|David R. Klein|Organic Chemistry as a Second Language: Second Semester Topics|5th|||
orgchem|4|book||Vollhardt, K. Peter C. and Schore, Neil E.|Organic Chemistry Digital Update||Freeman & Company, W. H.||
orgchem|5|book||Vollhardt|Study Guide/Solutions Manual For Organic Chemistry Digital Update||||
orgchem|6|kit||Darling, Steve|Organic Molecular Model Kit||||
orgchem|7|book|VOLLHARDT|VOLLHARDT, K. PETER C. AND SCHORE, NEIL E.|ORGANIC CHEMISTRY||FREEMAN & COMPANY, W. H.||
orgchem|8|book||VOLLHARDT|STUDY GUIDE / SOLUTIONS MANUAL FOR ORGANIC||MACMILLAN PUBLISHERS||
orgchem|9|book|Klein|Klein, David R.|Organic Chemistry As a Second Language : Second Semester Topics||Wiley & Sons, Incorporated, John||
orgchem|10|book|Mcmurry|Mcmurry|Organic Chemistry|10th Edition|Open Stax|2023|Ebook - No Cost (Cei); Digital
anatomy|1|book||Richard Drake, A. Wayne Vogl, Adam W. M. Mitchell|Gray's Anatomy for Students|3rd edition|Churchill Livingstone|2015|
anatomy|2|book||Marios Loukas, R. Shane Tubbs, Peter H. Abrahams, Steven W. Carmichael, Thomas Gest|Gray's Anatomy Review: With Student Consult Online Access|3rd edition|Elsevier|2021|
anatomy|3|book||Wynn Kapit and Lawrence M. Elson|The Anatomy Coloring Book|4th edition|Pearson|2014|
anatomy|4|book||Frank H. Netter|Atlas of Human Anatomy|7th edition|Elsevier|2019|
anatomy|5|book|Tortora|Tortora, G.J. and Nielsen, M.|Principles of Human Anatomy|14th or 15th Edition|John Wiley & Sons|2014|
anatomy|6|book|Tortora|Tortora, G.J. and Nielsen, M.|Principles of Human Anatomy|14th or 15th Edition|John Wiley & Sons|2014|
anatomy|7|book|||Human Anatomy||Pearson|2020|
physio|1|book||Lauralee Sherwood|Human Physiology: From Cells to Systems|9th edition|Cengage Learning|2016|
physio|2|book||BRUCE M. KOEPPEN & BRUCE A. STANTON|BERNE & LEVY PHYSIOLOGY|UPDATED EDITION; 7TH|ELSEVIER||
physio|3|book||David E. Mohrman; Lois Jane Heller|Cardiovascular Physiology|9th|McGraw-Hill|2018|
physio|4|book||Nicholls|From Neuron to Brain|5th Ed.|||
physio|5|book||Squire|Fundamental Neuroscience|4th Ed.|||
physio|6|book||Wallisch|MATLAB for Neuroscientists: An Introduction to Scientific Computing in MATLAB|1st ed.|||
physio|7|book||Eric Kandel|Principles of Neural Science|5th Ed.|||
physio|8|book||Rieke|Spikes: Exploring the Neural Code (Computational Neuroscience)||||
physio|9|book||Stuart Fox, Krista Rompolski|Human Physiology|16th|||
physio|10|book|||Biology: How Life Works||Macmillan|2023|
physio|11|book|||Human Anatomy and Physiology||Pearson|2012|
histopath|1|book||Thomas H. McConnell|The Nature of Disease: Pathology for the Health Professions|2d edition|Wolters Kluwer Health / LWW|2014|
histopath|2|book|Tortora|Tortora, G.J. and Nielsen, M.|Principles of Human Anatomy|14th or 15th Edition|John Wiley & Sons|2017|
histopath|3|book|Braun|Braun|Applied Pathophysiology|3rd Edition|Lippincott Williams & Wilkins|2016|
histopath|4|book|Braun|Braun|Applied Pathophysiology|4th Edition|Lippincott Williams & Wilkins|2022|
histopath|5|book|||Histology: A Text and Atlas: With Correlated Cell and Molecular Biology||||
histopath|6|book|||Junqueira's Basic Histology: Text and Atlas||||
histopath|7|book|||Understanding Pathophysiology||||
biostat|1|book||Susan Holmes & Wolfgang Huber|Modern Statistics for Modern Biology||Cambridge University Press|2019|
biostat|2|book||David Diez, Mine Çetinkaya-Rundel, Christopher Barr|OpenIntro Statistics|4th edition|OpenIntro, Inc.|2019|
biostat|3|book|Wickham|Hadley Wickham & Garrett Grolemund|R for Data Science|2nd edition|O'Reilly Media|2023|
biostat|4|book||James, Witten, Hastie, Tibshirani|Introduction to Statistical Learning||Springer|2023|
biostat|5|book||Mathias Harrer, Pim Cuijpers, Toshi Furukawa, David Ebert|Doing Meta-Analysis with R||Chapman and Hall/CRC|2023|
biostat|6|book||Brigitte Baldi, David S. Moore|Practice of Statistics in the Life Sciences|Fourth Edition; 4th edition|W.H. Freeman|2017|
biostat|7|book||Julie Vu and David Harrington|Introduction to Statistics for the Life and Biomedical Sciences||OpenIntro|2020|
biostat|8|book|Dupont|Dupont WD|Statistical Modeling for Biomedical Researchers|2nd edition|Cambridge University Press|2009|
biostat|9|book||Samuels, Witmer, Schaffner|Statistics for the Life Sciences||||
biostat|10|book||Vickers, Andrew J.|What Is a P-Value Anyway? 34 Stories to Help You Actually Understand Statistics||Pearson Education||
biostat|11|book||Curley JP & Milewski TM|PSY317L Guidebook|||2020|
biostat|12|book||Navarro D|Learning Statistics with R: A Tutorial for Psychology Students and Other Beginners|||2019|
biostat|13|book||Wilke C|Fundamentals of Data Visualization|||2019|
biostat|14|book|Grolemund|Grolemund G & Wickham H|R for Data Science|||2017|
biostat|15|book|Baldi|Baldi, B and Moore DS|The Practice of Statistics in the Life Sciences|4th edition; 3rd edition ok|Freeman|2013|
biostat|16|book|Fisher|Fisher LD and Van Belle G|Biostatistics: A methodology for the Health Sciences||Wiley|1993|
biostat|17|book|Rosner|Rosner B|Fundamentals of Biostatistics|5th ed.|Duxbury Press|1995|
biostat|18|book||Moore DS|Statistics: Concepts and Controversies|4th ed.|WH Freeman and Co.|1997|
biostat|19|book||Michael M, Boyce WT, Wilcox AJ|Biomedical bestiary: An epidemiologic guide to flaws and fallacies in the medical literature||Little, Brown and Co.|1984|
biostat|20|book||Tanur J|Statistics: A guide to the Unknown|||1972|
biostat|21|book||Tufte E|The Visual Display of Quantitative Information|||1983|
biostat|22|book|Baldi|Baldi, B and Moore DS|The Practice of Statistics in the Life Sciences|4th edition|H. Freeman & Co.|2018|
biostat|23|book||Vittinghoff E, Glidden DV, Shiboski SC, McCulloch CE|Regression Methods in Biostatistics: Linear, Logistic, Survival, and Repeated Measures Models|2nd edition|Springer|2012|
biostat|24|book|Dupont|Dupont, WD|Statistical Modeling for Biomedical Researchers|2nd edition|Cambridge|2009|
biostat|25|book|van Belle|van Belle G, Fisher L, Heagerty P, Lumley T|Biostatistics: A Methodology for the Health Sciences|2nd edition|Wiley|2004|
biostat|26|book||Ramsey FL and Schafer DW|The Statistical Sleuth: A course in Methods of Data Analysis|2nd edition|Duxbury|2002|
biostat|27|book||Kleinbaum DG|Applied Regression Analysis and Other Multivariable Methods|5th edition|Cengage Learning|2013|
biostat|28|book|Rosner|Rosner B|Fundamentals of biostatistics||||
biostat|29|book||Moore DS and McCabe GP|Introduction to the Practice of Statistics|7th edition|W.H. Freeman & Co.|2010|
biostat|30|book||Weisberg|Applied linear regression|4th edition|John Wiley & Sons, Inc.|2013|
biostat|31|book||Kleinbaum and Klein|Logistic Regression: A Self-Learning Text|Third Edition|Springer|2010|
biostat|32|book||Kleinbaum and Klein|Survival Analysis: A Self-Learning Text|Third Edition|Springer|2012|
biostat|33|book||Agresti|(Introduction to) Categorical Data Analysis||Wiley|2012 (2007)|
biostat|34|book||Collett|Modelling Binary Data|2nd edition|Chapman and Hall|2003|
biostat|35|book||Collett|Modelling Survival Data in Medical Research|3rd Edition|Chapman and Hall|2014|
biostat|36|book|Dupont|Dupont|Statistical Modeling for Biomedical Researchers|2nd edition|Cambridge|2009|
biostat|37|book||Hosmer, Lemeshow and Sturdivant|Applied Logistic Regression|3rd edition|Wiley|2009|
biostat|38|book||Hosmer, Lemeshow and May|Applied Survival Analysis|2nd edition|Wiley|2008|
biomech|1|book||C.R. Jacobs, H. Huang, R.Y. Kwon|Introduction to Cell Mechanics and Mechanobiology|||2012|
biomech|2|book||D. Boal|Mechanics of the Cell|||2001|
biomech|3|book||J.D. Humphrey and S.L. O'Rourke|An Introduction to Biomechanics|||2015|
biomat|1|book||Saltzman|Biomedical Engineering: Bridging Medicine and Technology||Cambridge Texts||
biomat|2|book||Hasan|Tissue engineering for artificial organs: regenerative medicine, smart diagnostics and personalised medicine||Wiley-VCH||
biomat|3|book||Buddy D. Ratner|Biomaterials: An introduction to Materials in Medicine|Second edition|Academic Press||
signals|1|book||Weir & Abrahams|Imaging Atlas of Human Anatomy||Elsevier||
signals|2|book||Douglas B. Murphy|Fundamentals of Light Microscopy and Electronic Imaging|2nd|Wiley-Blackwell||
signals|3|book||Andrew G. Webb|Introduction to Biomedical Imaging|1st|Wiley-IEEE Press||
signals|4|book||Jerrold T. Bushberg|The Essential Physics of Medical Imaging|Third Edition|LWW||
signals|5|book||Robert Brown, Yu-Chung Cheng, Mark Haacke, Michael Thompson, Ramesh Venkatesan|Magnetic Resonance Imaging: Physical Principles and Sequence Design|2nd Edition|Wiley|2014|
signals|6|book||Dwight Nishimura|Principles of Magnetic Resonance Imaging|1.2 Edition|Lulu.com|2016|
signals|7|book||H.K. Huang|PACS and Imaging Informatics|2nd edition|Wiley & Sons|2010|
transport|1|book||Charles Kittel|Introduction to Solid State Physics|8th Edition|||
transport|2|book||Timothy S Fisher|Thermal Energy at the Nanoscale||||
bioinf|1|book||Model, Mitchell L.|Bioinformatics programming using Python||O'Reilly|2010|
bioinf|2|book||Antao, Tiago|Bioinformatics with Python Cookbook :use modern Python libraries and applications to solve real-world computational biology problems||Packt Publishing|2022|
bioinf|3|book||Lin, Johnny Wei-Bing|An introduction to Python programming for scientists and engineers||Cambridge University Press|2022|
bioinf|4|book||Youens-Clark, Ken|Mastering Python for bioinformatics :how to write flexible, documented, tested Python code for research computing||O'Reilly Media, Incorporated|2021|
bioinf|5|book||Bassi, Sebastian|Python for bioinformatics||Chapman and Hall/CRC|2017|
"""

ITEM = re.compile(r"^- (.*) \[(@[^\]]+)\]$")
ISBN = re.compile(r"ISBN(?:-13)?(?:\s*/\s*ASIN)?(?:\s+No\.)?\s*:?\s*([0-9A-Z][0-9A-Z-]*[0-9A-Z])")
ROW = re.compile(r"^\| (\w+) \| \d+ \| \d+ \| (\d+) \|$")
WORD = re.compile(r"\w+")


def normalTitle(title):
    return " ".join(WORD.findall(title.lower()))


def linkOf(x, y):
    """Why two rows are one work: a shared printed ISBN, else the same title and lead."""
    if (set(x["isbn"].split(";")) & set(y["isbn"].split(";"))) - {""}:
        return "isbn"
    if x["lead"] and x["lead"].lower() == y["lead"].lower() and normalTitle(x["title"]) == normalTitle(y["title"]):
        return "title"
    return ""


def findRoot(parent, i):
    while parent[i] != i:
        i = parent[i]
    return i


def isValidIsbn(s):
    if re.fullmatch(r"\d{9}[\dX]", s):
        return sum((10 - i) * (10 if v == "X" else int(v)) for i, v in enumerate(s)) % 11 == 0
    if re.fullmatch(r"\d{13}", s):
        return sum((3 if i % 2 else 1) * int(v) for i, v in enumerate(s)) % 10 == 0
    return False


def isbnThirteen(s):
    s = "978" + s[:9]
    return s + str(-sum((3 if i % 2 else 1) * int(v) for i, v in enumerate(s)) % 10)


Expected = {}
for s in (ROOT_DIR / HANDOFF).read_text(encoding="utf-8").splitlines():
    AUX = ROW.match(s)
    if AUX:
        Expected[AUX[1]] = int(AUX[2])

Typed = {}
for s in FIELDS.strip().splitlines():
    LIST = s.split("|")
    if len(LIST) != 2 + len(TYPED):
        sys.exit(f"malformed field row: {s}")
    Typed[(LIST[0], LIST[1])] = dict(zip(TYPED, LIST[2:]))

Rows = []
for s in Expected:
    FILE = ROOT_DIR / "_chapters" / f"{s}.bibliography.md"
    if not FILE.exists():
        continue
    for i, x in enumerate(FILE.read_text(encoding="utf-8").splitlines(), start=1):
        AUX = ITEM.match(x)
        if AUX is None or (s, str(i)) not in Typed:
            sys.exit(f"{s}:{i}: not an item or without typed fields: {x}")
        Rows.append({"subject": s, "line": str(i), "raw": x, "text": AUX[1],
                     "keys": ";".join(k.removeprefix("@") for k in AUX[2].split("; ")),
                     "isbn": ";".join(v.replace("-", "") for v in ISBN.findall(AUX[1])),
                     **Typed.pop((s, str(i)))})
if Typed:
    sys.exit(f"typed fields without a line: {sorted(Typed)}")

Parent = list(range(len(Rows)))
for i in range(len(Rows)):
    for j in range(i):
        if linkOf(Rows[i], Rows[j]):
            Parent[findRoot(Parent, i)] = findRoot(Parent, j)
Work = {}
for i, x in enumerate(Rows):
    x["work"] = Work.setdefault(findRoot(Parent, i), f"w{len(Work) + 1:03d}")
for i, x in enumerate(Rows):
    LIST = [linkOf(x, y) for j, y in enumerate(Rows) if j != i and y["work"] == x["work"]]
    x["match"] = "isbn" if "isbn" in LIST else "title" if "title" in LIST else ""

OUTPUT_PATH.write_text("".join("\t".join(r) + "\n" for r in [COLUMNS] + [[x[k] for k in COLUMNS] for x in Rows]),
                       encoding="utf-8")

Table = [s.split("\t") for s in OUTPUT_PATH.read_text(encoding="utf-8").splitlines()]
Header = Table.pop(0)
Checks = {}
Checks["144 filas de 14 columnas con el encabezado"] = (
    ([] if Header == COLUMNS else ["encabezado"]) + ([] if len(Table) == TOTAL else [f"{len(Table)} filas"])
    + [f"fila {i + 2}: {len(r)} columnas" for i, r in enumerate(Table) if len(r) != len(COLUMNS)])
Table = [dict(zip(Header, r)) for r in Table]
AUX = Counter((r["subject"], r["line"]) for r in Table)
Checks["cada par subject y line una sola vez"] = [f"{s}:{i} x{n}" for (s, i), n in AUX.items() if n > 1]
Raw = {(x["subject"], x["line"]): x["raw"] for x in Rows}
Checks["text y keys rehacen el renglón de su archivo"] = [
    f"{r['subject']}:{r['line']}" for r in Table
    if "- " + r["text"] + " [" + "; ".join("@" + k for k in r["keys"].split(";")) + "]" != Raw.get((r["subject"], r["line"]))]
Checks["cada valor de isbn está en text"] = [
    f"{r['subject']}:{r['line']} {v}" for r in Table for v in filter(None, r["isbn"].split(";"))
    if v not in r["text"].replace("-", "")]
Checks["un valor de isbn por cada ISBN impreso"] = [
    f"{r['subject']}:{r['line']}" for r in Table if r["text"].count("ISBN") != len(list(filter(None, r["isbn"].split(";"))))]
AUX = Counter(r["subject"] for r in Table)
Checks["filas por materia iguales a la tabla del relevo"] = (
    ([] if len(Expected) == 28 and sum(Expected.values()) == TOTAL else [f"tabla: {len(Expected)} materias"])
    + [f"{s}: {AUX.get(s, 0)} filas, tabla {n}" for s, n in Expected.items() if AUX.get(s, 0) != n]
    + [p.name for p in (ROOT_DIR / "_chapters").glob("*.bibliography.md")
       if p.name.removesuffix(".bibliography.md") not in Expected])
Assembled = []
Checks["cada campo impreso sale de text"] = []
for r in Table:
    for k in PRINTED:
        for v in filter(None, r[k].split("; ")):
            if v in r["text"]:
                continue
            if set(WORD.findall(v)) <= set(WORD.findall(r["text"])):
                Assembled.append(f"{r['subject']}:{r['line']} {k}")
            else:
                Checks["cada campo impreso sale de text"].append(f"{r['subject']}:{r['line']} {k}: {v}")
Checks["lead es del autor y está donde dos títulos con autor son iguales"] = [
    f"{x['subject']}:{x['line']}" for x in Rows
    if x["lead"] and not set(WORD.findall(x["lead"].lower())) <= set(WORD.findall(x["author"].lower()))] + [
    f"{y['subject']}:{y['line']} {x['subject']}:{x['line']}" for i, x in enumerate(Rows) for y in Rows[:i]
    if x["title"] and normalTitle(x["title"]) == normalTitle(y["title"]) and x["author"] and y["author"]
    and not (x["lead"] and y["lead"])]
for label, problems in Checks.items():
    print(("FAIL " if problems else "OK   ") + label + (": " + "; ".join(problems[:6]) if problems else ""))
print("campos armados con palabras no contiguas:", ", ".join(Assembled) or "ninguno")

print("\nmateria filas obras no-libro")
for s in Expected:
    LIST = [x for x in Rows if x["subject"] == s]
    if LIST:
        print(s, len(LIST), len({x["work"] for x in LIST if x["kind"] == "book"}), sum(x["kind"] != "book" for x in LIST))
print("total", len(Rows), len({x["work"] for x in Rows if x["kind"] == "book"}), sum(x["kind"] != "book" for x in Rows))
print("no-libro:", ", ".join(f"{x['subject']}:{x['line']} {x['kind']}" for x in Rows if x["kind"] != "book"))

print("\nobras de más de un renglón")
Groups = {}
for x in Rows:
    Groups.setdefault(x["work"], []).append(x)
for w, LIST in Groups.items():
    if len(LIST) > 1:
        print(w, "/".join(sorted({x["match"] for x in LIST})), " ".join(f"{x['subject']}:{x['line']}" for x in LIST),
              "|", LIST[0]["title"], "| varias materias" if len({x["subject"] for x in LIST}) > 1 else "")

print("\nmismo título, obras distintas")
Seen = set()
for i, x in enumerate(Rows):
    for y in Rows[:i]:
        if x["title"] and normalTitle(x["title"]) == normalTitle(y["title"]) and x["work"] != y["work"] \
                and (y["work"], x["work"]) not in Seen:
            Seen.add((y["work"], x["work"]))
            print(f"{y['subject']}:{y['line']} ({y['author'] or 'sin autor'}) {x['subject']}:{x['line']}"
                  f" ({x['author'] or 'sin autor'}) | {x['title']}")

print("\nISBN")
Printed = {}
for x in Rows:
    for v in filter(None, x["isbn"].split(";")):
        Printed.setdefault(v, []).append(f"{x['subject']}:{x['line']}")
print("renglones con ISBN:", sum("ISBN" in x["text"] for x in Rows), "| valores distintos:", len(Printed),
      "| renglones con más de una cita:", sum(";" in x["keys"] for x in Rows))
for v, LIST in Printed.items():
    if not isValidIsbn(v):
        print("no válido por forma o dígito de control:", v, " ".join(LIST))
AUX = [v for v in Printed if len(v) == 10 and isValidIsbn(v)]
for v in AUX:
    if isbnThirteen(v) in Printed:
        print("ISBN-10", v, " ".join(Printed[v]), "= ISBN-13", isbnThirteen(v), " ".join(Printed[isbnThirteen(v)]))
print("ISBN-10 sin su ISBN-13 en ningún renglón:", sum(isbnThirteen(v) not in Printed for v in AUX), "de", len(AUX))

sys.exit(1 if any(Checks.values()) else 0)
