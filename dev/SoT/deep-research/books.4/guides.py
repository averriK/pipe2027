"""Reads the book list of each guide of UAB that the list of sources assigns to a subject.

python3 -I -B dev/SoT/deep-research/books.4/guides.py <root>

It requests nothing: a guide is its saved copy in the source registry, read as checks/lines.py reads it. The
guides are the rows of dev/SoT/deep-research/books.3/sources.tsv that have a copy of UAB. It writes read.tsv
beside itself, one row for each line a guide prints between its headings Bibliografía and Software: the subject
and the match of the guide, its page, its course, the number of the line in the text of the page and the line.
"""
import csv
import sys
from pathlib import Path

FOLDER = Path(__file__).parent


def main():
    ROOT = Path(sys.argv[1])
    sys.path.insert(0, str(ROOT / "checks"))
    import lines
    with open(ROOT / "dev/SoT/deep-research/books.3/sources.tsv", encoding="utf-8", newline="") as stream:
        Guides = [ROW for ROW in csv.DictReader(stream, delimiter="\t", quoting=csv.QUOTE_NONE) if ROW["university"] == "UAB" and ROW["copy"]]
    with open(FOLDER / "read.tsv", "w", encoding="utf-8", newline="") as stream:
        # A line is written as the guide prints it, double quotes included: nothing is quoted or escaped.
        OUT = csv.writer(stream, delimiter="\t", quoting=csv.QUOTE_NONE, quotechar=None, lineterminator="\n")
        OUT.writerow(["subject", "match", "page", "course", "line", "text"])
        for ROW in Guides:
            Lines = [" ".join(s.split()) for s in lines.readPage(ROOT / ROW["copy"], "utf-8").split("\n")]
            i = Lines.index("Bibliografía")
            for n in range(i + 1, Lines.index("Software", i)):
                if Lines[n]:
                    OUT.writerow([ROW["subject"], ROW["match"], ROW["page"], ROW["course"], n + 1, Lines[n]])
    print(len(Guides), "guides")


if __name__ == "__main__":
    main()
