// Tests of the page of the dashboard, ariadneX.html, over its data file, ariadneX.js, both beside this folder.
//
//   node --test tests/page.test.mjs
//
// There is no browser here: dom.mjs gives the script of the page the elements, the address and the history that it
// uses, and each test reads the tree that the script builds. What a test expects it works out from the data file by
// its own means, not with the functions of the page.
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { openPage, parsePage, compile } from "./dom.mjs";
import { STRINGS, listPageLiterals } from "./strings.mjs";

const html = fs.readFileSync(new URL("../ariadneX.html", import.meta.url), "utf8");
const source = fs.readFileSync(new URL("../ariadneX.js", import.meta.url), "utf8");
const D = JSON.parse(source.slice('receive("ariadneX",'.length, -");\n".length));
const FILE = compile(source);
const open = (hash = "", files = { "ariadneX.js": FILE }) => openPage(html, { files, hash });
// A page over the data changed by a function, or over another source in place of the data file.
const openChanged = change => { const V = structuredClone(D); change(V); return open("", { "ariadneX.js": compile("receive(\"ariadneX\"," + JSON.stringify(V) + ");") }); };

// What the tests expect, from the data file.
const NONE = "–", AND = " · ", OF = " / ";
const CITE = /\[@[^\]]+\]/g;
const unescape = text => text.replace(/\\([\[\]*])/g, "$1");
const citedIn = text => [...text.matchAll(CITE)].flatMap(cite => [...cite[0].matchAll(/@([A-Za-z0-9]+)/g)].map(m => m[1]));
// The pieces of a text of the database that the page writes as text: what its cites part, without the backslashes.
const piecesOf = text => text.split(CITE).map(unescape).filter(piece => piece !== "");
// What a text of the database reads as: each cite as its keys.
const readAs = text => unescape(text.replace(CITE, cite => citedIn(cite).join(AND)));
const titleOf = text => /^\*\*([^*]+)\*\*/.exec(text)?.[1] ?? null;
const nameOf = (collection, key) => D.names[collection] === null ? key : unescape(D.records[collection][key][D.names[collection]]);
const recordAddress = (table, key) => "#" + table + "/" + encodeURIComponent(key);
const pageAddress = key => "#sources?key=" + key;
const valuesOf = (c, cell) => cell === null ? [] : c.many ? cell : [cell];
const flagOf = v => v ? "TRUE" : "FALSE";
// What a cell reads as, and the addresses that it leads to.
const cellText = (c, cell, raw) => valuesOf(c, cell).map(v => c.kind === "key" ? nameOf(c.collection, v) : typeof v === "boolean" ? flagOf(v) : raw || c.kind !== "text" || typeof v !== "string" ? String(v) : readAs(v)).join(AND) || NONE;
const cellLinks = (c, cell, raw) => valuesOf(c, cell).flatMap(v => c.kind === "key" ? [recordAddress(c.collection, v)] : c.kind === "page" ? [pageAddress(v)] : c.kind === "url" ? [v] : c.kind === "text" && !raw ? citedIn(v).map(pageAddress) : []);
const fieldKind = (field, value) => ({ ...(Object.hasOwn(D.fields, field) ? D.fields[field] : { kind: "text" }), many: Array.isArray(value) });
const listedOf = T => T.columns.map((c, j) => j).filter(j => T.columns[j].listed);
const rowText = (name, i) => listedOf(D.tables[name]).map(j => cellText(D.tables[name].columns[j], D.tables[name].rows[i][j], name === D.pages.table));
const rowLinks = (name, i) => {
  const T = D.tables[name];
  return listedOf(T).flatMap(j => T.keys && T.columns[j].name === D.names[name] ? [recordAddress(name, T.keys[i])] : cellLinks(T.columns[j], T.rows[i][j], name === D.pages.table));
};
// The rows of a table whose cell of a column holds a value, by their index; the empty text is a cell without a value.
const rowsWith = (name, column, value) => {
  const T = D.tables[name], j = T.columns.findIndex(c => c.name === column);
  return T.rows.map((row, i) => i).filter(i => {
    const held = valuesOf(T.columns[j], T.rows[i][j]).map(v => typeof v === "boolean" ? flagOf(v) : String(v));
    return held.length ? held.includes(value) : value === "";
  });
};
const fold = text => text.normalize("NFD").replace(/\p{M}+/gu, "").toLowerCase();
const leavesOf = v => v === null ? [] : typeof v === "object" ? Object.values(v).flatMap(leavesOf) : [String(v)];
const rowsHolding = (name, text) => {
  const T = D.tables[name];
  return T.rows.map((row, i) => i).filter(i => fold((T.keys ? [T.keys[i], ...leavesOf(D.records[name][T.keys[i]])] : leavesOf(T.rows[i])).join("\n")).includes(fold(text)));
};

// What a page shows.
const status = p => p.$("status").textContent;
const address = p => p.window.location.hash;
const tableIn = element => element.all("table")[0];
const headOf = t => t.all("th").map(th => th.textContent);
const bodyOf = t => t.all("tbody")[0].children.map(tr => tr.children.map(td => td.textContent));
const linksOf = element => element.all("a").map(a => a.href);
const selectOf = (p, column) => p.$("view").all("select").find(select => select.getAttribute("aria-label") === column);
const chosenIn = select => select.children[select.selectedIndex].textContent;
function choose(select, text) {
  select.children.forEach(option => { option.selected = option.textContent === text; });
  assert.ok(select.children.some(option => option.selected), "no option " + text);
  select.dispatch("change");
}
const barOf = p => Object.fromEntries(p.$("tables").children.map(a => [a.childNodes[0].textContent, Number(a.children[0].textContent)]));

test("the fixed page shows nothing by itself and asks for no file", () => {
  const { markup, ids } = parsePage(html);
  // Without its script the page has no text but its title, which is the name of the database.
  assert.equal(markup.replace(/<title>ariadneX<\/title>/, "").replace(/<[^>]*>/g, "").trim(), "");
  assert.deepEqual(ids.map(e => e.id), ["ariadneX", "ariadneX-bar", "ariadneX-name", "ariadneX-tables", "ariadneX-text", "ariadneX-status", "ariadneX-view"]);
  assert.ok(ids.find(e => e.id === "ariadneX-text").hidden);
  // One script and one style, both inside the page, and nothing that brings a file, a picture or markup from a text.
  assert.equal(html.match(/<script/g).length, 1);
  assert.equal(html.match(/<style/g).length, 1);
  for (const word of ["<noscript", "<link", "<img", "<svg", "<canvas", "<iframe", "<object", "<embed", " src=", "url(", "@import", "http", "innerHTML", "outerHTML", "insertAdjacentHTML", "document.write", "eval(", "Function(", "fetch(", "XMLHttpRequest"]) {
    assert.ok(!html.includes(word), "the page has " + word);
  }
});

