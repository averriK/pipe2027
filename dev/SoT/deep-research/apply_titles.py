"""Applies the title corrections of dev/SoT/deep-research/TITLES.audit.md to the registry and the blocks.

python3 -I -B apply_titles.py <root>

A route takes the name its page prints; the script stops, and writes nothing, if a new name is in none of
the saved copies of the pages its group cites.
"""
import importlib.util
import re
import sys
from pathlib import Path

CITE = r"\[[^\]]*(?<!\\)@[^\]]*\]"
KEY = r"(?<!\\)@([\w:.-]+)"
BOLD = r"\*\*(.+)\*\*"
# The title a route has in its block and the name of the unit or of the program as its page prints it.
ROUTES = {
    "degrees.CWRU": {"MS in Biomedical Engineering (Online)": "Biomedical Engineering, MS"},
    "degrees.Columbia": {"M.S. in Biomedical Engineering through CVN": "Biomedical Engineering"},
    "degrees.Edinburgh": {"Online master's in Data Science for Health and Social Care": "MSc Data Science for Health and Social Care"},
    "degrees.Harvard": {"Harvard Extension School Master of Liberal Arts in Biology or Biotechnology": "Graduate Degrees &amp; Master&rsquo;s Programs"},
    "degrees.JHU": {"MS in Applied Biomedical Engineering": "Applied Biomedical Engineering"},
    "degrees.NYU": {"MS in Bioinformatics": "Bioinformatics (MS)"},
    "degrees.Northeastern": {"MS in Bioinformatics (Online)": "MS Bioinformatics"},
    "degrees.Purdue": {"Online MS in Biomedical Engineering": "Online Master's in Biomedical Engineering"},
    "degrees.SouthernCalifornia": {"MS in Biomedical Engineering through DEN@Viterbi": "MS in Biomedical Engineering"},
    "degrees.Stanford": {"MS in Biomedical Data Science, Honors Cooperative Program (HCP)": "MS in Biomedical Data Science"},
    "degrees.UIUC": {"Online M.Eng. in Bioengineering": "M.Eng. in Bioengineering"},
    "degrees.UMD": {"M.Eng. in Bioengineering": "Bioengineering, Master of Engineering (M.Eng.)"},
    "degrees.UTArlington": {"MS in Biology, non-thesis": "MS in Biology"},
    "degrees.UTAustin": {"MS in Computer Science, Data Science or Artificial Intelligence": "Computer &amp; Data Science Online"},
    "graduate.Columbia": {"Nondegree courses of Columbia Video Network (CVN)": "Columbia Video Network"},
    "graduate.Harvard": {"Harvard Extension School graduate certificates in Bioinformatics and Topics in Biomedical Science": "Graduate Certificates"},
    "graduate.JHU": {"Engineering for Professionals, Special Student": "Engineering for Professionals",
                     "Advanced Academic Programs, non-degree student": "Advanced Academic Programs",
                     "Bloomberg School of Public Health, certificate as a non-degree student": "Bloomberg School of Public Health"},
    "graduate.NYU": {"Visiting or non-degree registration": "Visiting/Non-Degree Student"},
    "graduate.Northeastern": {"Special student (nondegree)": "Special Student"},
    "graduate.Purdue": {"Online non-degree, course only": "Non-Degree Applications: Course Only"},
    "graduate.Stanford": {"Graduate Certificate in Biomedical Data Science": "Biomedical Data Science Certificate"},
    "graduate.UF": {"UF Medical Sciences Online, non-degree": "UF Medical Sciences Online", "Single courses of UF EDGE": "UF EDGE"},
    "graduate.UTAustin": {"Texas Engineering Executive Education, single graduate courses as a non-degree student": "Texas Engineering Executive Education"},
    "graduate.UTHealth": {"McWilliams School of Biomedical Informatics, non-degree graduate courses": "McWilliams School of Biomedical Informatics"},
    "open.ASU": {"ASU Online, nondegree admission": "ASU Online", "Universal Learner Courses, per course": "Universal Learner Courses"},
    "open.Harvard": {"Harvard Extension School course registration": "Harvard Extension School",
                     "Harvard Summer School courses for adult and college students": "Summer Courses for Adult and College Students"},
    "open.JHU": {"School of Nursing, Online Prerequisites for Health Professions": "Online Prerequisites for Health Professions",
                 "Engineering for Professionals, Visiting Special Student": "Engineering for Professionals"},
    "open.OSU": {"Nondegree enrollment in Ecampus courses": "Ecampus"},
    "open.Penn": {"Penn LPS Online, individual online courses": "Penn LPS Online"},
    "open.Queens": {"Online Bachelor of Health Sciences, non-degree interest student": "Online Bachelor of Health Sciences"},
    "open.UCSD": {"Extended Studies, open enrollment in online 400-series courses": "Extended Studies"},
    "open.UF": {"College of Medicine, nondegree enrollment": "College of Medicine", "Non-degree application for semester courses": "Non-Degree Application"},
    "open.UIUC": {"Grainger Engineering Online, non-degree registration": "Grainger College of Engineering",
                  "Illinois Online, campus-wide non-degree registration": "Illinois Online",
                  "Online MCS courses, non-degree enrollment": "MCS Online"},
    "open.UTAustin": {"University Extension, open enrollment": "University Extension"},
}
# Two groups of one unit that differ by a series of courses are one group under the name of the unit.
MERGED = {"open.Berkeley": "UC Berkeley Extension", "open.UCLA": "UCLA Extension"}
# The groups of the block of Washington, by the words its items open with.
SPLIT = (("Graduate Non-Matriculated", ("Graduate Non-Matriculated", "GNM", "Pharmaceutical Bioengineering")),
         ("Certificate in Basic Bioscience", ("Basic Bioscience",)),
         ("Certificate in Applied Biostatistics", ("Applied Biostatistics",)))
