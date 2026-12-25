// State, routes, and every page except practice rounds.
import { h, md, api, stream, say, fail, run, tag, mark, plural, section, wordDiff, linkTo, setKnownIds, setPictures, NAMES } from "./ui.js";
import { practisePage, startQuestions, startQuick, startConcept, openExam, transcriptFor, inProgress, resumeNote, findSaved } from "./practise.js";
import { setFigures, figuresIn, figureStrip } from "./figures.js";

export const app = { state: null, byId: new Map() };

export function setState(state) {
  app.state = state;
  app.byId = new Map([...state.questions, ...state.concepts, ...state.tasks, ...state.errors].map((e) => [e.id, e]));
  setKnownIds(app.byId.keys());
  setPictures(Object.keys(state.figures));
  setFigures(state.figures);
}
export const save = async (path, body) => setState(await api(path, body));
export const go = (hash) => { if (location.hash === hash) show(); else location.hash = hash; };

const PAGES = [["today", "Today"], ["practise", "Practise"], ["questions", "Questions"], ["concepts", "Concepts"],
  ["tasks", "Tasks"], ["upkeep", "Upkeep"]];

async function saveEdits(edits, hashes = app.state.hashes, next = "Make your change again.") {
  try {
    await save("/api/save", { edits, hashes });
    return true;
  } catch (error) {
    if (!error.conflict) throw error;
    setState(await api("/api/state"));
    say(`The dossier changed on disk after this page loaded it, so nothing was saved. ${next}`);
    return false;
  }
}

// How a question stands by the log: solid, once (one solid round), shaky, stalled, or never asked
function standing(id) {
  const { history, finished } = app.state.progress;
  const last = history[id].at(-1);
  if (!last) return app.byId.get(id).fields.Readiness === "shaky" ? "shaky" : "";
  if (finished.includes(id)) return "solid";
  return last.outcome === "solid" ? "once" : last.outcome;
}
const STANDING = { "": "not asked yet", once: "solid once", solid: "solid two rounds running", shaky: "shaky", stalled: "stalled" };

function questionMap() {
  const dot = (id) => {
    const s = standing(id), title = `${id} ${app.byId.get(id).title} (${STANDING[s]})`;
    return h("a", { className: `dot ${s}`, href: linkTo(id), title, "aria-label": title }, String(Number(id.slice(2))));
  };
  const tiers = { A: "Tier A: likely, and costly if answered badly", B: "Tier B: plausible, or likely but easy", C: "Tier C: unlikely" };
  return h("div", { className: "map" },
    Object.entries(tiers).map(([tier, name]) => h("div", {}, h("h3", {}, name),
      h("div", { className: "dots" }, app.state.questions.filter((q) => q.fields.Tier === tier).map((q) => dot(q.id))))),
    h("div", { className: "legend" }, Object.entries(STANDING).map(([s, name]) => h("span", {}, h("i", { className: `dot ${s}` }), name))));
}