test("every fixed string of the script is classed: a name, a sign, a cause, or a word that the page never shows", () => {
  const found = listPageLiterals(html);
  for (const { line, text, pattern } of found) assert.ok(pattern || STRINGS.has(text), "line " + line + ": " + JSON.stringify(text) + " is not classed");
  for (const text of STRINGS.keys()) assert.ok(found.some(literal => !literal.pattern && literal.text === text), JSON.stringify(text) + " is classed and the script does not have it");
  // The signs are those of the design and no other.
  assert.deepEqual([...STRINGS].filter(([, group]) => group === "sign").map(([text]) => text), [NONE, AND, OF, "▲", "▼"]);
  // The words of a cause: those of a data file in the form of gmdb, and those of an address.
  assert.deepEqual([...STRINGS].filter(([, group]) => group === "cause").map(([text]) => text),
    ["missing receive()", "receive() returned ", "not loaded", ": ", "Unknown table: ", "Unknown record: ", "Unknown column: ", "Unknown value: ", " in "]);
});

test("the data file is taken whole: the bar lists the tables with their rows and the page opens on the first one", () => {
  const p = open();
  assert.equal(status(p), "");
  assert.equal(p.$("name").textContent, "ariadneX");
  assert.deepEqual(barOf(p), Object.fromEntries(Object.entries(D.tables).map(([name, T]) => [name, T.rows.length])));
  assert.deepEqual(Object.keys(barOf(p)), Object.keys(D.tables));
  assert.deepEqual(linksOf(p.$("tables")), Object.keys(D.tables).map(name => "#" + name));
  assert.equal(address(p), "#subjects");
  assert.equal(p.$("tables").children.find(a => a.getAttribute("aria-current") === "page").childNodes[0].textContent, "subjects");
  assert.equal(p.$("text").hidden, false);
  assert.equal(p.$("text").getAttribute("aria-label"), "subjects");
  assert.equal(p.window.thrown, undefined);
});

test("a data file that does not load, that does not call receive(), or that lacks what the page draws is refused in one line", () => {
  const refused = (p, cause) => {
    assert.equal(status(p), "ariadneX.js: " + cause);
    assert.equal(p.$("view").childNodes.length + p.$("tables").childNodes.length, 0);
    assert.equal(p.$("name").textContent, "");
    assert.ok(p.$("text").hidden);
  };
  refused(open("", {}), "not loaded");
  refused(open("", { "ariadneX.js": compile("var nothing = 1;") }), "missing receive()");
  refused(open("", { "ariadneX.js": "receive(" }), "missing receive()");
  refused(open("", { "ariadneX.js": compile('receive("other",{});') }), "receive() returned other");
  refused(open("", { "ariadneX.js": compile('receive("ariadneX",3);') }), "data");
  const program = D.tables.programs.rows.findIndex(row => row[D.tables.programs.columns.findIndex(c => c.name === "section")] !== null);
  const cases = [
    [V => { delete V.tables; }, "tables"],
    [V => { V.tables = {}; }, "tables"],
    [V => { delete V.records; }, "records"],
    [V => { delete V.marked; }, "marked"],
    [V => { delete V.tables.courses.rows; }, "tables.courses"],
    [V => { V.tables.courses.keys = undefined; }, "tables.courses"],
    [V => { V.tables.courses.columns[0].kind = "date"; }, "tables.courses.columns"],
    [V => { delete V.tables.courses.columns[3].many; }, "tables.courses.columns"],
    [V => { V.tables.courses.columns[0].collection = "nothing"; }, "tables.courses.columns"],
    [V => { V.pages.table = "nothing"; }, "pages"],
    [V => { V.pages.column = "nothing"; }, "pages"],
    [V => { V.fields.page = { kind: "nothing" }; }, "fields.page"],
    [V => { delete V.names.plans; }, "names.plans"],
    [V => { delete V.records.courses["ASU.BIO160"].name; }, "records.courses.ASU.BIO160"],
    [V => { V.records.courses["ASU.BIO160"].sections = { title: "Objectives" }; }, "records.courses.ASU.BIO160.sections"],
    [V => { V.records.courses["ASU.BIO160"].subjects = ["nothing"]; }, "records.courses.ASU.BIO160.subjects"],
    [V => { V.records.plans["bioengineering.Harvard"].courses[0].subject = "nothing"; }, "records.plans.bioengineering.Harvard.courses"],
    [V => { delete V.tables.routes; }, "records.routes"],
    [V => { V.tables.courses.keys.pop(); }, "tables.courses.keys"],
    [V => { V.tables.courses.keys[0] = "ASU.NOTHING"; }, "tables.courses.keys"],
    [V => { V.tables.courses.rows[3].pop(); }, "tables.courses.rows[3]"],
    [V => { V.tables.courses.rows[0][0] = "Nowhere"; }, "tables.courses.rows[0].university"],
    [V => { V.tables.courses.rows[0][3] = "anatomy"; }, "tables.courses.rows[0].subjects"],
    [V => { V.tables.courses.rows[0][8] = "TRUE"; }, "tables.courses.rows[0].confirmed"],
    [V => { V.tables.subjects.rows[0][4] = "17"; }, "tables.subjects.rows[0].universities"],
    [V => { V.tables.programs.columns.find(c => c.name === "section").part.table = "plans"; }, "tables.programs.columns.section.part"],
    [V => { V.tables.programs.rows[program][V.tables.programs.columns.findIndex(c => c.name === "section")] = "Nothing"; }, "tables.programs.rows[" + program + "].section"]
  ];
  for (const [change, cause] of cases) refused(openChanged(change), cause);
  // The same change that breaks nothing is taken: the notes, which the page does not draw.
  assert.equal(status(openChanged(V => { V.notes = { confirmed: "A current distance section" }; })), "");
});

