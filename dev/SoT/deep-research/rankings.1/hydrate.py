"""Writes the rankings of the universities into the product, from the tables rankings.py read.

python3 -I -B dev/SoT/deep-research/rankings.1/hydrate.py <root>

It writes <root>/rankings.tsv, one row for each university of the registry and ranking table that lists
it, with the citation key of the page of the table; bib/THE.bib and bib/ARWU.bib, one entry for each table;
and, for each book of manifest.json, _book/rankings.<alias>.md, the table its cover includes: the
universities the book cites, their place in the two general tables and in the tables of its discipline.
"""
import html
import importlib.util
import json
import re
import sys
from pathlib import Path

AUTHORS = {"THE": "Times Higher Education", "ARWU": "ShanghaiRanking"}
GENERAL = (("THE", "World University Rankings"), ("ARWU", "Academic Ranking of World Universities"))
# The tables the cover of each book prints after the two general ones: those of its discipline. No ranking
# read has a table of bioinformatics, which gets those of the two disciplines it joins.
SUBJECTS = {
    "bioengineering": (("THE", "Engineering"), ("ARWU", "Biomedical Engineering")),
    "biotechnology": (("THE", "Life Sciences"), ("ARWU", "Biotechnology")),
    "bioinformatics": (("THE", "Life Sciences"), ("THE", "Computer Science"), ("ARWU", "Biological Sciences"), ("ARWU", "Computer Science & Engineering")),
    "cs": (("THE", "Computer Science"), ("ARWU", "Computer Science & Engineering")),
}
# `books` holds the aliases of the books whose cover prints the table, separated by a space.
FIELDS = ("university", "ranking", "edition", "table", "books", "place", "name", "country", "page")
NOTE = "THE is the ranking of Times Higher Education and ARWU that of ShanghaiRanking. A place is written as its table prints it; an empty cell is a university the table does not list."


def main():
    ROOT = Path(sys.argv[1])
    Lot = ROOT / "dev" / "SoT" / "deep-research" / "rankings.1"
    Spec = importlib.util.spec_from_file_location("rankings", Lot / "rankings.py")
    Reader = importlib.util.module_from_spec(Spec)
    Spec.loader.exec_module(Reader)
    sys.path.insert(0, str(ROOT / "scripts" / "lot"))
    import copies
    Folder = ROOT / "evidence" / "rankings"
    Index = copies.readIndex(Folder)

    # The key of the page of a table is its ranking, the year of this pass and a letter, in the order of TABLES.
    Keys = {}
    Entries = {}
    for ranking, edition, table, url, name in Reader.TABLES:
        AUX = Entries.setdefault(ranking, [])
        key = ranking + copies.YEAR + chr(ord("a") + len(AUX))
        Page = Reader.saveCopy(copies, Folder, Index, url, name)
        title = html.unescape(re.search(r"<title[^>]*>([^<]*)", Page).group(1)).strip().replace("&", r"\&")
        AUX.append(copies.bibEntry(key, AUTHORS[ranking], title, url, Index[url][2]))
        Keys[(ranking, table)] = (key, edition)
    for ranking, AUX in Entries.items():
        (ROOT / "bib" / f"{ranking}.bib").write_text("\n\n".join(AUX) + "\n", encoding="utf-8")

    Rows = [s.split("\t") for s in (Lot / "rankings.tsv").read_text(encoding="utf-8").splitlines()[1:]]
    Books = {x: list(SUBJECTS) for x in GENERAL}
    for alias, Tables in SUBJECTS.items():
        for x in Tables:
            Books.setdefault(x, []).append(alias)
    OUT = [(university, ranking, edition, table, " ".join(Books.get((ranking, table), [])), place, name, country, Keys[(ranking, table)][0])
           for university, ranking, edition, table, name, country, place, _ in Rows]
    (ROOT / "rankings.tsv").write_text("".join("\t".join(x) + "\n" for x in [FIELDS] + OUT), encoding="utf-8")
    Places = {(x[0], x[1], x[3]): x[5] for x in OUT}

    Labels = dict(re.findall(r"- key: (\w+)\n\s+label: (.+)", (ROOT / "params.yml").read_text(encoding="utf-8").split("chapters:")[0]))
    for ENTRY in json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))["artifacts"]:
        # The master of a book lists the .bib of each university its chapters cite.
        Cited = set(re.findall(r"^- bib/(\w+)\.bib$", (ROOT / ENTRY["renderSource"]).read_text(encoding="utf-8"), flags=re.M))
        Columns = GENERAL + SUBJECTS[ENTRY["alias"]]
        Heads = [" ".join([x[0]] + ([] if x in GENERAL else [x[1]]) + [Keys[x][1]]) for x in Columns]
        Lines = ["| University | " + " | ".join(Heads) + " |", "|:--|" + "--:|" * len(Columns)]
        Lines += [f"| {label} | " + " | ".join(Places.get((key, *x), "") for x in Columns) + " |" for key, label in Labels.items() if key in Cited]
        Lines += ["", ": Rankings [" + "; ".join("@" + Keys[x][0] for x in Columns) + "] {#tbl-rankings}", "", NOTE]
        (ROOT / "_book" / f"rankings.{ENTRY['alias']}.md").write_text("\n".join(Lines) + "\n", encoding="utf-8")
        print(ENTRY["alias"], len(Lines) - 6, "universities")
    print(len(OUT), "rows;", sum(len(x) for x in Entries.values()), "pages")


if __name__ == "__main__":
    main()