function todayPage() {
  const { progress: p, settings, tasks } = app.state;
  const goal = (name, done, total) => h("div", { className: "goal" }, h("span", {}, name),
    h("b", { className: "num" }, total ? `${done} / ${total}` : done ? "Done" : "Not yet"),
    total ? h("div", { className: "bar" }, h("i", { style: `width:${(100 * done) / total}%` })) : null);
  const days = settings.defense_date ? Math.round((new Date(settings.defense_date) - new Date(app.state.today)) / 864e5) : null;
  const left = p.tier_a.total - p.tier_a.done;
  const date = h("input", { type: "date", value: settings.defense_date, "aria-label": "Defense date",
    onchange: async (e) => { try { await save("/api/settings", { defense_date: e.target.value }); show(); } catch (error) { fail(error); } } });
  const next = p.order.slice(0, 5);
  const first = tasks.find((t) => t.id === p.tasks.find((id) => ["open", "do"].includes(app.byId.get(id).fields.Decision)));
  const upkeep = h("p", { className: "muted" }, "Checking the dossier against the thesis…");
  api("/api/upkeep").then((u) => {
    const issues = [u.problems.length ? plural(u.problems.length, "format problem") : null,
      u.stale.length ? `${plural(u.stale.length, "entry quotes", "entries quote")} text that has changed` : null,
      u.changes.commits.length || u.changes.uncommitted.length ? "the thesis or talk changed since your last recheck" : null].filter(Boolean);
    upkeep.replaceChildren(issues.length ? `To look at: ${issues.join("; ")}. ` : "Every quote matches the thesis, and the format is clean. ",
      h("a", { href: "#/upkeep" }, "Open upkeep"));
  }).catch(fail);
  return h("div", { className: "stack wide" },
    h("div", { className: "row between" }, h("h1", {}, days === null ? "Where you stand" : days > 0 ? `${plural(days, "day")} to the defense` : days === 0 ? "The defense is today" : "Where you stand"),
      h("label", { className: "row small muted" }, "Defense date", date)),
    resumeNote(),
    h("div", { className: "row" }, inProgress() ? h("a", { className: "button primary", href: "#/practise" }, "Go back to your round")
      : [next.length ? h("button", { className: "primary big", onclick: startQuick }, "Practise 15 minutes") : null, h("button", { className: "big", onclick: openExam }, "Mock exam, 45 minutes")],
    next.length && !inProgress() ? h("p", { className: "muted" }, `The short session starts with ${next[0]}, the first of what is next up.`) : null),
    h("div", { className: "two" },
      h("div", { className: "panel stack" }, h("h2", {}, "The questions"), questionMap()),
      h("div", { className: "stack wide" },
        section("Finish line", h("div", { className: "goals" },
          goal("Tier A solid two rounds running", p.tier_a.done, p.tier_a.total),
          goal("Concepts explained at the board", p.concepts.done, p.concepts.total),
          goal("One interrupted talk, start to end", p.talk, 0)),
        days > 0 && left ? h("p", { className: "small muted" }, `${plural(left, "tier-A question")} left. Two solid rounds each means at least ${Math.ceil((left * 2) / Math.max(1, days / 7))} answers a week.`) : null),
        next.length ? section("Next up", h("ul", { className: "list" }, next.map((id) => h("li", {}, h("a", { className: "item", href: linkTo(id) },
          h("span", { className: "id" }, id), h("span", {}, md(app.byId.get(id).title, { inline: true }))))))) : null,
        section("Only you can close these",
          h("p", {}, `${plural(p.waiting.length, "answer")} still ${p.waiting.length === 1 ? "needs" : "need"} evidence from you. Practice alone will not finish them.`),
          first ? h("p", {}, "Start with ", h("a", { href: linkTo(first.id) }, `${first.id}, ${first.title}`),
            ` (${first.fields.Effort} effort, ${plural(first.fields.Serves.split(",").length, "question")}).`) : null),
        section("Upkeep", upkeep))));
}

const filters = { text: "", tier: "", mark: "", kind: "", waiting: false };

function questionsPage(id) {
  if (id) return entryPage(id);
  const list = h("ul", { className: "list" }), count = h("p", { className: "small muted", "aria-live": "polite" });
  const update = () => {
    const needle = filters.text.toLowerCase();
    const found = app.state.questions.filter((q) => (!filters.tier || q.fields.Tier === filters.tier)
      && (!filters.kind || q.fields.Kind === filters.kind) && (!filters.mark || q.fields.Readiness === filters.mark)
      && (!filters.waiting || q.fields.Status === "needs-author-evidence")
      && (!needle || `${q.id} ${q.title} ${Object.values(q.fields).join(" ")}`.toLowerCase().includes(needle)));
    count.textContent = found.length ? plural(found.length, "question") : "No question matches. Clear a filter to see more.";
    list.replaceChildren(...found.map((q) => h("li", {}, h("a", { className: "item", href: linkTo(q.id) }, h("span", { className: "id" }, q.id),
      h("span", {}, md(q.title, { inline: true })), h("span", { className: "row" }, tag(`Tier ${q.fields.Tier}`),
        q.fields.Status === "needs-author-evidence" ? tag("Needs your evidence") : null, mark(q.fields.Readiness))))));
  };
  const pick = (key, label, options) => h("label", { className: "field" }, label, h("select", { onchange: (e) => { filters[key] = e.target.value; update(); } },
    [["", "All"], ...options].map(([v, n]) => h("option", { value: v, selected: filters[key] === v }, n))));
  update();
  return h("div", { className: "stack" }, h("h1", {}, "Questions"), h("div", { className: "filters" },
    h("label", { className: "field" }, "Search", h("input", { type: "search", value: filters.text, oninput: (e) => { filters.text = e.target.value; update(); } })),
    pick("tier", "Tier", ["A", "B", "C"].map((t) => [t, t])),
    pick("mark", "Readiness", ["not yet", "shaky", "solid"].map((m) => [m, NAMES[m]])),
    pick("kind", "Kind", [...new Set(app.state.questions.map((q) => q.fields.Kind))].sort().map((k) => [k, k[0].toUpperCase() + k.slice(1)])),
    h("label", { className: "check" }, h("input", { type: "checkbox", checked: filters.waiting, onchange: (e) => { filters.waiting = e.target.checked; update(); } }), "Needs my evidence")),
  count, list);
}

