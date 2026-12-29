// The fixed strings of the script of the page, each with its line in ariadneX.html and what it is.
//
//   node tests/strings.mjs
//
// prints them. The test of the page takes the same list and fails when the script has a string that this file does
// not class, or when this file classes one that the script no longer has.
import fs from "node:fs";
import { fileURLToPath } from "node:url";

// What a fixed string is. The page shows a name, a sign or a cause; it never shows the others as text.
export const CLASSES = {
  name: "the name of the database, of its data file and of the root of the page",
  sign: "a sign of the page, which is not a word",
  cause: "a cause of a file or of an address that the page refuses, or a piece of one",
  file: "a part of the data file, named in the cause of a file that lacks it",
  code: "a word of HTML, of the browser or of the data file that the page never shows",
  pattern: "a pattern that reads an address or the marks of a text"
};
export const STRINGS = new Map([
  ["ariadneX", "name"],
  ["–", "sign"], [" · ", "sign"], [" / ", "sign"], ["▲", "sign"], ["▼", "sign"],
  ["missing receive()", "cause"], ["receive() returned ", "cause"], ["not loaded", "cause"], [": ", "cause"],
  ["Unknown table: ", "cause"], ["Unknown record: ", "cause"], ["Unknown column: ", "cause"], ["Unknown value: ", "cause"], [" in ", "cause"],
  ["data", "file"], ["tables", "file"], ["records", "file"], ["names", "file"], ["fields", "file"], ["pages", "file"], ["marked", "file"],
  ["tables.", "file"], ["records.", "file"], ["names.", "file"], ["fields.", "file"], [".columns", "file"], [".columns.", "file"], [".part", "file"],
  [".keys", "file"], [".rows[", "file"], ["]", "file"], ["].", "file"], [".", "file"],
  // The kinds of what a column or a field holds, as the data file writes them.
  ["key", "code"], ["flag", "code"], ["count", "code"], ["text", "code"], ["url", "code"], ["page", "code"],
  // Elements, attributes, classes and events.
  ["script", "code"], ["a", "code"], ["b", "code"], ["code", "code"], ["div", "code"], ["h1", "code"], ["li", "code"], ["option", "code"], ["p", "code"],
  ["select", "code"], ["span", "code"], ["table", "code"], ["tbody", "code"], ["td", "code"], ["th", "code"], ["thead", "code"], ["tr", "code"], ["ul", "code"],
  ["aria-current", "code"], ["aria-label", "code"], ["aria-sort", "code"], ["ascending", "code"], ["descending", "code"], ["href", "code"],
  ["facts", "code"], ["head", "code"], ["k", "code"], ["line", "code"], ["n", "code"], ["named", "code"], ["on", "code"], ["panel", "code"], ["panel prose", "code"],
  ["path", "code"], ["row", "code"], ["scroll", "code"], ["sign", "code"], ["top", "code"],
  ["change", "code"], ["click", "code"], ["hashchange", "code"], ["input", "code"], ["keydown", "code"], ["Enter", "code"],
  // The ids of the fixed elements, after the name of the root; tables and text are two more of them.
  ["-", "code"], ["status", "code"], ["name", "code"], ["view", "code"],
  // Types, the language of the order of texts, the form that parts a letter from its accent, and pieces of an address.
  ["boolean", "code"], ["number", "code"], ["object", "code"], ["string", "code"], ["en", "code"], ["NFD", "code"], ["use strict", "code"],
  [".js", "code"], ["#", "code"], ["/", "code"], ["?", "code"], ["&", "code"], ["=", "code"], ["+", "code"], ["\n", "code"], ["\\", "code"], ["- ", "code"],
  ["$1", "code"], ["", "code"]
]);

// The string and pattern literals of a script, with the line of each one. A comment holds none.
export function listLiterals(script, firstLine = 1) {
  const found = [];
  let line = firstLine, last = "";
  for (let i = 0; i < script.length;) {
    const ch = script[i], two = script.slice(i, i + 2);
    if (ch === "\n") { line++; i++; continue; }
    if (two === "//") { i = script.indexOf("\n", i); continue; }
    if (two === "/*" || ch === "`") throw new Error("line " + line + ": the list does not read a block comment or a template");
    if (ch === '"' || ch === "'") {
      let end = i + 1;
      while (script[end] !== ch) end += script[end] === "\\" ? 2 : 1;
      found.push({ line, text: JSON.parse('"' + script.slice(i + 1, end).replace(/\\'/g, "'").replace(/(?<!\\)"/g, '\\"') + '"'), pattern: false });
      i = end + 1; last = ch; continue;
    }
    // A slash opens a pattern where a value may start: after an operator or an opening, not after a value.
    if (ch === "/" && /[(,=:[!&|?{};>+\-*]/.test(last)) {
      let end = i + 1, inClass = false;
      while (script[end] !== "/" || inClass) {
        if (script[end] === "\\") { end += 2; continue; }
        if (script[end] === "[") inClass = true;
        if (script[end] === "]") inClass = false;
        end++;
      }
      end++;
      while (/[a-z]/.test(script[end])) end++;
      found.push({ line, text: script.slice(i, end), pattern: true });
      i = end; last = "/"; continue;
    }
    if (!/\s/.test(ch)) last = ch;
    i++;
  }
  return found;
}
// The literals of the script of the page, with their lines in the file of the page.
export function listPageLiterals(html) {
  const at = html.indexOf("<script>") + "<script>".length;
  return listLiterals(html.slice(at, html.indexOf("</script>", at)), html.slice(0, at).split("\n").length);
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const html = fs.readFileSync(new URL("../ariadneX.html", import.meta.url), "utf8");
  for (const { line, text, pattern } of listPageLiterals(html)) console.log([line, pattern ? "pattern" : STRINGS.get(text) ?? "UNCLASSED", JSON.stringify(text)].join("\t"));
}
