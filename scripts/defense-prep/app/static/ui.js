// Small helpers: elements, Markdown with formulas, requests, messages.

export function h(tag, props = {}, ...children) {
  const el = document.createElement(tag);
  for (const [key, value] of Object.entries(props || {})) {
    if (value === null || value === undefined || value === false) continue;
    if (key.startsWith("on")) el.addEventListener(key.slice(2), value);
    else if (key in el && !["list", "form"].includes(key)) el[key] = value;
    else el.setAttribute(key, value === true ? "" : value);
  }
  el.append(...children.flat(Infinity).filter((c) => c !== null && c !== undefined && c !== false));
  return el;
}

let known = new Set(), pictures = new Set();
export const setPictures = (numbers) => { pictures = new Set(numbers); };
export const setKnownIds = (ids) => { known = new Set(ids); };
export const linkTo = (id) => `#/${{ Q: "questions", C: "concepts", T: "tasks" }[id[0]]}/${id}`;

let parser;
function markdown() {
  if (parser) return parser;
  parser = window.markdownit({ html: false, linkify: false });
  parser.inline.ruler.before("escape", "math", (state, silent) => {
    const { src, pos } = state;
    if (src[pos] !== "$" || /\s/.test(src[pos + 1] || " ")) return false;
    let end = pos + 1;
    while ((end = src.indexOf("$", end)) !== -1 && (src[end - 1] === "\\" || /\s/.test(src[end - 1]))) end += 1;
    if (end === -1 || end === pos + 1) return false;
    if (!silent) state.push("math", "", 0).content = src.slice(pos + 1, end);
    state.pos = end + 1;
    return true;
  });
  parser.renderer.rules.math = (tokens, i) => window.katex.renderToString(tokens[i].content, { throwOnError: false });
  return parser;
}

export function md(text, { inline = false, plain = false } = {}) {
  const el = h(inline ? "span" : "div", { className: inline ? "" : plain ? "prose ui" : "prose" });
  el.innerHTML = inline ? markdown().renderInline(text) : markdown().render(text);
  const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, {
    acceptNode: (n) => (n.parentElement.closest("a, .katex, code") ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT),
  });
  const nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  if (!inline) {
    for (const node of nodes) {
      const parts = node.data.split(/\b([QCT]-\d{3}|Figures?\s(?:\d|[A-Z])\.\d+)\b/);
      if (parts.length > 1) node.replaceWith(...parts.map((p, i) => {
        const figure = i % 2 && p.startsWith("Figure") && p.split(/\s/)[1];
        if (figure && pictures.has(figure)) return h("button", { className: "figlink", "data-figure": figure }, p);
        return i % 2 && known.has(p) ? h("a", { href: linkTo(p) }, p) : p;
      }));
    }
  }
  return el;
}

const token = document.querySelector("meta[name=token]").content;

export class ApiError extends Error {
  constructor(data) {
    super(data.error || "Something went wrong.");
    Object.assign(this, { problems: data.problems || [], conflict: data.conflict, claude: data.claude });
  }
}

async function request(path, body, signal) {
  let response;
  try {
    response = await fetch(path, {
      method: body === undefined ? "GET" : "POST", signal,
      headers: { "X-Token": token, "Content-Type": "application/json" },
      body: body === undefined ? undefined : JSON.stringify(body),
    });
  } catch (error) {
    if (error.name === "AbortError") throw error;
    throw new ApiError({ error: "The practice app is not running. Start it again, then reload this page." });
  }
  if (!response.ok) throw new ApiError(await response.json().catch(() => ({})));
  return response;
}

export const api = async (path, body) => (await request(path, body)).json();

// Read a stream of one JSON object per line; returns the last event.
export async function stream(path, body, onEvent = () => {}, signal) {
  const reader = (await request(path, body, signal)).body.pipeThrough(new TextDecoderStream()).getReader();
  let buffer = "", last = null;
  for (;;) {
    const { value, done } = await reader.read();
    buffer += value || "";
    const lines = buffer.split("\n");
    buffer = lines.pop();
    for (const line of lines) {
      last = JSON.parse(line);
      if (last.type === "error") throw new ApiError(last);
      onEvent(last);
    }
    if (done) break;
  }
  if (last?.type !== "done") throw new ApiError({ error: "The reply stopped early. Try again.", claude: true });
  return last;
}