const missing = (id) => h("div", { className: "stack" }, h("h1", {}, `There is no entry ${id}`), h("a", { href: "#/questions" }, "See all questions"));

function readinessPicker(entry) {
  return h("label", { className: "row small" }, "Readiness", h("select", { onchange: run(async (e) => {
    if (await saveEdits([{ id: entry.id, field: "Readiness", value: e.target.value }])) say("Readiness saved.", { ok: true });
    show();
  }) }, ["not yet", "shaky", "solid"].map((m) => h("option", { value: m, selected: entry.fields.Readiness === m }, NAMES[m]))));
}

function links(value) {
  return value.toLowerCase() === "none" ? "None" : value.split(/[,\s]+/).filter(Boolean).map((id, i) => [i ? ", " : "", h("a", { href: linkTo(id), title: app.byId.get(id)?.title || "" }, id)]);
}

function entryPage(id) {
  const q = app.byId.get(id);
  if (!q) return missing(id);
  const f = q.fields, own = app.state.my_answers[id]?.text || "", rounds = app.state.progress.history[id];
  const box = h("textarea", { value: own, placeholder: "Say it the way you would say it. About 75 words is 30 seconds.", "aria-label": "Your own words" });
  return h("article", { className: "stack wide" },
    h("div", { className: "stack" }, h("p", { className: "muted num" }, id), h("h1", {}, md(q.title, { inline: true })),
      h("div", { className: "row" }, tag(`Tier ${f.Tier}`), tag(f.Kind), f.Status === "needs-author-evidence" ? tag("Needs your evidence", "shaky") : null, readinessPicker(q)),
      h("div", { className: "row" }, h("button", { className: "primary", onclick: () => startQuestions({ ids: [id] }) }, "Practise this question"),
        h("a", { className: "button", href: `#/edit/${id}` }, "Fix or edit"))),
    h("div", { className: "two" },
      h("div", { className: "stack wide" }, section("Question", md(f.Question)), figureStrip(figuresIn(Object.values(f).join("\n"))), section("Short answer", md(f["Short answer"])),
        section("In your own words", box, h("div", {}, h("button", { onclick: run(async () => {
          await save("/api/my-answer", { id, text: box.value }); say("Your version is saved.", { ok: true });
        }) }, "Save my version"))),
        section("Concede or defend", md(f["Concede or defend"])), section("Traps", md(f.Traps)), section("Follow-ups", md(f["Follow-ups"])),
        ["Full answer", "Evidence", "Variants"].map((k) => h("details", {}, h("summary", {}, k), md(f[k])))),
      h("div", { className: "stack wide" }, section("Why it bites", md(f["Why it bites"], { plain: true })), section("Trigger", md(f.Trigger, { plain: true })),
        section("Your tasks", h("p", {}, links(f.Tasks))), section("Concepts", h("p", {}, links(f.Concepts))),
        section("Text note", md(f["Text note"], { plain: true })),
        section("Rounds", rounds.length ? h("ul", { className: "list" }, rounds.map((r) => h("li", { className: "stack", style: "padding:8px 0;gap:3px" },
          h("div", { className: "row small" }, `Round ${r.round}, ${r.date}`, mark(r.outcome)), r.note ? md(r.note, { plain: true }) : null)))
          : h("p", { className: "muted" }, "Not asked yet.")))));
}

function conceptsPage(id) {
  if (!id) {
    return h("div", { className: "stack" }, h("h1", {}, "Concepts"),
      h("p", { className: "muted" }, "Explain each one in writing, then at a whiteboard without notes. It counts as solid only after both."),
      h("ul", { className: "list" }, app.state.concepts.map((c) => h("li", {}, h("a", { className: "item", href: linkTo(c.id) },
        h("span", { className: "id" }, c.id), h("span", {}, md(c.title, { inline: true })), mark(c.fields.Readiness))))));
  }
  const c = app.byId.get(id);
  if (!c) return missing(id);
  return h("article", { className: "stack wide" },
    h("div", { className: "stack" }, h("p", { className: "muted num" }, id), h("h1", {}, md(c.title, { inline: true })), h("div", { className: "row" }, readinessPicker(c)),
      h("div", { className: "row" }, h("button", { className: "primary", onclick: () => startConcept(id) }, "Explain this concept"),
        h("a", { className: "button", href: `#/edit/${id}` }, "Fix or edit"))),
    figureStrip(figuresIn(Object.values(c.fields).join("\n"))),
    ["One sentence", "Whiteboard", "Derivation", "Misconceptions", "Check yourself"].map((k) => section(k, md(c.fields[k]))),
    section("Questions that use it", h("p", {}, links(c.fields.Questions))));
}