test("an address that names what the file does not have fails, says it, and leaves what was shown", () => {
  const p = open("#courses?university=Harvard&+name");
  assert.equal(status(p), "");
  const shown = p.$("view").texts, bar = p.$("tables").texts;
  const cases = [
    ["#nothing", "Unknown table: nothing"],
    ["#constructor", "Unknown table: constructor"],
    ["#%E0%A4%A", "Unknown table: %E0%A4%A"],
    ["#courses/Harvard.NOTHING", "Unknown record: Harvard.NOTHING in courses"],
    ["#courses/Harvard.BIOSE65c?subjects=physio", "Unknown record: Harvard.BIOSE65c?subjects=physio in courses"],
    ["#sources/Harvard2026ar", "Unknown record: Harvard2026ar in sources"],
    ["#courses?nothing=1", "Unknown column: nothing in courses"],
    ["#courses?+nothing", "Unknown column: nothing in courses"],
    ["#courses?university=Harvard&-nothing", "Unknown column: nothing in courses"],
    ["#courses?university=Nowhere", "Unknown value: Nowhere in courses.university"],
    ["#courses?university", "Unknown value:  in courses.university"],
    ["#courses?subjects=Physiology", "Unknown value: Physiology in courses.subjects"],
    ["#courses?confirmed=true", "Unknown value: true in courses.confirmed"]
  ];
  for (const [hash, cause] of cases) {
    p.go(hash);
    assert.equal(status(p), cause);
    assert.equal(address(p), hash);
    assert.deepEqual(p.$("view").texts, shown);
    assert.deepEqual(p.$("tables").texts, bar);
  }
  // The next address that names what the file has is shown, and the cause goes.
  p.go("#subjects/physio");
  assert.equal(status(p), "");
  assert.equal(p.$("view").all("h1")[0].textContent, "Physiology");
  // A first address that fails shows its cause and nothing else.
  const first = open("#nothing");
  assert.equal(status(first), "Unknown table: nothing");
  assert.equal(first.$("view").childNodes.length + first.$("tables").childNodes.length, 0);
  first.go("#careers");
  assert.equal(status(first), "");
  assert.equal(bodyOf(tableIn(first.$("view"))).length, D.tables.careers.rows.length);
});

test("an address is written in one form: filters in the order of the columns, then the order and the text", () => {
  const forms = [
    ["", "#subjects"], ["#", "#subjects"], ["#courses?", "#courses"], ["#courses?&&", "#courses"],
    ["#courses?subjects=physio", "#courses?subjects=physio"],
    ["#courses?confirmed=FALSE&subjects=transport&university=JHU", "#courses?university=JHU&subjects=transport&confirmed=FALSE"],
    ["#courses?=anatomy&-name&level=Graduate", "#courses?level=Graduate&-name&=anatomy"],
    ["#courses?university=Harvard&university=JHU", "#courses?university=JHU"],
    ["#courses?+name&-credits", "#courses?-credits"],
    ["#courses?level", "#courses?level="],
    ["#courses?=EML 6934", "#courses?=EML%206934"],
    ["#courses/Harvard.BIOSE65c", "#courses/Harvard.BIOSE65c"],
    ["#programs?title=" + encodeURIComponent("Universal Learner Courses, per course"), "#programs?title=Universal%20Learner%20Courses%2C%20per%20course"]
  ];
  for (const [typed, written] of forms) {
    const p = open(typed);
    assert.equal(status(p), "", typed);
    assert.equal(address(p), written, typed);
    assert.deepEqual(p.entries, [written], typed);
    // The written form names the same view.
    assert.deepEqual(open(written).$("view").texts, p.$("view").texts, typed);
  }
});

test("each table is a list of its listed columns, with every row, the name of each record named and the address of each one", () => {
  const p = open();
  for (const [name, T] of Object.entries(D.tables)) {
    p.go("#" + name);
    const panel = p.$("view").children[0], t = tableIn(panel), rows = t.all("tbody")[0].children;
    assert.equal(p.$("view").children.length, 1);
    assert.deepEqual(panel.children[0].children.slice(0, 2).map(e => e.textContent), [name, String(T.rows.length)]);
    assert.deepEqual(headOf(t), listedOf(T).map(j => T.columns[j].name));
    assert.deepEqual(bodyOf(t), T.rows.map((row, i) => rowText(name, i)));
    assert.deepEqual(rows.map(linksOf), T.rows.map((row, i) => rowLinks(name, i)));
    // A drop-down for each listed column that has one, named after its column, which it shows without a choice.
    const selects = panel.all("select");
    assert.deepEqual(selects.map(select => select.getAttribute("aria-label")), T.columns.filter(c => c.listed && c.filtered).map(c => c.name));
    assert.deepEqual(selects.map(chosenIn), selects.map(select => select.getAttribute("aria-label")));
    assert.equal(p.$("text").getAttribute("aria-label"), name);
  }
  // The list of courses leaves four columns to the view of a course.
  p.go("#courses");
  assert.deepEqual(headOf(tableIn(p.$("view"))), ["university", "name", "subjects", "programs", "level", "credits", "format", "confirmed", "careers", "subjectCareers", "works", "sections"]);
});

test("a drop-down lists the values of its column, and a choice filters the list and goes to the address", () => {
  const p = open("#courses");
  // Records by their name in the order of their table; texts in order; the sign for the cells without a value.
  const universities = D.tables.universities.keys.filter(key => rowsWith("courses", "university", key).length);
  assert.deepEqual(selectOf(p, "university").children.map(option => option.textContent), ["university", ...universities.map(key => nameOf("universities", key))]);
  assert.deepEqual(selectOf(p, "level").children.map(option => option.textContent), ["level", NONE, "Graduate", "Undergraduate"]);
  assert.deepEqual(selectOf(p, "confirmed").children.map(option => option.textContent), ["confirmed", "FALSE", "TRUE"]);
  assert.equal(selectOf(p, "format").children.length, 2 + new Set(D.tables.courses.rows.map(row => row[7]).filter(v => v !== null)).size);
  const expectRows = (hash, rows) => {
    assert.equal(address(p), hash);
    assert.deepEqual(bodyOf(tableIn(p.$("view"))), rows.map(i => rowText("courses", i)));
    assert.equal(p.$("view").children[0].children[0].children[1].textContent, String(rows.length));
  };
  choose(selectOf(p, "subjects"), "Physiology");
  const physio = rowsWith("courses", "subjects", "physio");
  expectRows("#courses?subjects=physio", physio);
  assert.equal(chosenIn(selectOf(p, "subjects")), "Physiology");
  assert.equal(selectOf(p, "subjects").className, "on");
  assert.equal(selectOf(p, "level").className, "");
  // A cell of several values is in the list of each one: the course of anatomy and physiology.
  assert.ok(physio.map(i => D.tables.courses.keys[i]).includes("Harvard.BIOSE65c"));
  assert.ok(rowsWith("courses", "subjects", "anatomy").map(i => D.tables.courses.keys[i]).includes("Harvard.BIOSE65c"));
  choose(selectOf(p, "confirmed"), "FALSE");
  expectRows("#courses?subjects=physio&confirmed=FALSE", physio.filter(i => rowsWith("courses", "confirmed", "FALSE").includes(i)));
  choose(selectOf(p, "level"), NONE);
  const none = rowsWith("courses", "level", "");
  expectRows("#courses?subjects=physio&level=&confirmed=FALSE", physio.filter(i => rowsWith("courses", "confirmed", "FALSE").includes(i) && none.includes(i)));
  assert.equal(chosenIn(selectOf(p, "level")), NONE);
  // The name of the column takes the choice away.
  choose(selectOf(p, "subjects"), "subjects");
  choose(selectOf(p, "confirmed"), "confirmed");
  expectRows("#courses?level=", none);
  assert.equal(none.length, D.tables.courses.rows.filter(row => row[5].length === 0).length);
  assert.ok(none.length > 0 && none.length < D.tables.courses.rows.length);
  // Each choice is a step of the history: going back puts the one before.
  p.window.history.back();
  expectRows("#courses?level=&confirmed=FALSE", none.filter(i => rowsWith("courses", "confirmed", "FALSE").includes(i)));
  assert.equal(chosenIn(selectOf(p, "confirmed")), "FALSE");
  // A column that the list leaves aside has its drop-down while the address filters by it.
  p.go("#courses?own=FALSE");
  assert.equal(chosenIn(selectOf(p, "own")), "FALSE");
  expectRows("#courses?own=FALSE", rowsWith("courses", "own", "FALSE"));
  assert.ok(!headOf(tableIn(p.$("view"))).includes("own"));
  p.go("#courses");
  assert.equal(selectOf(p, "own"), undefined);
});

