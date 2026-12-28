"""Writes books.tsv, the registry of the books of each subject, from the bibliographies of _chapters/.

python3 -I -B dev/SoT/deep-research/recut/registry.py <root> <works.tsv>

One row for each book of a subject and page that lists it: the subject, the work, its reference (author, title,
edition, publisher, year and ISBN) and, as evidence, the key of the page and the text the page prints. The
fields of a line come from <works.tsv>, the inventory of dev/SoT/deep-research/books.1/, which copies them from
the text of the line; a line the inventory does not hold gets an empty reference and a work of its own. A line
that is not a book is left out and printed. The reference of a work is that of its line with the latest year: a
field that line lacks comes from another line of the work, and its ISBN only from a line of the same edition.

It runs once: it stops if books.tsv exists.
"""
import csv
import re
import sys
from pathlib import Path

CITE = r"\s*\[[^\]]*(?<!\\)@[^\]]*\]$"
KEY = r"(?<!\\)@([\w:.-]+)"
FIELDS = ("subject", "work", "author", "title", "edition", "publisher", "year", "isbn", "page", "text")
REFERENCE = ("author", "title", "edition", "publisher", "year", "isbn")
# The fields of a reference that do not change with the edition.
SHARED = ("author", "title", "publisher")


def main():
    ROOT = Path(sys.argv[1])
    Target = ROOT / "books.tsv"
    if Target.exists():
        sys.exit("registry: books.tsv exists")
    with open(sys.argv[2], encoding="utf-8", newline="") as stream:
        Works = {(ROW["subject"], int(ROW["line"])): ROW for ROW in csv.DictReader(stream, delimiter="\t", quoting=csv.QUOTE_NONE)}
    with open(ROOT / "courses.tsv", encoding="utf-8", newline="") as stream:
        Subjects = list(dict.fromkeys(ROW["chapter"] for ROW in csv.DictReader(stream, delimiter="\t", quoting=csv.QUOTE_NONE)))
    Lines = []
    n = 0
    for subject in Subjects:
        FILE = ROOT / "_chapters" / f"{subject}.bibliography.md"
        if not FILE.exists():
            continue
        for i, s in enumerate(FILE.read_text(encoding="utf-8").splitlines(), start=1):
            text = re.sub(CITE, "", s[2:])
            ROW = Works.get((subject, i))
            if ROW is None:
                n += 1
                ROW = dict.fromkeys(REFERENCE, "") | {"kind": "book", "work": f"n{n:03d}", "text": text}
            if ROW["text"] != text:
                sys.exit(f"registry: line {i} of {FILE.name} is not the line of the inventory")
            if ROW["kind"] != "book":
                print("not a book:", subject, i, text)
                continue
            Lines.append((subject, ROW, re.findall(KEY, re.search(CITE, s).group(0)), text))

    References = {}
    for work in dict.fromkeys(ROW["work"] for _, ROW, _, _ in Lines):
        Mine = [ROW for _, ROW, _, _ in Lines if ROW["work"] == work]
        Lead = max(Mine, key=lambda ROW: (int(ROW["year"]) if ROW["year"].isdigit() else 0, sum(1 for x in REFERENCE if ROW[x])))
        OUT = {x: Lead[x] for x in REFERENCE}
        for x in SHARED:
            if not OUT[x]:
                OUT[x] = max((ROW[x] for ROW in Mine), key=len)
        if not OUT["isbn"]:
            OUT["isbn"] = next((ROW["isbn"] for ROW in Mine if ROW["isbn"] and ROW["edition"] == Lead["edition"]), "")
        # A page may print the ISBN of a book with ten and with thirteen digits.
        Numbers = OUT["isbn"].split(";")
        OUT["isbn"] = next((x for x in Numbers if len(x) == 13), Numbers[0])
        References[work] = OUT
        if len({(ROW["edition"], ROW["year"]) for ROW in Mine}) > 1:
            print("several editions:", work, sorted({(ROW["edition"], ROW["year"]) for ROW in Mine}), "->", OUT["edition"], OUT["year"])

    with open(Target, "w", encoding="utf-8", newline="") as stream:
        stream.write("\t".join(FIELDS) + "\n")
        for subject, ROW, Keys, text in Lines:
            for k in Keys:
                stream.write("\t".join([subject, ROW["work"]] + [References[ROW["work"]][x] for x in REFERENCE] + [k, text]) + "\n")
    print(len(Lines), "lines,", len(References), "works,", n, "without a reference")


if __name__ == "__main__":
    main()
