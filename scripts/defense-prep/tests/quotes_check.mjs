// Run by test_page_scripts.py with Node, where it is installed.
import assert from "node:assert/strict";
import { findQuote, leadingQuote } from "../app/static/quotes.js";

const cut = (text, quote) => { const s = findQuote(text, quote); return s && text.slice(...s); };
assert.equal(cut("The views collect  49 times\nthe light.", "49 times the light"), "49 times\nthe light");
assert.equal(cut("It’s “Sharper” here", "it's \"sharper\""), "It’s “Sharper");
assert.equal(cut("a 149 times gain", "49 times"), null);
assert.equal(cut("first 49 then 490", "490"), "490");
assert.equal(cut("we measured the width of every bead", "we measured ... width of every bead"), "width of every bead");
assert.equal(cut("so the resolution improves", "the resolution $N$"), "the resolution");
assert.equal(cut("anything", "…"), null);
assert.equal(cut("", "x y"), null);
assert.equal(leadingQuote('"We checked it": by eye'), "We checked it");
assert.equal(leadingQuote("No quote"), null);
