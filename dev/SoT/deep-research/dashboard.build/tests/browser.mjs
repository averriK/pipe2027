// Compares what a browser draws from the files on disk with what the tests in Node read from the same page.
//
//   node tests/browser.mjs <browser>
//
// <browser> is the program of a Chromium browser, for example
// "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome". It runs without a window, with a profile of its
// own in a temporary folder and with every request to the network refused: it reads ariadneX.html and ariadneX.js
// from this folder and writes the elements that it drew. For each address, the text of the view, its links, the bar
// and the line of the cause have to be those that dom.mjs gives the script of the page. It does not look at the
// page: how it looks, the keyboard, the clicks and the history stay unchecked.
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { openPage, compile } from "./dom.mjs";

const BROWSER = process.argv[2];
if (!BROWSER || !fs.existsSync(BROWSER)) throw new Error("the first argument must be the program of a browser");
const DIR = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const html = fs.readFileSync(path.join(DIR, "ariadneX.html"), "utf8");
const FILE = compile(fs.readFileSync(path.join(DIR, "ariadneX.js"), "utf8"));
const WORK = fs.mkdtempSync(path.join(os.tmpdir(), "ariadneX."));

// The elements that the browser drew for a page on disk at an address, as markup.
function draw(file, hash) {
  const run = spawnSync(BROWSER, [
    "--headless=new", "--user-data-dir=" + path.join(WORK, "profile"), "--no-first-run", "--no-default-browser-check", "--disable-background-networking",
    "--disable-component-update", "--disable-sync", "--disable-extensions", "--proxy-server=127.0.0.1:9", "--host-resolver-rules=MAP * ~NOTFOUND",
    "--virtual-time-budget=8000", "--dump-dom", "file://" + file + hash
  ], { encoding: "utf8", timeout: 120000, maxBuffer: 1 << 28 });
  if (run.status !== 0) throw new Error("the browser failed: " + (run.error || run.stderr.slice(-400)));
  return run.stdout;
}
const decode = text => text.replace(/&(amp|lt|gt|quot|nbsp);/g, (all, name) => ({ amp: "&", lt: "<", gt: ">", quot: "\"", nbsp: " " })[name]);
const textOf = markup => decode(markup.replace(/<[^>]*>/g, ""));
const linksOf = markup => [...markup.matchAll(/<a [^>]*href="([^"]*)"/g)].map(found => decode(found[1]));
// What the browser shows: the cause, the bar and the view.
function read(markup) {
  const cut = (from, to) => { const at = markup.indexOf(from); return markup.slice(at + from.length, markup.indexOf(to, at)); };
  const view = cut('<div id="ariadneX-view">', "<script>"), bar = cut('id="ariadneX-tables">', "<input");
  // After the bar the fixed markup has the white space before the box.
  return { status: textOf(cut('id="ariadneX-status" role="status">', "</span>")), bar: textOf(bar).trimEnd(), barLinks: linksOf(bar), text: textOf(view.slice(0, view.lastIndexOf("</div>"))), links: linksOf(view) };
}
// What the script of the page builds in Node at the same address.
function expect(hash, files) {
  const p = openPage(html, { files, hash }), view = p.$("view"), bar = p.$("tables");
  return { status: p.$("status").textContent, bar: bar.textContent, barLinks: bar.all("a").map(a => a.href), text: view.textContent, links: view.all("a").map(a => a.href) };
}

const ADDRESSES = [
  "", "#courses", "#sources", "#courses?university=JHU&subjects=transport&confirmed=FALSE", "#courses?level=&-credits&=anatomy", "#sources?key=JHU2026az",
  "#programs?=m%C3%A1ster", "#subjects/physio", "#careers/bioengineering", "#universities/Harvard", "#programs/Harvard.harvard-extension-school-course-registration",
  "#courses/Harvard.BIOSE65c", "#courses/JHU.EN605633", "#works/w001", "#plans/bioengineering.Harvard", "#routes/open.Harvard",
  "#nothing", "#courses/Harvard.NOTHING", "#courses?university=Nowhere"
];
let failed = 0;
const compare = (label, drawn, expected) => {
  const differ = Object.keys(expected).filter(part => JSON.stringify(drawn[part]) !== JSON.stringify(expected[part]));
  if (differ.length) failed++;
  console.log((differ.length ? "DIFFERS " : "same    ") + label + (differ.length ? ": " + differ.join(", ") : "") + " (" + expected.text.length + " characters, " + expected.links.length + " links" + (expected.status ? ", " + expected.status : "") + ")");
};
try {
  for (const hash of ADDRESSES) compare(hash || "(no address)", read(draw(path.join(DIR, "ariadneX.html"), hash)), expect(hash, { "ariadneX.js": FILE }));
  // The page alone in a folder: its data file does not load.
  fs.copyFileSync(path.join(DIR, "ariadneX.html"), path.join(WORK, "ariadneX.html"));
  compare("without its data file", read(draw(path.join(WORK, "ariadneX.html"), "")), expect("", {}));
  // A data file that calls receive() with another name.
  fs.writeFileSync(path.join(WORK, "ariadneX.js"), 'receive("other",{});\n');
  compare("with the data file of another page", read(draw(path.join(WORK, "ariadneX.html"), "")), expect("", { "ariadneX.js": 'receive("other",{});' }));
} finally {
  fs.rmSync(WORK, { recursive: true, force: true });
}
console.log(failed ? failed + " differ" : "the browser draws what the tests read");
process.exitCode = failed ? 1 : 0;