test("the name of a column orders the list by it, then in reverse, then as the table; a cell without a value comes last", () => {
  const p = open("#subjects"), T = D.tables.subjects, at = name => T.columns.findIndex(c => c.name === name);
  const header = name => tableIn(p.$("view")).all("th").find(th => th.childNodes[0].textContent.startsWith(name) && th.all("a")[0].childNodes[0].textContent === name);
  const keysShown = () => bodyOf(tableIn(p.$("view"))).map(cells => cells[0]);
  const byCount = T.rows.map((row, i) => i).sort((a, b) => T.rows[a][at("courses")] - T.rows[b][at("courses")] || a - b);
  assert.deepEqual(linksOf(tableIn(p.$("view")).all("thead")[0]), T.columns.map(c => "#subjects?+" + c.name));
  p.go(header("courses").all("a")[0].href);
  assert.equal(address(p), "#subjects?+courses");
  assert.deepEqual(keysShown(), byCount.map(i => T.keys[i]));
  assert.deepEqual(header("courses").texts, ["courses", "▲"]);
  assert.equal(header("courses").getAttribute("aria-sort"), "ascending");
  assert.equal(header("title").getAttribute("aria-sort"), null);
  p.go(header("courses").all("a")[0].href);
  assert.equal(address(p), "#subjects?-courses");
  assert.deepEqual(keysShown(), T.rows.map((row, i) => i).sort((a, b) => T.rows[b][at("courses")] - T.rows[a][at("courses")] || a - b).map(i => T.keys[i]));
  assert.deepEqual(header("courses").texts, ["courses", "▼"]);
  assert.equal(header("courses").getAttribute("aria-sort"), "descending");
  p.go(header("courses").all("a")[0].href);
  assert.equal(address(p), "#subjects");
  assert.deepEqual(keysShown(), T.keys);
  assert.deepEqual(header("courses").texts, ["courses"]);
  // Counts order as numbers, not as texts: 5 before 11.
  assert.ok(byCount.map(i => T.rows[i][at("courses")]).some((n, k, all) => k && String(all[k - 1]) > String(n)));
  // Texts order as texts whatever the case, and the cells without a value stay last in both directions.
  const C = D.tables.courses, format = C.columns.findIndex(c => c.name === "format"), collator = new Intl.Collator("en");
  const filled = C.rows.map((row, i) => i).filter(i => C.rows[i][format] !== null), blank = C.rows.map((row, i) => i).filter(i => C.rows[i][format] === null);
  for (const [sign, turn] of [["+", 1], ["-", -1]]) {
    p.go("#courses?" + sign + "format");
    const expected = [...filled.sort((a, b) => turn * collator.compare(C.rows[a][format], C.rows[b][format]) || a - b), ...blank];
    assert.deepEqual(tableIn(p.$("view")).all("tbody")[0].children.map(tr => linksOf(tr)), expected.map(i => rowLinks("courses", i)));
  }
  // Credits are texts as the pages print them, so they order as texts.
  p.go("#courses?+credits");
  const credits = bodyOf(tableIn(p.$("view"))).map(cells => cells[5]).filter(text => text !== NONE);
  assert.deepEqual(credits, [...credits].sort(collator.compare));
  // The order stays with a filter, and the filter with the order.
  p.go("#courses?subjects=physio&-name");
  const heads = linksOf(tableIn(p.$("view")).all("thead")[0]);
  assert.equal(address(p), "#courses?subjects=physio&-name");
  assert.ok(heads.includes("#courses?subjects=physio") && heads.includes("#courses?subjects=physio&+university"));
});

test("the box searches the records of every table and their keys, whatever the case and the accents, and the bar counts the rows of each table", () => {
  const p = open("#courses");
  const type = text => { p.$("text").value = text; p.$("text").dispatch("input"); };
  type("Physiology");
  assert.equal(address(p), "#courses?=Physiology");
  assert.deepEqual(barOf(p), Object.fromEntries(Object.keys(D.tables).map(name => [name, rowsHolding(name, "Physiology").length])));
  assert.deepEqual(bodyOf(tableIn(p.$("view"))), rowsHolding("courses", "Physiology").map(i => rowText("courses", i)));
  assert.ok(barOf(p).courses > 0 && barOf(p).courses < D.tables.courses.rows.length && barOf(p).works > 0);
  // The links of the bar keep the text, so each table opens with its rows that hold it.
  assert.deepEqual(linksOf(p.$("tables")), Object.keys(D.tables).map(name => "#" + name + "?=Physiology"));
  p.go("#works?=Physiology");
  assert.deepEqual(bodyOf(tableIn(p.$("view"))), rowsHolding("works", "Physiology").map(i => rowText("works", i)));
  assert.equal(p.$("text").value, "Physiology");
  assert.equal(p.$("text").getAttribute("aria-label"), "works");
  // Case and accents do not tell two texts apart.
  const accent = D.tables.programs.rows.findIndex(row => /[áéíóú]/.test(row[2]));
  assert.ok(accent >= 0);
  const title = D.tables.programs.rows[accent][2];
  for (const text of [title, fold(title), title.toUpperCase()]) {
    p.go("#programs?=" + encodeURIComponent(text));
    assert.ok(bodyOf(tableIn(p.$("view"))).some(cells => cells[2] === title), text);
    assert.deepEqual(bodyOf(tableIn(p.$("view"))), rowsHolding("programs", title).map(i => rowText("programs", i)));
  }
  // A table without records is searched in its cells.
  p.go("#sources?=simplesyllabus");
  assert.deepEqual(bodyOf(tableIn(p.$("view"))), rowsHolding("sources", "simplesyllabus").map(i => rowText("sources", i)));
  assert.ok(barOf(p).sources > 0);
  // Typing keeps the filters and the order of the list, and is one step of the history, not one for each letter.
  const q = open("#courses?subjects=physio&-name");
  for (const text of ["H", "Ha", "Harvard"]) { q.$("text").value = text; q.$("text").dispatch("input"); }
  assert.equal(address(q), "#courses?subjects=physio&-name&=Harvard");
  assert.deepEqual(q.entries, ["#courses?subjects=physio&-name&=Harvard"]);
  assert.equal(chosenIn(selectOf(q, "subjects")), "Physiology");
  assert.equal(bodyOf(tableIn(q.$("view"))).length, rowsWith("courses", "subjects", "physio").filter(i => rowsHolding("courses", "Harvard").includes(i)).length);
  // Emptying the box takes the text from the address.
  q.$("text").value = ""; q.$("text").dispatch("input");
  assert.equal(address(q), "#courses?subjects=physio&-name");
  // From a record the text goes to the list of its table, and going back returns to the record.
  const r = open("#subjects/physio");
  assert.equal(r.$("text").value, "");
  r.$("text").value = "bio"; r.$("text").dispatch("input");
  assert.equal(address(r), "#subjects?=bio");
  assert.deepEqual(r.entries, ["#subjects/physio", "#subjects?=bio"]);
  r.window.history.back();
  assert.equal(address(r), "#subjects/physio");
  assert.equal(r.$("text").value, "");
  assert.deepEqual(barOf(r), Object.fromEntries(Object.entries(D.tables).map(([name, T]) => [name, T.rows.length])));
});

