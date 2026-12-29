// The part of a browser that the page of the dashboard uses, for its tests in Node: elements built from the fixed
// markup of the page, an address with its history, and data files that load as scripts do. Nothing is drawn: a test
// reads the tree that the script of the page builds.
import vm from "node:vm";

class Node {
  parentNode = null;
  remove() {
    if (!this.parentNode) return;
    this.parentNode.childNodes.splice(this.parentNode.childNodes.indexOf(this), 1);
    this.parentNode = null;
  }
}
class Text extends Node {
  constructor(data) { super(); this.data = data; }
  get textContent() { return this.data; }
}
class Element extends Node {
  childNodes = [];
  attributes = new Map();
  listeners = new Map();
  className = "";
  hidden = false;
  value = "";
  constructor(tagName) { super(); this.tagName = tagName.toUpperCase(); }
  append(...nodes) {
    for (const given of nodes) {
      const node = typeof given === "string" ? new Text(given) : given;
      if (!(node instanceof Node)) throw new TypeError("append() takes texts and nodes, not " + String(given));
      node.remove();
      node.parentNode = this;
      this.childNodes.push(node);
    }
  }
  replaceChildren(...nodes) {
    for (const node of [...this.childNodes]) node.remove();
    this.append(...nodes);
  }
  get children() { return this.childNodes.filter(node => node instanceof Element); }
  get textContent() { return this.childNodes.map(node => node.textContent).join(""); }
  set textContent(text) { this.replaceChildren(String(text)); }
  setAttribute(name, value) { this.attributes.set(name, String(value)); }
  getAttribute(name) { return this.attributes.has(name) ? this.attributes.get(name) : null; }
  get href() { return this.getAttribute("href"); }
  set href(value) { this.setAttribute("href", value); }
  get selectedIndex() { return Math.max(0, this.children.findIndex(option => option.selected)); }
  addEventListener(type, listener) { this.listeners.set(type, [...(this.listeners.get(type) || []), listener]); }
  // An event on this element, heard by it and then by each element above it.
  dispatch(type, detail = {}) {
    const event = { type, target: this, ...detail };
    for (let node = this; node; node = node.parentNode) for (const listener of node.listeners.get(type) || []) listener(event);
  }
  closest(tagName) {
    for (let node = this; node; node = node.parentNode) if (node.tagName === tagName.toUpperCase()) return node;
    return null;
  }
  // Every element under this one, in the order of the tree, and every text.
  get elements() { return this.children.flatMap(child => [child, ...child.elements]); }
  get texts() { return this.childNodes.flatMap(node => node instanceof Text ? [node.data] : node.texts); }
  all(tagName, className) {
    return this.elements.filter(e => e.tagName === tagName.toUpperCase() && (className === undefined || e.className.split(" ").includes(className)));
  }
}

// The inline script of a page and the elements of its fixed markup that have an id.
export function parsePage(html) {
  const script = /<script>([\s\S]*?)<\/script>/.exec(html)[1];
  const markup = html.replace(/<script>[\s\S]*?<\/script>|<style>[\s\S]*?<\/style>/g, "");
  const ids = [...markup.matchAll(/<(\w+)([^>]*?)\sid="([^"]+)"([^>]*)>/g)].map(([, tagName, before, id, after]) => ({ tagName, id, hidden: /\shidden\b/.test(before + after) }));
  return { script, markup, ids };
}

// Opens the page at an address. files gives each file that the page may ask for as a script, by its name, compiled
// or as its source; one that is not there fails to load. Returns what a test handles: the elements by id, the address, the
// history, the scroll, and the window, whose globals the script of the page sees.
export function openPage(html, { files = {}, hash = "", selection = "" } = {}) {
  const { script, ids } = parsePage(html);
  const byId = new Map(ids.map(({ tagName, id, hidden }) => { const e = new Element(tagName); e.hidden = hidden; return [id, e]; }));
  const root = byId.get(ids[0].id);
  for (const [id, e] of byId) if (e !== root) root.append(e);
  const entries = [hash], heard = [], scrolls = [];
  let at = 0;
  const fire = () => { for (const listener of [...heard]) listener({ type: "hashchange" }); };
  const window = {
    location: {
      get hash() { return entries[at]; },
      set hash(value) {
        const next = value === "" || value === "#" ? "" : value[0] === "#" ? value : "#" + value;
        if (next === entries[at]) return;
        entries.splice(++at, Infinity, next);
        fire();
      }
    },
    history: {
      replaceState(state, title, url) { entries[at] = url; },
      pushState(state, title, url) { entries.splice(++at, Infinity, url); },
      back() { if (at > 0) { at--; fire(); } }
    },
    addEventListener(type, listener) { if (type === "hashchange") heard.push(listener); else throw new Error("the window has no " + type); },
    scrollY: 0,
    scrollTo(x, y) { window.scrollY = y; scrolls.push(y); },
    getSelection: () => window.selection,
    selection
  };
  const context = vm.createContext(window);
  window.window = window;
  const head = new Element("head"), document = { currentScript: null, head, getElementById: id => byId.get(id) || null, createElement: tagName => new Element(tagName) };
  // A script with a source runs when it enters the document, as the element that is running, and then says that
  // it loaded, also when its source fails; a file that is not there says that it did not.
  head.append = s => {
    Element.prototype.append.call(head, s);
    if (!Object.hasOwn(files, s.src)) return s.onerror();
    document.currentScript = s;
    try {
      if (typeof files[s.src] === "string") vm.runInContext(files[s.src], context); else files[s.src].runInContext(context);
    } catch (error) { window.thrown = error; }
    document.currentScript = null;
    s.onload();
  };
  window.document = document;
  vm.runInContext(script, context, { filename: "page.js" });
  return { window, root, scrolls, entries, $: id => byId.get(ids[0].id + "-" + id), go(value) { window.location.hash = value; } };
}
export const compile = source => new vm.Script(source);
