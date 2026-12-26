"""Downloads the catalogue records of Johns Hopkins courses and writes lot candidates.

For each course of the list (chapter stems, route, code; tab separated) it asks the
e-catalogue for the code, which answers with the record of the course, saves the
response in the route's evidence folder with its line in index.tsv and its plain text,
and writes the candidate blocks in the form of route.rules.md. The catalogue prints no
term and no format for a course: its bullet goes under Candidates. One attempt per URL:
a URL already in index.tsv is not requested again.
"""
import html
import re
import sys
from pathlib import Path

# The script reads downloaded pages and runs with -I, which leaves its own folder out of
# the import path.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from block import composeCourse  # noqa: E402
from copies import YEAR, bibEntry, fetch, nextSuffix, readCopy, readIndex, readKeys, writeLot  # noqa: E402

ROOT = Path(sys.argv[1])
LOT = ROOT / sys.argv[2]
COPIES = ROOT / sys.argv[3]
COURSES = Path(sys.argv[4])

SEARCH = "https://e-catalogue.jhu.edu/search/?P="
# The key of the university in params.yml: it names its blocks, its bibliography file
# and, with the year, its citation keys.
UNIV = "JHU"
AUTHOR = "Johns Hopkins University"
GROUP = "**Candidates**"
# The host left a request unanswered with the usual pause.
PAUSE = 6
# The heading of a record: code, title and the rest (its credits); and each of its texts.
HEAD = r'detail-code[^>]*><strong>(.*?)\.</strong>.*?detail-title[^>]*><strong>(.*?)\.</strong></span>(.*?)</div>'
EXTRA = r'<div class="courseblockextra noindent">(.*?)</div>'
RESULT = r'<article class="searchresult search-courseresult"><h3>(.*?)</h3>'
# The labels the catalogue writes inside a text; what comes before the first one is the description.
LABEL = r"((?:Course )?[Pp]rerequisite\(s\)|Course [Nn]ote\(s\)|Instructor\(s\)):"


def cellText(s):
    """Returns the text of the HTML fragment `s` on one line."""
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", s)).split())


def readRecord(page, code):
    """Returns the title, the credits and the labelled texts of the record of `code` that the page prints once; nothing otherwise."""
    Found = [re.search(HEAD, s, flags=re.S).groups() + (s,) for s in page.split('<div class="courseblock">')[1:]]
    Found = [x for x in Found if x[0] == code]
    if len(Found) != 1 or f"{code} {cellText(Found[0][1])}" not in map(cellText, re.findall(RESULT, page, flags=re.S)):
        return {}
    _, title, rest, block = Found[0]
    Facts = []
    for x in map(cellText, re.findall(EXTRA, block, flags=re.S)):
        Parts = re.split(LABEL, x)
        for label, text in [("Description", Parts[0])] + list(zip(Parts[1::2], Parts[2::2])):
            if text.strip() and not label.startswith("Instructor"):
                Facts.append(("Prerequisites" if "rerequisite" in label else "Notes" if "ote" in label else label, text.strip()))
    return {"title": cellText(title), "credits": cellText(rest).rstrip("."), "facts": Facts, "edition": re.search(r"\d{4}-\d{2} Edition", page).group(0)}


def main():
    Index = readIndex(COPIES)
    Keys, suffix = readKeys(ROOT, UNIV)

    Courses, Blocks, Pending, Added, Requested = {}, {}, [], [], []
    for s in COURSES.read_text(encoding="utf-8").splitlines():
        stems, route, code = s.split("\t")
        url, name = SEARCH + code, f"search.{code}.html"
        status, final, date = fetch(COPIES, Index, url, name, pause=PAUSE)
        Requested.append(f"{code}\trecord\t{url}\t{status}")
        if status != "200" or final != url:
            Pending.append(f"- {code} — catalogue record — HTTP {status}, final URL {final} — {url}")
            continue
        text, page = readCopy(COPIES, name)
        Flat = " ".join(text.split())
        DATA = readRecord(page, code)
        if not DATA:
            Pending.append(f"- {code} — catalogue record — the catalogue does not print the course once at this address — {url}")
            print(code, "| no record")
            continue
        if url not in Keys:
            suffix = nextSuffix(suffix)
            Keys[url] = f"{UNIV}{YEAR}{suffix}"
            Added.append(bibEntry(Keys[url], AUTHOR, f"{code} {DATA['title']}, {DATA['edition']}", url, date))
        key, head = Keys[url], f"{code} {DATA['title']}"
        Kept = []
        for label, x in DATA["facts"]:
            reason = "holds a straight quote or an asterisk" if '"' in x or "*" in x else "is not in the text copy as it is" if x not in Flat else ""
            if reason:
                Pending.append(f"- {head} — {label} ({DATA['edition']}) — the text {reason} and was left out — {url}")
            else:
                Kept.append((label, "", f'"{x}" [@{key}]'))
        print(head, "|", DATA["credits"], "|", {label: sum(x[0] == label for x in Kept) for label in dict.fromkeys(x[0] for x in Kept)}, "|", key)

        for stem in stems.split(","):
            Courses.setdefault(f"{stem}.courses.{UNIV}.md", {}).setdefault(route, []).append(f"- {head}, {DATA['credits']} [@{key}]")
            if Kept:
                Lines = Blocks.setdefault(f"{stem}.syllabus.{UNIV}.md", [])
                Lines += ([""] if Lines else []) + composeCourse(head, Kept)
        Pending.append(f"- {head} — online section and term ({DATA['edition']}) — not printed in the catalogue — {url}")
        Pending.append(f"- {head} — syllabus: objectives, meetings, examinations, grading, topics and books ({DATA['edition']}) — not printed in the page read — {url}")

    for name, Routes in Courses.items():
        Blocks[name] = "\n\n".join(f"**{route}**\n\n{GROUP}\n\n" + "\n".join(Bullets) for route, Bullets in Routes.items()).split("\n")
    writeLot(LOT, Blocks, Added, Pending, Requested)
    print("blocks", len(Blocks), "| new keys", len(Added), "| pending", len(Pending), "| requests", len(Requested))


main()
