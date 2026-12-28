"""Requests one page of each site of the list of sources that has no saved page, and the page of each curricular guide proposed for a discipline.

python3 -I -B dev/SoT/deep-research/books.5/probe.py <root>

It is a probe: it tells which sites print the books of a course in the page of the course, before the pages of
a site are requested. A site is a host of dev/SoT/deep-research/books.3/sources.tsv none of whose pages has a
copy; its page is that of its first course of sure match of a subject without books or, without one, of its
first course of sure match. One attempt for each address: scripts/lot/copies.py saves each response in
evidence/books/ and does not request an address its index.tsv lists. It writes probe.tsv beside itself, one
row for each address: what it is, its subject, its name, its address and, from the index, its status, its
final address and its copy.

It runs once: an address that gave no response is not in the index.
"""
import csv
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit

FOLDER = Path(__file__).parent
# The page of each curricular guide that books.3/guides.tsv proposes from memory, found with a web search.
GUIDES = (
    ("Computer Science Curricula", "https://csed.acm.org/wp-content/uploads/2025/11/CS2023-Report.htm"),
    ("Criteria for Accrediting Engineering Programs", "https://www.abet.org/accreditation/accreditation-criteria/criteria-for-accrediting-engineering-programs-2025-2026/"),
    ("Curriculum Guidelines for Undergraduate Microbiology", "https://asm.org/guideline/asm-curriculum-guidelines-for-undergraduate-microb"),
    ("ISCB Competency Framework for Bioinformatics", "https://competency.ebi.ac.uk/framework/iscb/3.0/competencies"),
)


def readTable(path):
    with open(path, encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t", quoting=csv.QUOTE_NONE))


def main():
    ROOT = Path(sys.argv[1])
    sys.path.insert(0, str(ROOT / "scripts" / "lot"))
    import copies
    Empty = {ROW["chapter"] for ROW in readTable(ROOT / "courses.tsv")} - {ROW["subject"] for ROW in readTable(ROOT / "books.tsv")}
    Sources = [ROW for ROW in readTable(ROOT / "dev/SoT/deep-research/books.3/sources.tsv") if ROW["url"]]
    Saved = {urlsplit(ROW["url"]).hostname for ROW in Sources if ROW["copy"]}
    Pages = {}
    # The sort is stable: the courses of a subject without books come first, each group in the order of the list.
    for ROW in sorted(Sources, key=lambda ROW: ROW["subject"] not in Empty):
        if ROW["match"] == "sure" and urlsplit(ROW["url"]).hostname not in Saved:
            Pages.setdefault(urlsplit(ROW["url"]).hostname, ROW)
    Requests = [("site", ROW["subject"], ROW["university"] + " " + ROW["course"], ROW["url"]) for ROW in Pages.values()]
    Requests += [("guide", "", name, url) for name, url in GUIDES]

    Folder = ROOT / "evidence" / "books"
    for s in ("raw", "text"):
        (Folder / s).mkdir(parents=True, exist_ok=True)
    (Folder / "index.tsv").touch()
    Index = copies.readIndex(Folder)
    Failed = {}
    for _, _, _, url in Requests:
        name = urlsplit(url).hostname + (".pdf" if url.endswith(".pdf") else ".html")
        try:
            copies.fetch(Folder, Index, url, name)
        except subprocess.CalledProcessError as e:
            Failed[url] = f"curl {e.returncode}"
        except UnicodeDecodeError:
            # copies.fetch saves and indexes a response before it converts it to text: one that is not UTF-8 text, a PDF among them, stays without its text.
            pass

    Index = {s.split("\t")[1]: s.split("\t") for s in (Folder / "index.tsv").read_text(encoding="utf-8").splitlines()}
    with open(FOLDER / "probe.tsv", "w", encoding="utf-8", newline="") as stream:
        OUT = csv.writer(stream, delimiter="\t", quoting=csv.QUOTE_NONE, quotechar=None, lineterminator="\n")
        OUT.writerow(["kind", "subject", "name", "url", "status", "final", "copy"])
        for kind, subject, name, url in Requests:
            Fields = Index.get(url)
            OUT.writerow([kind, subject, name, url] + ([Fields[2], Fields[3], f"evidence/books/{Fields[4]}"] if Fields else [Failed[url], "", ""]))
    print(len(Requests), "addresses,", len(Failed), "without response")


if __name__ == "__main__":
    main()
