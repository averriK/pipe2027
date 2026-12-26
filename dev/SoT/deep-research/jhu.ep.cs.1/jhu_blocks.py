"""Downloads the course pages of the Johns Hopkins catalogue for a course table and writes lot blocks.

It reads the saved listing of a course series of the catalogue (code, title and credits of each course)
and writes list.tsv in the lot. For each course of the course table (chapter key, course code; tab
separated) it requests the page the catalogue serves for that code, saves it with its plain text, and
writes the blocks of each chapter in the form of the book (_chapters/<chapter>.<section>.JHU.md).
A URL already in index.tsv is not requested again.
"""
import hashlib
import html
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(sys.argv[1])
LOT = Path(sys.argv[2])
COPIES = Path(sys.argv[3])
COURSES = Path(sys.argv[4])

SITE = "https://e-catalogue.jhu.edu"
LISTING = SITE + "/course-descriptions/computer_science/"
SEARCH = SITE + "/search/?P="
ROUTE = "Engineering for Professionals, Special Student"
# The catalogue prints no term and no format for a course: the book lists such a course under this group.
GROUP = "Candidates"
PREFIX = "JHU2026"
PAUSE = 6
# The heading of a course of the catalogue: code, title and the rest (credits, when it has them); and each of its texts.
HEAD = r'detail-code[^>]*><strong>(.*?)\.</strong>.*?detail-title[^>]*><strong>(.*?)\.</strong></span>(.*?)</div>'
EXTRA = r'<div class="courseblockextra noindent">(.*?)</div>'
# Labels the catalogue writes inside the text of a course; the text before the first one is the description.
LABEL = r"((?:Course )?[Pp]rerequisite\(s\)|Course [Nn]ote\(s\)|Instructor\(s\)):"
ENTRY = "@online{%s,\n  author  = {{Johns Hopkins University}},\n  title   = {{%s}},\n  url     = {%s},\n  urldate = {%s}\n}"


def _savePage(url, stem, Index):
    """Returns the HTTP status of `url`, the name of its copy and its date, requesting it only if index.tsv lacks it."""
    if url not in Index:
        FILE = COPIES / "raw" / f"{stem}.html"
        time.sleep(PAUSE)
        AUX = subprocess.run(["curl", "-sS", "-L", "--max-time", "60", "-o", str(FILE), "-w", "%{http_code}\t%{url_effective}", url],
                             capture_output=True, text=True)
        t = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        if AUX.returncode:
            # A URL gets one attempt: the request that curl could not complete is recorded, and the run stops instead of asking the host again.
            FILE.unlink(missing_ok=True)
            with open(COPIES / "index.tsv", "a", encoding="utf-8") as stream:
                stream.write("\t".join([t, url, f"curl {AUX.returncode}", url, "", "0", ""]) + "\n")
            raise SystemExit(f"{url}: curl ended with {AUX.returncode}; no more requests in this run")
        DATA = FILE.read_bytes()
        with open(COPIES / "index.tsv", "a", encoding="utf-8") as stream:
            stream.write("\t".join([t, url, AUX.stdout, f"raw/{FILE.name}", str(len(DATA)), hashlib.sha256(DATA).hexdigest()]) + "\n")
        Index[url] = (AUX.stdout.split("\t")[0], stem, t[:10])
    return Index[url]


def _plainText(stem, page):
    """Returns the plain text of the saved page `stem` on one line, writing its text copy when it is missing."""
    FILE = COPIES / "text" / f"{stem}.txt"
    if not FILE.exists():
        # The plain writer prints bold in capitals and italics between underscores: without those tags the copy keeps the words of the page.
        subprocess.run(["pandoc", "--sandbox", "-f", "html", "-t", "plain", "--wrap=none", "-o", str(FILE)],
                       input=re.sub(r"</?(?:strong|b|em|i)\b[^>]*>", "", page), text=True, check=True)
    return " ".join(FILE.read_text(encoding="utf-8").split())


def _cellText(s):
    """Returns the text of the HTML fragment `s` on one line."""
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", s)).split())


def _courseBlocks(page):
    """Returns code, title, credits and texts of each course that `page` prints."""
    OUT = []
    for s in page.split('<div class="courseblock">')[1:]:
        code, title, rest = re.search(HEAD, s, flags=re.S).groups()
        OUT.append((code, _cellText(title), _cellText(rest).rstrip("."), [_cellText(x) for x in re.findall(EXTRA, s, flags=re.S)]))
    return OUT


def _nextSuffix(s):
    """Returns the key suffix that follows `s` in the series a, ..., z, aa, ab, ..."""
    n = sum((ord(x) - 96) * 26 ** k for k, x in enumerate(reversed(s))) + 1
    OUT = ""
    while n:
        n, r = divmod(n - 1, 26)
        OUT = chr(97 + r) + OUT
    return OUT