export function say(message, { ok = false, problems = [] } = {}) {
  const box = h("div", { className: `alert${ok ? " ok" : ""}` },
    h("div", {}, message, problems.length ? h("ul", { className: "small" }, problems.map((p) => h("li", {}, p))) : null),
    h("button", { className: "plain", onclick: () => box.remove() }, "Close"));
  const area = document.getElementById("alerts");
  if (ok) area.querySelectorAll(".ok").forEach((el) => el.remove());
  area.append(box);
  if (ok) setTimeout(() => box.remove(), 3500);
}

export const fail = (error) => {
  if (error.name !== "AbortError") say(error.message, { problems: error.problems });
  if (!(error instanceof ApiError) && error.name !== "AbortError") console.error(error);
};

// Run an action from a button: the button waits, and errors are shown.
export const run = (action) => async (event) => {
  const button = event?.currentTarget;
  if (button?.disabled) return;
  if (button) button.disabled = true;
  try { await action(event); } catch (error) { fail(error); } finally { if (button) button.disabled = false; }
};

export const NAMES = { "not yet": "Not yet", shaky: "Shaky", solid: "Solid", stalled: "Stalled" };
export const tag = (text, kind = "") => h("span", { className: `tag ${kind}` }, text);
export const mark = (value) => tag(NAMES[value], value === "not yet" ? "" : value);
export const plural = (n, one, many = `${one}s`) => `${n} ${n === 1 ? one : many}`;
export const clock = (s) => `${String(Math.floor(s / 60)).padStart(2, "0")}:${String(Math.floor(s % 60)).padStart(2, "0")}`;
export const words = (text) => (text.trim() ? text.trim().split(/\s+/).length : 0);
export const spoken = (text) => Math.round((words(text) / 145) * 60);  // an ordinary speaking pace, words a minute

export function section(title, ...content) {
  return h("section", { className: "section" }, h("h2", {}, title), content);
}

export function wordDiff(before, after) {
  const a = before.split(/(\s+)/), b = after.split(/(\s+)/);
  let start = 0, enda = a.length, endb = b.length;
  while (start < enda && start < endb && a[start] === b[start]) start += 1;
  while (enda > start && endb > start && a[enda - 1] === b[endb - 1]) { enda -= 1; endb -= 1; }
  const x = a.slice(start, enda), y = b.slice(start, endb), out = [];
  const add = (kind, text) => {
    if (out.at(-1)?.kind === kind) out.at(-1).text += text; else out.push({ kind, text });
  };
  add("", a.slice(0, start).join(""));
  if (x.length * y.length > 9e6) { add("del", x.join("")); add("ins", y.join("")); } else {
    const w = y.length + 1, t = new Uint16Array((x.length + 1) * w);
    for (let i = x.length - 1; i >= 0; i -= 1) {
      for (let j = y.length - 1; j >= 0; j -= 1) {
        t[i * w + j] = x[i] === y[j] ? t[(i + 1) * w + j + 1] + 1 : Math.max(t[(i + 1) * w + j], t[i * w + j + 1]);
      }
    }
    let i = 0, j = 0;
    while (i < x.length || j < y.length) {
      if (i < x.length && j < y.length && x[i] === y[j]) { add("", x[i]); i += 1; j += 1; }
      else if (j >= y.length || (i < x.length && t[(i + 1) * w + j] >= t[i * w + j + 1])) { add("del", x[i]); i += 1; }
      else { add("ins", y[j]); j += 1; }
    }
  }
  add("", a.slice(enda).join(""));
  // Fold short unchanged runs between two changes into them, so a rewritten sentence reads as one change.
  const parts = [];
  for (let i = 0; i < out.length;) {
    if (!out[i].kind) { parts.push(out[i]); i += 1; continue; }
    let del = "", ins = "";
    while (i < out.length && (out[i].kind || (i + 1 < out.length && words(out[i].text) < 4))) {
      if (out[i].kind !== "ins") del += out[i].text;
      if (out[i].kind !== "del") ins += out[i].text;
      i += 1;
    }
    if (del) parts.push({ kind: "del", text: del });
    if (del.trim() && ins.trim() && !/\s$/.test(del)) parts.push({ kind: "", text: " " });
    if (ins) parts.push({ kind: "ins", text: ins });
  }
  return h("div", { className: "diff", tabIndex: 0 }, parts.map((p) => (p.kind ? h(p.kind, {}, p.text) : p.text)));
}