REGISTRY = (("    - key: routes\n      title: Routes\n", "    - key: routes\n      title: Enrollment\n"),
            ("      - key: open\n        title: Open\n", "      - key: open\n        title: Open Enrollment\n"),
            ("      - key: graduate\n        title: Graduate\n", "      - key: graduate\n        title: Non-Degree Graduate Study\n"),
            ("    - key: transport\n      title: Transport\n", "    - key: transport\n      title: Transport Phenomena\n"))
LABELS = (("Required", "Required Courses"), ("Elective groups", "Electives"))
CAREERS = ("bioengineering", "biotechnology", "bioinformatics", "cs")
DEGREE = "Bachelor of Science in Biological Engineering"


def main():
    ROOT = Path(sys.argv[1])
    Spec = importlib.util.spec_from_file_location("lines", ROOT / "checks" / "lines.py")
    Checks = importlib.util.module_from_spec(Spec)
    Spec.loader.exec_module(Checks)
    readKeys = Checks.openCopies(ROOT)
    OUT = {}

    for name, Names in ROUTES.items():
        FILE = ROOT / "_chapters" / f"routes.{name}.md"
        Lines = FILE.read_text(encoding="utf-8").split("\n")
        for old, new in Names.items():
            assert Lines.count(f"**{old}**") == 1, (name, old)
            Lines[Lines.index(f"**{old}**")] = f"**{new}**"
        OUT[FILE] = "\n".join(Lines)

    for name, new in MERGED.items():
        FILE = ROOT / "_chapters" / f"routes.{name}.md"
        Lines = FILE.read_text(encoding="utf-8").split("\n")
        IDX = [i for i, s in enumerate(Lines) if re.fullmatch(BOLD, s)]
        assert len(IDX) == 2 and not Lines[IDX[1] - 1] and not Lines[IDX[1] + 1], name
        Lines[IDX[0]] = f"**{new}**"
        del Lines[IDX[1] - 1:IDX[1] + 2]
        OUT[FILE] = "\n".join(Lines)

    FILE = ROOT / "_chapters" / "routes.graduate.UW.md"
    Lines = FILE.read_text(encoding="utf-8").split("\n")
    Items = [s for s in Lines if s.startswith("- ")]
    assert re.fullmatch(BOLD, Lines[0]) and [s for s in Lines[1:] if s and not s.startswith("- ")] == [], Lines[:3]
    Groups = [(title, [s for s in Items if s[2:].startswith(Opens)]) for title, Opens in SPLIT]
    assert sorted(s for _, x in Groups for s in x) == sorted(Items), "an item of Washington is in no group or in two"
    OUT[FILE] = "\n\n".join(f"**{title}**\n\n" + "\n".join(x) for title, x in Groups) + "\n"

    # A new name of a route is in a saved copy of a page its group cites, unless the group has no readable copy.
    Unprinted = []
    for FILE, text in OUT.items():
        title = None
        Keys = {}
        for s in text.split("\n"):
            Title = re.fullmatch(BOLD, s)
            if Title:
                title = Title.group(1)
            elif title:
                Keys.setdefault(title, []).extend(k for x in re.findall(CITE, s) for k in re.findall(KEY, x))
        for title, AUX in Keys.items():
            Lower, _, _ = readKeys(list(dict.fromkeys(AUX)))
            if Lower and not Checks.isPrinted(Checks.readText(title), Lower):
                Unprinted.append((FILE.name, title))
    assert not Unprinted, Unprinted

    FILE = ROOT / "params.yml"
    text = FILE.read_text(encoding="utf-8")
    for old, new in REGISTRY:
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    OUT[FILE] = text

    Counts = dict.fromkeys(LABELS, 0)
    for FILE in sorted(x for k in CAREERS for x in (ROOT / "_chapters").glob(f"{k}.programs.*.md")):
        text = FILE.read_text(encoding="utf-8")
        for old, new in LABELS:
            text, n = re.subn(rf"^\*\*{old}\*\*$", f"**{new}**", text, flags=re.M)
            Counts[(old, new)] += n
        OUT[FILE] = text

    FILE = ROOT / "_chapters" / "bioengineering.programs.Harvard.md"
    assert OUT[FILE].count("**Biomedical Engineering (A.B.)**") == 1
    OUT[FILE] = OUT[FILE].replace("**Biomedical Engineering (A.B.)**", "**Biomedical Engineering**")
    FILE = ROOT / "_chapters" / "bioengineering.programs.UF.md"
    OUT[FILE], n = re.subn(rf"^\*\*{DEGREE}; specialization: Biosystems Engineering\*\*( {CITE})$",
                           rf"**{DEGREE}**\1\n\nSpecialization: Biosystems Engineering\1", OUT[FILE], flags=re.M)
    assert n == 1, "Florida"

    for FILE, text in OUT.items():
        FILE.write_text(text, encoding="utf-8")
    print(len(OUT), "files written;", sum(len(x) for x in ROUTES.values()), "route titles renamed,", len(MERGED), "pairs merged, Washington in", len(SPLIT), "groups;", {k[1]: v for k, v in Counts.items()})


if __name__ == "__main__":
    main()
