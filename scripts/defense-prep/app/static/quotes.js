// Find a phrase the judge quoted inside what was typed, and mark it there.

const plainChar = (c) => ({ "“": '"', "”": '"', "‘": "'", "’": "'", "–": "-", "—": "-" })[c] || c.toLowerCase();

// The text without case, curly quotes and extra spaces, with the original position of every character
function flat(text) {
  let out = "";
  const at = [];
  for (let i = 0; i < text.length; i += 1) {
    const c = /\s/.test(text[i]) ? " " : plainChar(text[i]);
    if (c === " " && (!out || out.endsWith(" "))) continue;
    out += c[0];
    at.push(i);
  }
  return { out, at };
}

export function findQuote(text, quote) {
  const { out, at } = flat(text);
  const pieces = quote.split(/\$[^$]*\$|…|\.\.\./).map((p) => flat(p).out.replace(/^[\s"'.,;:]+|[\s"'.,;:]+$/g, "")).sort((a, b) => b.length - a.length);
  for (const piece of pieces) {
    if (piece.length < 2) continue;
    for (let i = out.indexOf(piece); i !== -1; i = out.indexOf(piece, i + 1)) {
      const edge = (c) => c === undefined || !/[\p{L}\p{N}]/u.test(c);
      const starts = edge(out[i - 1]) || edge(piece[0]), ends = edge(out[i + piece.length]) || edge(piece.at(-1));
      if (starts && ends) return [at[i], at[i + piece.length - 1] + 1];
    }
  }
  return null;
}

// Marks each quote in the element; returns the ones that were found.
export function markQuotes(el, quotes) {
  return quotes.filter(({ text, className, label }) => {
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, { acceptNode: (n) => (n.parentElement.closest(".katex, sup") ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT) });
    const nodes = [];
    let all = "";
    while (walker.nextNode()) { nodes.push([walker.currentNode, all.length]); all += walker.currentNode.data; }
    const span = findQuote(all, text);
    if (!span) return false;
    const hits = nodes.map(([node, start]) => [node, Math.max(0, span[0] - start), Math.min(node.length, span[1] - start)]).filter(([, a, b]) => a < b);
    if (hits.some(([node]) => node.parentElement.closest("mark"))) return true;  // already marked by an earlier quote
    hits.forEach(([node, a, b], i) => {
      const mark = document.createElement("mark");
      mark.className = className;
      const part = a ? node.splitText(a) : node;
      if (b - a < part.length) part.splitText(b - a);
      part.replaceWith(mark);
      mark.append(part);
      if (label && i === hits.length - 1) mark.append(Object.assign(document.createElement("sup"), { textContent: label }));
    });
    return true;
  });
}

// '"We checked it": the reason' gives the quoted words, or null
export const leadingQuote = (text) => text.match(/^\s*["“]([^"”]+)["”]/)?.[1] ?? null;