const DECISIONS = { open: "Undecided", do: "Do it", skip: "Skip", done: "Done" };

function tasksPage(id) {
  const card = (t) => {
    const f = t.fields, open = t.id === id;
    return h("li", { id: t.id, className: "stack", style: "padding:18px 0" },
      h("div", { className: "row between" }, h("h2", {}, h("span", { className: "muted num" }, `${t.id} `), md(t.title, { inline: true })),
        h("div", { className: "choice", role: "group", "aria-label": `Decision for ${t.id}` }, Object.entries(DECISIONS).map(([v, name]) => h("button", {
          "aria-pressed": String(f.Decision === v), onclick: run(async () => { await saveEdits([{ id: t.id, field: "Decision", value: v }]); show(false); }) }, name)))),
      h("div", { className: "row" }, tag(`${f.Effort[0].toUpperCase()}${f.Effort.slice(1)} effort`),
        f["Answer stands without it"] === "no" ? tag("The answer does not stand without it", "stalled") : null,
        h("span", { className: "small" }, "Serves ", links(f.Serves))),
      md(f["Why it helps"], { plain: true }),
      h("details", { open }, h("summary", {}, "What to produce"), md(f.Produce), h("p", { style: "margin-top:10px" }, h("a", { href: `#/edit/${t.id}` }, "Fix or edit"))));
  };
  const all = app.state.progress.tasks.map((x) => app.byId.get(x));
  const active = all.filter((t) => ["open", "do"].includes(t.fields.Decision)), closed = all.filter((t) => !active.includes(t));
  if (id) queueMicrotask(() => document.getElementById(id)?.scrollIntoView());
  return h("div", { className: "stack wide" }, h("div", { className: "stack" }, h("h1", {}, "Tasks"),
    h("p", { className: "muted" }, "Evidence and reading only you can supply. Those an answer depends on come first, then those that serve the most questions.")),
  h("ul", { className: "list" }, active.map(card)), closed.length ? section("Closed", h("ul", { className: "list" }, closed.map(card))) : null);
}

const drafts = new Map();  // what you typed and what Claude proposed, kept while you look elsewhere