test("a row leads to its record, and a link inside it to the record that it names", () => {
  const p = open("#courses?subjects=physio"), rows = () => tableIn(p.$("view")).all("tbody")[0].children;
  const i = rowsWith("courses", "subjects", "physio")[0], key = D.tables.courses.keys[i];
  assert.equal(rows()[0].className, "row");
  // While a text of the row is selected, the click is not a choice.
  p.window.selection = "Harvard";
  rows()[0].children[1].dispatch("click");
  assert.equal(address(p), "#courses?subjects=physio");
  p.window.selection = "";
  // A click on a link of the row is of the link.
  rows()[0].all("a")[0].dispatch("click");
  assert.equal(address(p), "#courses?subjects=physio");
  rows()[0].children[1].dispatch("click");
  assert.equal(address(p), recordAddress("courses", key));
  assert.equal(p.$("view").all("h1")[0].textContent, nameOf("courses", key));
  // The name of a record in its row is a link to it as well.
  p.window.history.back();
  assert.equal(rows()[0].children[1].all("a")[0].href, recordAddress("courses", key));
  // A table without a field that names its records: the row takes the focus and Enter opens the record.
  p.go("#plans");
  assert.equal(rows()[0].tabIndex, 0);
  rows()[0].dispatch("keydown", { key: "a" });
  assert.equal(address(p), "#plans");
  rows()[0].dispatch("keydown", { key: "Enter" });
  assert.equal(address(p), recordAddress("plans", D.tables.plans.keys[0]));
  p.go("#courses");
  assert.equal(rows()[0].tabIndex, undefined);
  // The rows of a table without records lead nowhere.
  p.go("#rankings");
  assert.equal(rows()[0].className, "");
  rows()[0].children[1].dispatch("click");
  assert.equal(address(p), "#rankings");
});

// The names, the values and the signs that a view may show.
const allowed = (() => {
  const set = new Set([NONE, AND, OF, "TRUE", "FALSE", "ariadneX", ...Object.keys(D.tables)]);
  const addText = text => { for (const piece of piecesOf(text)) set.add(piece); };
  const walk = (value, marked) => {
    if (typeof value === "string") {
      addText(value);
      if (marked && value.startsWith("- ")) addText(value.slice(2));
      if (marked && titleOf(value) !== null) { addText(titleOf(value)); addText(value.slice(titleOf(value).length + 4)); }
    } else if (typeof value === "number") set.add(String(value));
    else if (value !== null && typeof value === "object") for (const [field, inner] of Object.entries(value)) { if (!Array.isArray(value)) set.add(field); walk(inner, marked); }
  };
  for (const [name, T] of Object.entries(D.tables)) {
    for (const c of T.columns) set.add(c.name);
    for (const row of T.rows) walk(row, false);
    for (const key of T.keys || []) set.add(key);
  }
  for (const records of Object.values(D.records)) for (const record of Object.values(records)) for (const [field, value] of Object.entries(record)) { set.add(field); walk(value, field === D.marked); }
  return set;
})();
// Every text of a view is a name, a value or a sign; a count of rows is a number.
function expectNoOtherText(element, where) {
  for (const text of element.texts) assert.ok(allowed.has(text) || /^\d+$/.test(text), where + " shows " + JSON.stringify(text));
  for (const select of element.all("select")) assert.ok(allowed.has(select.getAttribute("aria-label")), where);
}
// The heads of the panels of the view of a record, and what its facts read as, from the data file: the part of a
// text, the fields that the row does not show, the tables that name the record and, last, its references.
function expectedRecord(name, key) {
  const T = D.tables[name], row = T.rows[T.keys.indexOf(key)], record = D.records[name][key], naming = D.names[name];
  const facts = T.columns.map((c, j) => [c.name, cellText(c, row[j])]).filter(([column]) => column !== naming), heads = [], last = [];
  T.columns.forEach((c, j) => {
    if (!c.part || row[j] === null) return;
    const P = D.tables[c.part.table], k = P.columns.findIndex(x => x.name === c.part.column);
    P.rows.forEach((r, i) => { if (r[k].includes(key)) heads.push([c.part.table, OF, P.keys[i]]); });
  });
  const namedBy = table => Object.hasOwn(D.tables, table) && D.tables[table].columns.some(c => c.kind === "key" && c.collection === name);
  for (const [field, value] of Object.entries(record)) {
    const j = T.columns.findIndex(c => c.name === field), c = fieldKind(field, value);
    if (j >= 0 && JSON.stringify(value) === JSON.stringify(row[j]) || namedBy(field)) continue;
    if (c.many && value.length && typeof value[0] === "object") (field === "sources" ? last : heads).push([field, String(value.length)]);
    else if (c.kind === "text" && (typeof value === "string" || c.many && value.length)) heads.push([field]);
    else facts.push([field, cellText(c, value)]);
  }
  for (const [table, N] of Object.entries(D.tables)) N.columns.forEach(c => {
    const count = c.kind === "key" && c.collection === name ? rowsWith(table, c.name, key).length : 0;
    if (count) heads.push([table, String(count), c.name]);
  });
  return { facts, heads: [...heads, ...last] };
}
// Every value of a record is in its view: a text in its pieces, a key as the name of its record with its address,
// the key of a page and an address as themselves with theirs, a number and a flag as the tables write them.
function expectValues(name, key, view) {
  const texts = new Set(view.texts), links = new Set(linksOf(view)), T = D.tables[name];
  const walk = (field, value, top, raw, where) => {
    if (value === null) return;
    if (typeof value === "object") {
      for (const [inner, v] of Object.entries(value)) walk(Array.isArray(value) ? field : inner, v, top && Array.isArray(value), raw || top && field === D.pages.table, where + "." + inner);
      return;
    }
    const column = top ? T.columns.find(c => c.name === field) : undefined, c = column || fieldKind(field, value);
    const expectIn = (set, item) => assert.ok(set.has(item), where + ": " + JSON.stringify(item) + " is not in the view of " + key);
    if (typeof value !== "string") return expectIn(texts, typeof value === "boolean" ? flagOf(value) : String(value));
    if (c.kind === "key") { expectIn(texts, nameOf(c.collection, value)); return expectIn(links, recordAddress(c.collection, value)); }
    if (c.kind === "page") { expectIn(texts, value); return expectIn(links, pageAddress(value)); }
    if (c.kind === "url") { expectIn(texts, value); return expectIn(links, value); }
    if (raw) return expectIn(texts, value);
    const title = top && field === D.marked ? titleOf(value) : null, body = top && field === D.marked && value.startsWith("- ") ? value.slice(2) : value;
    for (const piece of title === null ? piecesOf(body) : [...piecesOf(title), ...piecesOf(value.slice(title.length + 4))]) expectIn(texts, piece);
    for (const page of citedIn(value)) expectIn(links, pageAddress(page));
  };
  for (const [field, value] of Object.entries(D.records[name][key])) walk(field, value, true, false, field);
}

