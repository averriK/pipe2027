"""Reads the course descriptions of UTHealth Houston Biomedical Informatics and writes lot candidates.

The catalogue prints every course of the school on one page, which answers a browser and
not a plain request. For each course of the list (chapter stems, code; tab separated) it
takes the record of the course from the saved page and writes its syllabus block in the
form of route.rules.md, citing that page. One attempt per URL: a page with a browser copy
in index.tsv is not read again.
"""
import html
import re
import sys
from pathlib import Path

# The script reads downloaded pages and runs with -I, which leaves its own folder out of
# the import path.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from block import composeCourse  # noqa: E402
from copies import browse, readCopy, readIndex, readKeys, writeLot  # noqa: E402

ROOT = Path(sys.argv[1])
LOT = ROOT / sys.argv[2]
COPIES = ROOT / sys.argv[3]
COURSES = Path(sys.argv[4])

URL = "https://catalog.uth.edu/biomedical-informatics/course-descriptions/"
NAME = "course-descriptions.dom.html"
# The key of the university in params.yml: it names its blocks and its bibliography file.
UNIV = "UTHealth"
HEAD = r'detail-code[^>]*><strong>(.*?)</strong>.*?detail-title[^>]*><strong>(.*?)</strong>.*?detail-hours_html[^>]*><strong>(.*?)</strong>'
EXTRA = r'<div class="courseblockextra noindent">(.*?)</div>'


def cellText(s):
    """Returns the text of the HTML fragment `s` on one line."""
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", s)).split())


def main():
    Index = readIndex(COPIES)
    Keys, _ = readKeys(ROOT, UNIV)
    status = browse(COPIES, Index, URL, NAME)[0]
    Requested = [f"all\tcourse descriptions\t{URL}\t{status}"]
    text, page = readCopy(COPIES, NAME)
    Flat = " ".join(text.split())
    # The page prints each record twice; the first one is taken.
    Records = {}
    for s in page.split('<div class="courseblock">')[1:]:
        code, title, hours = map(cellText, re.search(HEAD, s, flags=re.S).groups())
        Records.setdefault(code, (title, hours, [cellText(x) for x in re.findall(EXTRA, s, flags=re.S)]))

    Blocks, Pending = {}, []
    for s in COURSES.read_text(encoding="utf-8").splitlines():
        stems, code = s.split("\t")
        if code not in Records:
            Pending.append(f"- {code} — catalogue record — not printed in the page read — {URL}")
            print(code, "| no record")
            continue
        title, hours, Texts = Records[code]
        head, Kept = f"{code} {title}", []
        for x in Texts:
            reason = "holds a straight quote" if '"' in x else "is not in the text copy as it is" if x not in Flat else ""
            if reason:
                Pending.append(f"- {head} — Description — the text {reason} and was left out — {URL}")
            elif x:
                Kept.append(("Description", "", f'"{x}" [@{Keys[URL]}]'))
        print(head, "|", hours, "| texts", len(Kept))
        for stem in stems.split(","):
            if Kept:
                Lines = Blocks.setdefault(f"{stem}.syllabus.{UNIV}.md", [])
                Lines += ([""] if Lines else []) + composeCourse(head, Kept)
        Pending.append(f"- {head} — term, format, prerequisites, objectives, grading, topics and books — not printed in the page read — {URL}")

    writeLot(LOT, Blocks, [], Pending, Requested)
    print("records", len(Records), "| blocks", len(Blocks), "| pending", len(Pending))


main()