function editPage(id) {
  const entry = app.byId.get(id);
  if (!entry || id[0] === "E") return missing(id);
  const d = drafts.get(id) || { complaint: "", result: null, field: Object.keys(entry.fields).find((k) => /Short|One|Produce/.test(k)) };
  drafts.set(id, d);
  const redraw = () => { if (location.hash === `#/edit/${id}`) show(false); };
  const transcript = transcriptFor(id);
  const status = h("p", { className: "muted", "aria-live": "polite" }, d.busy ? h("span", { className: "waiting" }, d.busy) : "");
  const complaint = h("textarea", { value: d.complaint, disabled: Boolean(d.busy), oninput: (e) => { d.complaint = e.target.value; },
    placeholder: "For example: the parameters were chosen by eye, after a sweep ranked by sharpness." });
  const ask = async () => {
    if (!d.complaint.trim()) { say("Say what is wrong with the entry first."); return; }
    d.busy = "Claude is reading"; d.result = null; d.stop = new AbortController(); redraw();
    try {
      const result = await stream("/api/draft", { id, complaint: d.complaint, transcript }, (e) => {
        if (e.type === "reading" && e.name) { d.busy = `Reading ${e.name}`; document.querySelector("#main .waiting")?.replaceChildren(d.busy); }
      }, d.stop.signal);
      d.result = { ...result, edits: result.edits.map((e) => ({ ...e, accepted: !e.fills_placeholder })) };
    } catch (error) { fail(error); } finally { d.busy = null; redraw(); }
  };
  const result = d.result && h("div", { className: "stack wide" }, section("Claude's answer", md(d.result.summary)),
    d.result.questions.length ? h("div", { className: "warn stack" }, h("h3", {}, "Claude needs these facts from you. Add them above and ask again."), h("ul", {}, d.result.questions.map((x) => h("li", {}, md(x, { inline: true }))))) : null,
    d.result.dropped.length ? h("p", { className: "small muted" }, `Left out: ${d.result.dropped.join(" ")}`) : null,
    d.result.problems.length ? h("div", { className: "warn" }, h("h3", {}, "As drafted, this would not pass the format check:"), h("ul", {}, d.result.problems.map((p) => h("li", {}, p)))) : null,
    d.result.edits.map((e) => h("div", { className: "panel stack" },
      h("label", { className: "check" }, h("input", { type: "checkbox", checked: e.accepted, onchange: (x) => { e.accepted = x.target.checked; } }), h("h2", {}, `${e.id}, ${e.field}`)),
      h("p", {}, md(e.reason, { inline: true })), e.source ? h("p", { className: "small muted" }, "Source: ", md(e.source, { inline: true })) : null,
      e.fills_placeholder ? h("p", { className: "warn" }, "This removes a note marked [author: …]. Accept it only if the fact is really yours.") : null,
      wordDiff(e.before, e.value),
      h("details", {}, h("summary", {}, "Adjust the new text"), h("textarea", { className: "code", value: e.value, "aria-label": `New text of ${e.id} ${e.field}`, oninput: (x) => { e.value = x.target.value; } })))),
    d.result.edits.length ? h("div", { className: "row" }, h("button", { className: "primary", onclick: run(async () => {
      const chosen = d.result.edits.filter((e) => e.accepted).map(({ id: i, field, value }) => ({ id: i, field, value }));
      if (!chosen.length) { say("Tick at least one change to save."); return; }
      if (await saveEdits(chosen, d.result.hashes, "Ask Claude again, so that it sees the current text.")) { drafts.delete(id); say(`Saved ${plural(chosen.length, "change")}.`, { ok: true }); go(linkTo(id)); } else { d.result = null; redraw(); }
    }) }, "Save the ticked changes"), h("button", { onclick: () => { d.result = null; redraw(); } }, "Reject all")) : null);
  const hand = h("textarea", { className: "code", value: d.hand?.[d.field] ?? entry.fields[d.field], "aria-label": "Field text", oninput: (e) => { d.hand = { ...d.hand, [d.field]: e.target.value }; } });
  return h("div", { className: "stack wide" },
    h("div", { className: "stack" }, h("p", {}, h("a", { href: linkTo(id) }, `Back to ${id}`), inProgress() ? [" · ", h("a", { href: "#/practise" }, "Back to your round")] : null),
      h("h1", {}, `Fix ${id}`), h("p", { className: "muted" }, md(entry.title, { inline: true }))),
    h("div", { className: "stack" }, h("h2", {}, "Tell Claude what is wrong"),
      h("p", { className: "muted" }, "Claude reads the thesis and your notes, then proposes changes. Nothing is saved until you accept it.", transcript.length ? " It also sees your last exchange on this question." : ""),
      complaint, h("div", { className: "row" }, d.busy ? h("button", { onclick: () => d.stop.abort() }, "Stop")
        : h("button", { className: "primary", disabled: !app.state.claude, onclick: ask }, d.result ? "Ask again" : "Draft a fix"), status),
      app.state.claude ? null : h("p", { className: "small muted" }, "The claude command was not found on this computer, so only editing by hand works.")),
    result,
    h("details", { open: Boolean(d.hand) }, h("summary", {}, "Edit a field by hand"), h("div", { className: "stack" },
      h("label", { className: "field" }, "Field", h("select", { onchange: (e) => { d.field = e.target.value; d.hand ||= {}; redraw(); } },
        Object.keys(entry.fields).filter((k) => k !== "Readiness" && k !== "Decision").map((k) => h("option", { selected: k === d.field }, k)))),
      hand, h("div", {}, h("button", { onclick: run(async () => {
        if (hand.value.trim() === entry.fields[d.field].trim()) { say("The text has not changed."); return; }
        if (await saveEdits([{ id, field: d.field, value: hand.value }], undefined, "Your text is still here. Look at the entry again before you save it.")) { delete d.hand?.[d.field]; say(`${d.field} saved.`, { ok: true }); }
        redraw();
      }) }, "Save this field")))));
}