test("the view of every record shows each of its values, the tables that name it, and no text that is not of the database", () => {
  const p = open();
  let count = 0;
  for (const [name, records] of Object.entries(D.records)) for (const key of Object.keys(records)) {
    p.go(recordAddress(name, key));
    assert.equal(status(p), "", key);
    const view = p.$("view"), top = view.children[0], expected = expectedRecord(name, key);
    assert.deepEqual(top.children[0].texts, [name, OF, key]);
    assert.equal(top.children[0].all("a")[0].href, "#" + name);
    assert.deepEqual(top.all("h1").map(h1 => h1.textContent), D.names[name] === null ? [] : [nameOf(name, key)]);
    assert.deepEqual(top.all("div", "facts")[0].children.map(fact => [fact.children[0].textContent, fact.childNodes.slice(1).map(node => node.textContent).join("")]), expected.facts, key);
    assert.deepEqual(view.children.slice(1).map(panel => panel.children[0].texts), expected.heads, key);
    expectValues(name, key, view);
    expectNoOtherText(view, key);
    count++;
  }
  assert.equal(count, Object.values(D.tables).reduce((sum, T) => sum + (T.keys ? T.keys.length : 0), 0));
  assert.ok(count > 800);
  // The lists too, and the bar.
  for (const name of Object.keys(D.tables)) { p.go("#" + name); expectNoOtherText(p.$("view"), name); expectNoOtherText(p.$("tables"), name); }
});

test("a null, an empty list and a list of one value in a record: the sign, the sign and the value", () => {
  const p = open("#courses/JHU.EN605633"), record = D.records.courses["JHU.EN605633"];
  assert.deepEqual([record.format, record.programs, record.level, record.sections, record.subjects, record.credits], [null, [], [], [], ["data"], ["3 Credits"]]);
  const facts = Object.fromEntries(p.$("view").all("div", "facts")[0].children.map(fact => [fact.children[0].textContent, fact.childNodes.slice(1).map(node => node.textContent).join("")]));
  assert.deepEqual([facts.format, facts.programs, facts.level, facts.sections, facts.subjects, facts.credits], [NONE, NONE, NONE, NONE, "Data Science", "3 Credits"]);
  assert.equal(facts.confirmed, "FALSE");
  assert.equal(facts.own, "TRUE");
});

test("the tables that name a record are under it with the rows that name it, each with the address of its list", () => {
  const p = open("#subjects/physio"), panels = () => p.$("view").children.slice(1);
  const block = (table, column) => panels().find(panel => { const texts = panel.children[0].texts; return texts[0] === table && texts[2] === column; });
  for (const [table, column] of [["careers", "subjects"], ["courses", "subjects"], ["works", "subjects"], ["careerSubjects", "subject"]]) {
    const rows = rowsWith(table, column, "physio"), panel = block(table, column);
    assert.equal(panel.children[0].all("a")[0].href, "#" + table + "?" + column + "=physio");
    assert.deepEqual(bodyOf(tableIn(panel)), rows.map(i => rowText(table, i)));
    assert.deepEqual(headOf(tableIn(panel)), listedOf(D.tables[table]).map(j => D.tables[table].columns[j].name));
    // The list of that address has the same rows.
    assert.deepEqual(bodyOf(tableIn(open(panel.children[0].all("a")[0].href).$("view"))), bodyOf(tableIn(panel)));
    // Under a record the names of the columns order nothing: the order is of the list.
    assert.equal(tableIn(panel).all("thead")[0].all("a").length, 0);
  }
  // The counts of the row of the subject are those of the rows under it.
  const row = D.tables.subjects.rows[D.tables.subjects.keys.indexOf("physio")];
  assert.equal(rowsWith("courses", "subjects", "physio").length, row[5]);
  assert.equal(rowsWith("works", "subjects", "physio").length, row[6]);
  // A table that names no row of the record is not under it.
  p.go("#courses/JHU.EN605633");
  assert.equal(panels().some(panel => panel.children[0].texts[0] === "works"), false);
  // The rankings of a university are the rows of their table, once: the field of the record is not drawn again.
  p.go("#universities/Harvard");
  assert.equal(panels().filter(panel => panel.children[0].texts[0] === "rankings").length, 1);
  assert.equal(bodyOf(tableIn(block("rankings", "university"))).length, D.records.universities.Harvard.rankings.length);
});