Index = {}
for s in (COPIES / "index.tsv").read_text(encoding="utf-8").splitlines():
    AUX = s.split("\t")
    Index[AUX[1]] = (AUX[2], Path(AUX[4]).stem, AUX[0][:10])
Keys = {url: key for key, url in re.findall(r"^@\w+\{(\w+),.*?^\s*url\s*=\s*\{(.*?)\}", (ROOT / "bib" / "JHU.bib").read_text(encoding="utf-8"), flags=re.M | re.S)}
Added = []

Listed = _courseBlocks((COPIES / "raw" / f"{Index[LISTING][1]}.html").read_text(encoding="utf-8"))

Bullets, Blocks, Notes, Pending, Requested = {}, {}, [], [], []
for s in COURSES.read_text(encoding="utf-8").splitlines():
    Stem, Code = s.split("\t")
    Url = SEARCH + Code
    Status, Copy, Date = _savePage(Url, "search." + Code, Index)
    if Status != "200":
        Requested.append(f"{Code}\tcourse\t{Url}\t{Status}")
        Pending.append(f"- {Code} — course page — not read ({Status}) — {Url}")
        continue
    page = (COPIES / "raw" / f"{Copy}.html").read_text(encoding="utf-8")
    Flat = _plainText(Copy, page)
    # The search by code also returns the courses whose code holds the same numbers in another order.
    Results = [_cellText(x) for x in re.findall(r'<article class="searchresult search-courseresult"><h3>(.*?)</h3>', page, flags=re.S)]
    Found = [x for x in _courseBlocks(page) if x[0] == Code]
    if len(Found) != 1 or f"{Code} {Found[0][1]}" not in Results:
        raise SystemExit(f"{Copy}: the page does not print {Code} once")
    Requested.append(f"{Code}\tcourse\t{Url}\t{Status}\t{len(Results)} course results")
    (_, Title, Credits, Texts), Edition = Found[0], re.search(r"\d{4}-\d{2} Edition", page).group(0)
    if Url not in Keys:
        Keys[Url] = PREFIX + _nextSuffix(max((x.removeprefix(PREFIX) for x in Keys.values()), key=lambda s: (len(s), s)))
        Added.append(ENTRY % (Keys[Url], f"{Code} {Title}, {Edition}", Url, Date))
    Facts = {}
    for x in Texts:
        AUX = re.split(LABEL, x)
        for label, text in [("Description", AUX[0])] + list(zip(AUX[1::2], AUX[2::2])):
            text = text.strip()
            if "rerequisite" in label:
                label = "Prerequisites"
            if not text:
                continue
            if label not in ("Description", "Prerequisites"):
                Notes.append(f"{Code}\t{label}\t{text}")
            elif '"' in text or "*" in text or text not in Flat:
                Pending.append(f"- {Code} {Title} — {label} ({Edition}) — the text holds a straight quote or an asterisk, or is not in the text copy as it is — {Url}")
            else:
                Facts[(label, text)] = None
    Bullets.setdefault(f"_chapters/{Stem}.courses.JHU.md", []).append(f"- {Code} {Title}, {Credits}, {Edition} [@{Keys[Url]}]")
    Blocks.setdefault(f"_chapters/{Stem}.syllabus.JHU.md", []).extend(
        [f"**{Code} {Title}**", ""] + [f'- {label} ({Edition}): "{text}" [@{Keys[Url]}]' for label, text in Facts] + [""])
    Pending.append(f"- {Code} {Title} — online section and term ({Edition}) — not printed in the catalogue; the schedule is on ep.jhu.edu, which is not requested — {Url}")
    Pending.append(f"- {Code} {Title} — syllabus: objectives, meeting times, examinations, grading, topics and books ({Edition}) — not printed in the page read — {Url}")

(LOT / "_chapters").mkdir(parents=True, exist_ok=True)
for name, LIST in Bullets.items():
    Blocks[name] = [f"**{ROUTE}**", "", f"**{GROUP}**", ""] + LIST
for name, LIST in Blocks.items():
    (LOT / name).write_text("\n".join(LIST).rstrip("\n") + "\n", encoding="utf-8")
(LOT / "list.tsv").write_text("".join("\t".join(x[:3]) + "\n" for x in Listed), encoding="utf-8")
(LOT / "notes.tsv").write_text("".join(x + "\n" for x in Notes), encoding="utf-8")
(LOT / "references.add.bib").write_text("\n\n".join(Added) + "\n", encoding="utf-8")
(LOT / "PENDING.md").write_text("\n".join(Pending) + "\n", encoding="utf-8")
(LOT / "urls.tsv").write_text("\n".join(Requested) + "\n", encoding="utf-8")
print("listed", len(Listed), "| courses", sum(len(x) for x in Bullets.values()), "| files", len(Blocks), "| new keys", len(Added),
      "| notes", len(Notes), "| pending", len(Pending), "| pages", len(Requested))
