"""The saved copies of a route and the citation keys of a university, for the lot scripts.

The evidence folder of a route holds raw/ (each response as received), text/ (its plain
text) and index.tsv, one line per request: UTC date, URL, HTTP status or `browser`, final
URL, file, bytes, SHA-256. One attempt per URL: a URL in the index is not requested again.
"""
import hashlib
import re
import subprocess
import tempfile
import time
from datetime import datetime, timezone

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PAUSE = 2
# The year of the citation keys of this pass.
YEAR = "2026"


def readIndex(copies):
    """Returns, for each URL of index.tsv, its status, its final URL and its date."""
    Index = {}
    for s in (copies / "index.tsv").read_text(encoding="utf-8").splitlines():
        Fields = s.split("\t")
        Index[Fields[1]] = (Fields[2], Fields[3], Fields[0][:10])
    return Index


def _record(copies, Index, url, status, final, name):
    """Adds the copy raw/`name` of `url` to index.tsv and writes its plain text."""
    FILE = copies / "raw" / name
    DATA = FILE.read_bytes()
    t = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with open(copies / "index.tsv", "a", encoding="utf-8") as stream:
        stream.write("\t".join([t, url, status, final, f"raw/{name}", str(len(DATA)), hashlib.sha256(DATA).hexdigest()]) + "\n")
    # pandoc writes bold in capitals and italics between underscores, which would alter a
    # quote; without --sandbox it requests the iframes of the page from their own hosts.
    subprocess.run(["pandoc", "--sandbox", "-f", "html", "-t", "plain", "--wrap=none", "-o", str(copies / "text" / (FILE.stem + ".txt"))],
                   input=re.sub(r"</?(strong|b|em|i)(\s[^>]*)?>", "", DATA.decode("utf-8")), text=True, check=True)
    Index[url] = (status, final, t[:10])


def fetch(copies, Index, url, name, pause=PAUSE):
    """Returns the status, the final URL and the date of `url`, requesting it with curl only if index.tsv lacks it; `pause` is the wait before the request, for a host that needs more than the usual one."""
    if url not in Index:
        time.sleep(pause)
        OUT = subprocess.run(["curl", "-sS", "-L", "--max-time", "60", "-o", str(copies / "raw" / name), "-w", "%{http_code}\t%{url_effective}", url],
                             capture_output=True, text=True, check=True).stdout
        _record(copies, Index, url, *OUT.split("\t"), name)
    return Index[url]


def browse(copies, Index, url, name):
    """Returns the status, the final URL and the date of `url`, a page that a browser builds, reading it only if index.tsv lacks a browser copy."""
    if Index.get(url, ("",))[0] != "browser":
        time.sleep(PAUSE)
        # A headless browser with a profile that is thrown away: no account, no stored cookie.
        with tempfile.TemporaryDirectory() as profile, open(copies / "raw" / name, "wb") as stream:
            subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-first-run", "--no-default-browser-check", "--disable-extensions",
                            f"--user-data-dir={profile}", "--virtual-time-budget=25000", "--dump-dom", url],
                           stdout=stream, stderr=subprocess.DEVNULL, check=True)
        _record(copies, Index, url, "browser", url, name)
    return Index[url]


def copyName(copies, url):
    """Returns the name under raw/ of the last copy of `url` that index.tsv lists."""
    Fields = [s.split("\t") for s in (copies / "index.tsv").read_text(encoding="utf-8").splitlines()]
    return [x[4] for x in Fields if x[1] == url][-1].removeprefix("raw/")


def readCopy(copies, name):
    """Returns the plain text and the page of the copy raw/`name`."""
    FILE = copies / "raw" / name
    return (copies / "text" / (FILE.stem + ".txt")).read_text(encoding="utf-8"), FILE.read_text(encoding="utf-8")


def writeLot(lot, Blocks, Added, Pending, Requested):
    """Writes the candidates of a lot and its lists. A run that adds no entry leaves references.add.bib as an earlier run wrote it: once a lot is joined its keys are in the book, and the file is the record of what it added."""
    (lot / "_chapters").mkdir(parents=True, exist_ok=True)
    for name, Lines in Blocks.items():
        (lot / "_chapters" / name).write_text("\n".join(Lines) + "\n", encoding="utf-8")
    if Added or not (lot / "references.add.bib").exists():
        (lot / "references.add.bib").write_text("\n\n".join(Added) + "\n", encoding="utf-8")
    (lot / "PENDING.md").write_text("\n".join(Pending) + "\n", encoding="utf-8")
    (lot / "urls.tsv").write_text("\n".join(Requested) + "\n", encoding="utf-8")


def readKeys(root, university):
    """Returns the key of each URL of bib/<university>.bib and the letters of its last key of the year."""
    Entries = re.findall(r"^@\w+\{(\w+),.*?^\s*url\s*=\s*\{(.*?)\}", (root / "bib" / f"{university}.bib").read_text(encoding="utf-8"), flags=re.M | re.S)
    Letters = [key.removeprefix(university + YEAR) for key, _ in Entries if key.startswith(university + YEAR)]
    return {url: key for key, url in Entries}, max(Letters, key=lambda s: (len(s), s))


def nextSuffix(s):
    n = sum((ord(x) - 96) * 26 ** k for k, x in enumerate(reversed(s))) + 1
    OUT = ""
    while n:
        n, r = divmod(n - 1, 26)
        OUT = chr(97 + r) + OUT
    return OUT


def bibEntry(key, author, title, url, date):
    return "@online{%s,\n  author  = {{%s}},\n  title   = {{%s}},\n  url     = {%s},\n  urldate = {%s}\n}" % (key, author, title, url, date)