test("a program shows the part of the text of its route that its section titles, and no other part", () => {
  const p = open("#programs/Harvard.harvard-extension-school-course-registration");
  const lines = D.records.routes["open.Harvard"].text, from = lines.indexOf("**Harvard Extension School**"), next = lines.findIndex((line, n) => n > from && titleOf(line) !== null);
  assert.ok(from >= 0 && next > from);
  const panel = p.$("view").children[1];
  assert.deepEqual(panel.children[0].texts, ["routes", OF, "open.Harvard"]);
  assert.equal(panel.children[0].all("a")[0].href, "#routes/open.Harvard");
  assert.equal(panel.all("b")[0].textContent, "Harvard Extension School");
  assert.deepEqual(panel.all("li").map(li => li.textContent), lines.slice(from, next).filter(line => line.startsWith("- ")).map(line => readAs(line.slice(2))));
  assert.ok(panel.all("li").length > 5);
  assert.ok(!p.$("view").textContent.includes(titleOf(lines[next])));
  // The whole text is in the view of the route, with its lines in bold and its lists.
  p.go("#routes/open.Harvard");
  assert.deepEqual(p.$("view").all("b").filter(b => b.parentNode.tagName === "P").map(b => b.textContent), lines.map(titleOf).filter(title => title !== null));
  assert.deepEqual(p.$("view").all("li").map(li => li.textContent), lines.filter(line => line.startsWith("- ")).map(line => readAs(line.slice(2))));
  // A program without a route shows no part.
  const none = D.tables.programs.keys[D.tables.programs.rows.findIndex(row => row[3] === null)];
  p.go(recordAddress("programs", none));
  assert.ok(p.$("view").children.slice(1).every(block => block.children[0].texts[1] !== OF));
});

test("a text shows its marks and nothing else as a mark: a cite, several cites, a backslash, a bracket, a line in bold", () => {
  const p = open(), find = (test, where) => { const found = where.find(test); assert.ok(found !== undefined); return found; };
  // Several pages cited in one place, each with its address, and the sign between them.
  const [several, text] = find(([, value]) => /\[@\w+; @\w+\]/.test(value), Object.entries(D.records.courses).flatMap(([key, record]) => record.description.map(value => [key, value])));
  p.go(recordAddress("courses", several));
  const paragraph = find(e => e.textContent === readAs(text), p.$("view").all("p"));
  assert.deepEqual(linksOf(paragraph), citedIn(text).map(pageAddress));
  assert.ok(paragraph.texts.includes(AND));
  // A backslash writes the bracket after it, in a list and in a view.
  const work = D.tables.works.keys[D.tables.works.rows.findIndex(row => row[1] !== null && row[1].includes("\\["))];
  const author = D.records.works[work].author;
  p.go("#works");
  assert.ok(bodyOf(tableIn(p.$("view"))).some(cells => cells[1] === unescape(author)));
  assert.ok(!p.$("view").textContent.includes("\\"));
  p.go(recordAddress("works", work));
  assert.ok(p.$("view").texts.includes(unescape(author)));
  // A bracket that cites nothing stays as it is.
  const [bracket, plain] = find(([, value]) => value !== null && /\[[A-Z]-\]/.test(value), Object.entries(D.records.courses).map(([key, record]) => [key, record.requirements]));
  p.go(recordAddress("courses", bracket));
  assert.ok(p.$("view").textContent.includes(readAs(plain)));
  // The references of the pages are written as they are.
  p.go("#sources");
  assert.deepEqual(bodyOf(tableIn(p.$("view"))), D.tables.sources.rows.map(row => row.map(String)));
});

test("a link of the page opens a view at its top, and going back returns to where the view was left", () => {
  const p = open("#courses"), rows = () => tableIn(p.$("view")).all("tbody")[0].children;
  assert.deepEqual(p.scrolls, []);
  p.window.scrollY = 5000;
  rows()[300].children[1].dispatch("click");
  assert.deepEqual(p.scrolls, [0]);
  // The browser may leave any place meanwhile.
  p.window.scrollY = 300;
  p.window.history.back();
  assert.equal(address(p), "#courses");
  assert.deepEqual(p.scrolls, [0, 5000]);
  // A choice of the list moves nothing.
  choose(selectOf(p, "level"), "Graduate");
  assert.deepEqual(p.scrolls, [0, 5000]);
  // A link, as the browser follows it: the click and then the address.
  const a = rows()[0].all("a")[0];
  a.dispatch("click");
  p.go(a.href);
  assert.deepEqual(p.scrolls, [0, 5000, 0]);
  // An address written by hand, never left before, opens at its top.
  p.window.scrollY = 700;
  p.go("#works");
  assert.deepEqual(p.scrolls, [0, 5000, 0, 0]);
});

// The seven defects that the audit of the old viewer found (reader.audit/FINDINGS.md), each as a case of this page.

test("defect 1: a course of one university never stays under the filters of another", () => {
  const p = open("#courses?subjects=transport&university=JHU&confirmed=FALSE");
  assert.equal(address(p), "#courses?university=JHU&subjects=transport&confirmed=FALSE");
  const rows = rowsWith("courses", "subjects", "transport").filter(i => rowsWith("courses", "university", "JHU").includes(i) && rowsWith("courses", "confirmed", "FALSE").includes(i));
  assert.deepEqual(rows.map(i => D.tables.courses.keys[i]), ["JHU.EN545604"]);
  assert.deepEqual(bodyOf(tableIn(p.$("view"))), rows.map(i => rowText("courses", i)));
  const list = p.$("view").texts;
  // The course of Florida in the same subject has its own view, with its university and no trace of the filters.
  p.go("#courses/UF.EML6934");
  const facts = Object.fromEntries(p.$("view").all("div", "facts")[0].children.map(fact => [fact.children[0].textContent, fact.childNodes.slice(1).map(node => node.textContent).join("")]));
  assert.equal(facts.university, "Florida");
  assert.deepEqual(p.$("view").children[0].children[0].texts, ["courses", OF, "UF.EML6934"]);
  assert.ok(!p.$("view").textContent.includes("Johns Hopkins"));
  // Going back shows the list with its three filters, as it was.
  p.window.history.back();
  assert.equal(address(p), "#courses?university=JHU&subjects=transport&confirmed=FALSE");
  assert.deepEqual(p.$("view").texts, list);
  assert.deepEqual(["university", "subjects", "confirmed"].map(column => chosenIn(selectOf(p, column))), ["Johns Hopkins", "Transport Phenomena", "FALSE"]);
});

