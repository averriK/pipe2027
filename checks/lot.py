"""Checks a step 2 lot against the saved text of its source pages.

Block form of each candidate, one definition per cited key, every quote in the page of each key of its
line, and every element of a course bullet in the page of at least one of its keys.
"""
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
LOT = ROOT / sys.argv[2]
COPIES = ROOT / sys.argv[3]

# A citation key is the key of its university, the year and letters; the entries of a
# university are in bib/<university>.bib.
KEY = r"@(([A-Za-z]+)\d{4}[a-z]+)"


def readEntries(path):
    return re.findall(r"^@\w+\{(\w+),.*?^\s*url\s*=\s*\{(.*?)\}", path.read_text(encoding="utf-8"), flags=re.M | re.S)


def flat(s):
    return " ".join(s.split())


def main():
    Candidates = {FILE.name: FILE.read_text(encoding="utf-8") for FILE in sorted((LOT / "_chapters").glob("*.md"))}
    Bibs = sorted({ROOT / "bib" / f"{x}.bib" for text in Candidates.values() for _, x in re.findall(KEY, text)})
    Entries = [x for FILE in Bibs if FILE.exists() for x in readEntries(FILE)] + readEntries(LOT / "references.add.bib")
    Defined = [k for k, _ in Entries]
    Urls = dict(Entries)
    Texts = {}
    for s in (COPIES / "index.tsv").read_text(encoding="utf-8").splitlines():
        Fields = s.split("\t")
        FILE = COPIES / "text" / (Path(Fields[4]).stem + ".txt")
        if FILE.exists():
            Texts[Fields[1]] = Texts[Fields[3]] = flat(FILE.read_text(encoding="utf-8"))

    Counts = {"quotes": 0, "elements": 0, "failures": 0}
    for name, text in Candidates.items():
        for i, s in enumerate(text.splitlines(), start=1):
            OUT = []
            if s.startswith(("|", "#", ":::")) or re.match(r"\s+[-*+] ", s):
                OUT.append("FORM")
            if (s.startswith("- ") or '"' in s) and not re.search(r"\[@[^\]]+\]$", s):
                OUT.append("NO-KEY")
            Keys = [k for k, _ in re.findall(KEY, s)]
            OUT += [f"KEY {k} defined {Defined.count(k)} times" for k in Keys if Defined.count(k) != 1]
            Pages = {k: Texts.get(Urls.get(k)) for k in Keys}
            OUT += [f"NO-COPY {k}" for k, text in Pages.items() if text is None]
            Pages = {k: text for k, text in Pages.items() if text is not None}

            Quotes = [flat(x) for x in re.findall(r'"([^"]+)"', s)]
            Counts["quotes"] += len(Quotes)
            OUT += [f"QUOTE not in {k}: {x[:70]}" for x in Quotes for k, text in Pages.items() if x not in text]

            if s.startswith("- ") and not Quotes:
                LIST = re.split(r", | \(|\)", re.sub(r"\s*\[@[^\]]+\]$", "", s[2:]))
                code = " ".join(LIST[0].split()[:2])
                LIST = [code, LIST[0][len(code):].strip()] + LIST[1:]
                LIST = [x.strip() for x in LIST if x.strip()]
                Counts["elements"] += len(LIST)
                OUT += [f"ELEMENT in no page: {x}" for x in LIST if not any(x.lower() in text.lower() for text in Pages.values())]

            Counts["failures"] += len(OUT)
            for x in OUT:
                print(f"{name}:{i}", x)
    print(Counts)


main()