function upkeepPage() {
  const { settings, errors } = app.state;
  const checks = h("div", { className: "stack wide" }, h("p", { className: "muted waiting" }, "Checking the dossier"));
  const idList = (ids) => ids.map((x, i) => [i ? ", " : "", h("a", { href: linkTo(x), title: app.byId.get(x).title }, x)]);
  api("/api/upkeep").then((u) => {
    const { commits, uncommitted, head, known } = u.changes;
    checks.replaceChildren(
      section("Quotes from the thesis and the talk", u.stale.length ? h("ul", { className: "list" }, u.stale.map((s) => h("li", { className: "stack", style: "padding:12px 0" },
        h("div", { className: "row between" }, h("a", { href: linkTo(s.id) }, `${s.id}, ${s.title}`), h("a", { className: "button", href: `#/edit/${s.id}` }, "Fix")),
        s.missing.map((m) => h("p", { className: "small muted" }, `No longer found: “${m}”`)))))
        : h("p", {}, "Every quoted passage is still in the current text.")),
      section("Changes since your last recheck", known ? (commits.length || uncommitted.length ? [
        h("ul", { className: "list" }, commits.map((c) => h("li", { style: "padding:7px 0" }, h("span", { className: "muted num" }, `${c.date}  ${c.id}  `), c.subject)),
          uncommitted.map((f) => h("li", { style: "padding:7px 0" }, `${f} (not committed yet)`))),
        h("p", { className: "small muted" }, "A quote can still match while the argument around it changed, so look through these before you mark them as rechecked."),
        commits.length ? h("div", {}, h("button", { onclick: run(async () => { await save("/api/settings", { checked_commit: head }); say("Marked as rechecked.", { ok: true }); show(); }) }, `Mark as rechecked up to ${head}`)) : null]
        : h("p", {}, `The thesis and the talk have not changed since ${settings.checked_commit}.`))
        : h("p", {}, `The recorded commit ${settings.checked_commit} is not in this repository, so changes cannot be listed.`)),
      section("Figure pictures", h("p", {}, u.figures_old ? "The thesis changed after the figures were cut for this app. Rebuild it, then run python scripts/defense-prep/make_figures.py." : "They match the current thesis.")),
      section("Answers with a blank only you can fill", h("p", {}, u.placeholders.length ? idList(u.placeholders) : "None.")),
      section("Format check", u.problems.length ? h("ul", {}, u.problems.map((p) => h("li", {}, p))) : h("p", {}, `${u.summary}.`)));
  }).catch(fail);
  const input = (key, label, hint) => h("label", { className: "field" }, label, h("input", { name: key, value: settings[key], spellcheck: false }), h("span", { className: "small muted", style: "font-weight:400" }, hint));
  const form = h("form", { className: "stack", style: "max-width:460px", onsubmit: async (e) => {
    e.preventDefault();
    try { await save("/api/settings", Object.fromEntries(new FormData(form))); say("Settings saved.", { ok: true }); } catch (error) { fail(error); }
  } }, input("examiner_model", "Examiner model", "sonnet replies faster; opus is more demanding."), input("drafter_model", "Drafting model", "Used when Claude proposes changes to an entry."),
  h("div", {}, h("button", {}, "Save settings")));
  return h("div", { className: "stack wide" }, h("h1", {}, "Upkeep"), checks,
    section("Errors found in the thesis", errors.map((e) => h("details", {}, h("summary", {}, `${e.id}, `, md(e.title, { inline: true })), ["Location", "Error", "Suggested correction"].map((k) => section(k, md(e.fields[k])))))),
    section("Settings", form));
}

const ROUTES = { today: todayPage, practise: practisePage, questions: questionsPage, concepts: conceptsPage, tasks: tasksPage, upkeep: upkeepPage, edit: editPage };

export function show(top = true) {
  const [, page = "today", id] = (location.hash || "#/today").split("/");
  const name = ROUTES[page] ? page : "today";
  document.getElementById("nav").replaceChildren(...PAGES.map(([key, label]) => h("a", { href: `#/${key}`, "aria-current": key === name ? "page" : null },
    key === "practise" && inProgress() ? "Practise (in a round)" : label)));
  const y = window.scrollY;
  document.getElementById("main").replaceChildren(ROUTES[name](id));
  document.title = `${PAGES.find(([k]) => k === name)?.[1] || "Fix"} · Defense practice`;
  window.scrollTo(0, top && !(name === "tasks" && id) ? 0 : y);
}

window.addEventListener("hashchange", () => { show(); document.getElementById("main").focus({ preventScroll: true }); });
api("/api/state").then((state) => { setState(state); findSaved(); show(); }).catch((error) => {
  document.getElementById("main").replaceChildren(h("p", {}, error.message));
});