test("defect 2: every page that a record names has its reference, also the page of a course without a description", () => {
  const record = D.records.courses["JHU.EN605748"];
  assert.deepEqual([record.page, record.description], ["JHU2026az", []]);
  const p = open("#courses/JHU.EN605748");
  assert.ok(linksOf(p.$("view")).includes("#sources?key=JHU2026az"));
  const sources = p.$("view").children.slice(1).find(panel => panel.children[0].texts[0] === "sources");
  assert.ok(bodyOf(tableIn(sources)).some(cells => cells[0] === "JHU2026az"));
  p.go("#sources?key=JHU2026az");
  assert.equal(status(p), "");
  assert.deepEqual(bodyOf(tableIn(p.$("view"))), [D.tables.sources.rows.find(row => row[0] === "JHU2026az")]);
  assert.equal(chosenIn(selectOf(p, "key")), "JHU2026az");
  // Every key of a page in the fields of every record and in every cite is a row of the table of the pages.
  const pages = new Set(D.tables.sources.rows.map(row => row[0]));
  let named = 0;
  const walk = (field, value) => {
    if (value !== null && typeof value === "object") { for (const [inner, v] of Object.entries(value)) walk(Array.isArray(value) ? field : inner, v); return; }
    if (typeof value !== "string") return;
    for (const key of field === "page" ? [value] : citedIn(value)) { assert.ok(pages.has(key), key); named++; }
  };
  for (const records of Object.values(D.records)) for (const record of Object.values(records)) for (const [field, value] of Object.entries(record)) if (field !== "sources") walk(field, value);
  assert.ok(named > 3000);
});

test("defect 3: each route of enrollment has its own address, and coming back shows the same route", () => {
  const p = open("#universities/JHU");
  const routes = p.$("view").children.slice(1).find(panel => panel.children[0].texts[0] === "routes");
  assert.deepEqual(bodyOf(tableIn(routes)).map(cells => cells.slice(0, 2)), [["degrees", "Degrees"], ["graduate", "Non-Degree Graduate Study"], ["open", "Open Enrollment"]]);
  assert.equal(routes.children[0].all("a")[0].href, "#routes?university=JHU");
  p.go("#routes/degrees.JHU");
  const degrees = p.$("view").texts;
  assert.equal(p.$("view").all("h1")[0].textContent, "Degrees");
  assert.deepEqual(p.$("view").all("li").map(li => li.textContent), D.records.routes["degrees.JHU"].text.filter(line => line.startsWith("- ")).map(line => readAs(line.slice(2))));
  p.go("#routes/open.JHU");
  assert.equal(p.$("view").all("h1")[0].textContent, "Open Enrollment");
  assert.notDeepEqual(p.$("view").texts, degrees);
  // To the programs and back: the route is the one of the address, not the first of the university.
  p.go("#programs?university=JHU");
  p.go("#routes/degrees.JHU");
  p.go("#programs");
  p.window.history.back();
  assert.equal(address(p), "#routes/degrees.JHU");
  assert.deepEqual(p.$("view").texts, degrees);
});

test("defect 4: no control leads from a filtered list, or from one of its courses, to a course outside the filters", () => {
  const p = open("#courses?university=JHU&subjects=transport&confirmed=FALSE");
  const courses = element => linksOf(element).filter(href => href.startsWith("#courses/"));
  assert.deepEqual(courses(p.$("view")), ["#courses/JHU.EN545604"]);
  // The view of the course has no step to the course before or after it: the old arrows offered these two.
  p.go("#courses/JHU.EN545604");
  assert.deepEqual(courses(p.$("view")), []);
  assert.ok(!linksOf(p.$("view")).includes("#courses/UF.EML6934") && !linksOf(p.$("view")).includes("#courses/UTAustin.ME383M"));
  assert.equal(p.$("view").all("button").length, 0);
});

test("defect 5: no cover and no picture: the page opens on the list of the first table", () => {
  const p = open();
  assert.equal(address(p), "#subjects");
  assert.deepEqual(p.$("view").children.map(e => e.className), ["panel"]);
  assert.deepEqual(bodyOf(tableIn(p.$("view"))), D.tables.subjects.rows.map((row, i) => rowText("subjects", i)));
  for (const word of ["<img", "<svg", "<canvas", "<picture", "background-image", "url(", "data:image"]) assert.ok(!html.includes(word), word);
  assert.deepEqual([...new Set(p.root.elements.map(e => e.tagName))].sort(), ["A", "B", "DIV", "INPUT", "OPTION", "SELECT", "SPAN", "TABLE", "TBODY", "TD", "TH", "THEAD", "TR"]);
});

test("defect 6: the key of a course finds it in the list of courses, as its printed code does", () => {
  const p = open("#courses?=EML6934");
  assert.deepEqual(tableIn(p.$("view")).all("tbody")[0].children.map(tr => linksOf(tr)[1]), ["#courses/UF.EML6934"]);
  assert.equal(barOf(p).courses, 1);
  p.$("text").value = "EML 6934"; p.$("text").dispatch("input");
  assert.equal(address(p), "#courses?=EML%206934");
  assert.deepEqual(tableIn(p.$("view")).all("tbody")[0].children.map(tr => linksOf(tr)[1]), ["#courses/UF.EML6934"]);
  // The whole key, with its university, and whatever the case.
  for (const text of ["UF.EML6934", "uf.eml6934"]) assert.equal(bodyOf(tableIn(open("#courses?=" + text).$("view"))).length, 1);
});

test("defect 7: an address is compared whole, with what follows its question mark, which decides the rows", () => {
  const p = open("#careers/bioengineering");
  const heads = p.$("view").children.slice(1).map(panel => [panel.children[0].all("a")[0].href, Number(panel.children[0].texts[1])]);
  const byPrograms = rowsWith("courses", "careers", "bioengineering"), bySubjects = rowsWith("courses", "subjectCareers", "bioengineering");
  // The courses of the programs of the career and the courses of its subjects are two lists with two addresses.
  assert.ok(heads.some(([href, count]) => href === "#courses?careers=bioengineering" && count === byPrograms.length));
  assert.ok(heads.some(([href, count]) => href === "#courses?subjectCareers=bioengineering" && count === bySubjects.length));
  assert.notEqual(byPrograms.length, bySubjects.length);
  assert.equal(bySubjects.length, D.tables.careers.rows[D.tables.careers.keys.indexOf("bioengineering")][6]);
  // Without what follows the question mark the two would be the same address, the whole list.
  assert.equal(new Set(heads.map(([href]) => href)).size, heads.length);
  assert.equal(heads.filter(([href]) => href.split("?")[0] === "#courses").length, 2);
  assert.equal(bodyOf(tableIn(open("#courses?careers=bioengineering").$("view"))).length, byPrograms.length);
  assert.equal(bodyOf(tableIn(open("#courses?subjectCareers=bioengineering").$("view"))).length, bySubjects.length);
  assert.equal(bodyOf(tableIn(open("#courses").$("view"))).length, D.tables.courses.rows.length);
  // And a value that no row has is refused, not dropped.
  assert.equal(status(open("#courses?subjectCareers=nothing")), "Unknown value: nothing in courses.subjectCareers");
});
