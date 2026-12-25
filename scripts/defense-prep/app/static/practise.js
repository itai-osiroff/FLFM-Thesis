// Practice rounds: questioning, interrupted talk, and explaining a concept.
import { h, md, stream, api, say, fail, run, tag, mark, plural, section, clock, spoken, NAMES } from "./ui.js";
import { app, save, go, show, setState } from "./app.js";

const SEATS = { optics: "Optics", microscopy: "Microscopy", vision: "Computer vision", evaluation: "Evaluation", "prior-art": "Prior art", audience: "Audience", seed: "Committee" };
const PRESSES = { questioning: 2, "interrupted-talk": 1, concept: 1 };

let round = null;       // { mode, number, queue, at, item, results, ... }
const past = new Map(); // the last exchange on each entry, for the drafter
export const inProgress = () => Boolean(round && !round.over);
export const transcriptFor = (id) => (round?.item?.id === id ? round.item.turns : past.get(id)) || [];

const setup = { mode: "questioning", tier: "", kind: "", seat: "", count: 5, self: false, start: "1", interruptions: 6 };
const redraw = () => { if (location.hash.startsWith("#/practise")) show(false); };
const any = (list) => list[Math.floor(Math.random() * list.length)];
const here = (item) => round?.item === item;

window.addEventListener("beforeunload", (e) => { if (inProgress() && (round.item?.turns.length > 1 || round.item?.text)) e.preventDefault(); });

// One exchange

function newItem(id, turns, extra = {}) {
  return { id, turns, phase: "answer", text: "", started: Date.now(), presses: 0, verdict: null, outcome: null, note: "", whiteboard: false, ...extra };
}

function questionItem(id) {
  const q = app.byId.get(id);
  const pool = setup.seat ? q.wordings.filter((w) => w.seat === setup.seat) : q.wordings;
  const w = any(pool.length ? pool : q.wordings);
  const seat = w.seat || (setup.seat && q.fields.Seats.includes(setup.seat) ? setup.seat : any(q.fields.Seats.split(/,\s*/)));
  return newItem(id, [{ who: "examiner", text: w.text }], { seat });
}

export function startQuestions({ ids }) {
  if (inProgress()) { go("#/practise"); return; }
  if (!ids.length) { say("No question matches. Widen the choice."); return; }
  round = { mode: "questioning", number: app.state.progress.next_round, queue: ids, at: 0, results: [], self: setup.self || !app.state.claude };
  round.item = questionItem(ids[0]);
  go("#/practise");
}

export function startConcept(id) {
  if (inProgress()) { say("Finish or stop your current round first."); go("#/practise"); return; }
  const title = app.byId.get(id).title;
  round = { mode: "concept", queue: [id], at: 0, results: [], self: !app.state.claude };
  round.item = newItem(id, [{ who: "examiner", text: `Explain this as you would at the whiteboard, and say what you draw first: **${title}**` }], { seat: "seed" });
  go("#/practise");
}

const startTalk = run(async () => {
  const slides = app.state.slides, plain = !app.state.claude || setup.self;
  const { items } = await stream("/api/interruptions", { start: setup.start, count: Number(setup.interruptions), plain });
  round = { mode: "interrupted-talk", number: app.state.progress.next_round, results: [], self: plain, interruptions: items,
    slide: slides.findIndex((s) => s.id === setup.start), start: Date.now(), fromStart: setup.start === slides[0].id };
  interruptHere();
  redraw();
});

function interruptHere() {
  const slide = app.state.slides[round.slide];
  const next = round.interruptions.find((i) => i.slide === slide.id && !i.done);
  if (!next) return;
  next.done = true;
  round.item = newItem(next.question, [{ who: "examiner", text: next.text }], { seat: "audience", slide: { id: slide.id, title: slide.title } });
}

async function answer(item, finish) {
  const text = item.text.trim();
  if (!text) { say("Type an answer first, or choose “I don't know”."); return; }
  item.turns.push({ who: item.phase === "return" ? "return" : "candidate", text });
  item.text = "";
  if (item.phase === "return") { await judge(item); return; }
  if (round.self) { item.phase = "rate"; stopClock(item); redraw(); return; }
  if (finish || item.presses >= PRESSES[round.mode]) { await afterAnswers(item); return; }
  await press(item);
}

async function press(item) {
  if (round.mode === "concept") {  // the check questions are prepared, so there is nothing to wait for
    const checks = app.byId.get(item.id).fields["Check yourself"].split(/\n(?=- )/).map((c) => c.replace(/^- /, ""));
    item.turns.push({ who: "examiner", text: any(checks) });
    item.presses += 1;
    redraw();
    return;
  }
  item.phase = "pressing"; item.error = null;
  const turn = { who: "examiner", text: "" };
  redraw();
  try {
    await stream("/api/examine", { id: item.id, seat: item.seat, transcript: item.turns }, (e) => {
      if (e.type !== "text") return;
      turn.text += e.text;
      const live = document.getElementById("live");
      if (live && here(item)) live.replaceChildren(md(turn.text));
    });
    item.turns.push(turn);
    item.presses += 1;
    item.phase = "answer";
  } catch (error) { item.phase = "failed"; item.error = error; item.retry = () => press(item); }
  if (here(item)) redraw();
}

async function afterAnswers(item) {
  if (round.mode === "interrupted-talk") { item.phase = "return"; redraw(); return; }
  await judge(item);
}

const stopClock = (item) => { item.seconds ??= Math.round((Date.now() - item.started) / 1000); };

async function judge(item) {
  stopClock(item);
  if (round.self) { item.phase = "rate"; redraw(); return; }
  item.phase = "judging"; item.error = null;
  redraw();
  try {
    const { verdict } = await stream("/api/judge", { id: item.id, transcript: item.turns, slide: item.slide });
    Object.assign(item, { verdict, outcome: verdict.outcome, note: verdict.note, phase: "rate" });
  } catch (error) { item.phase = "failed"; item.error = error; item.retry = () => judge(item); }
  if (here(item)) redraw();
}

const confirm = run(async () => {
  const item = round.item;
  if (!item.outcome) { say("Choose solid, shaky or stalled first."); return; }
  const common = { outcome: item.outcome, suggested: item.verdict?.outcome ?? null, note: item.note, transcript: item.turns, seconds: item.seconds };
  if (round.mode === "concept") await save("/api/concept", { ...common, id: item.id, whiteboard: item.whiteboard });
  else await save("/api/log", { ...common, question: item.id, round: round.number, mode: round.mode, slide: item.slide?.id ?? null });
  past.set(item.id, item.turns);
  round.results.push({ id: item.id, outcome: item.outcome, note: item.note });
  round.item = null;
  if (round.mode === "interrupted-talk") { redraw(); window.scrollTo(0, 0); return; }
  round.at += 1;
  if (round.at < round.queue.length) round.item = questionItem(round.queue[round.at]); else round.over = true;
  redraw();
  window.scrollTo(0, 0);
});

const stop = run(async () => {
  if (round.item && round.item.turns.length > 1 && !window.confirm("Stop here? The question you are on will not be logged.")) return;
  if (round.mode === "interrupted-talk") await endTalk(false);
  round.over = true;
  round.item = null;
  redraw();
});

async function endTalk(reachedEnd) {
  setState(await api("/api/talk", { round: round.number, from_start: round.fromStart, reached_end: reachedEnd,
    last_slide: app.state.slides[round.slide].id, seconds: Math.round((Date.now() - round.start) / 1000) }));
  round.over = true;
  round.reachedEnd = reachedEnd;
}

// Views

function turnView(t) {
  const who = { examiner: `${SEATS[round.item.seat]} examiner`, candidate: "You", return: "You, back to the talk" }[t.who];
  return h("div", { className: `turn ${t.who === "examiner" ? "examiner" : "candidate"}` }, h("span", { className: "who" }, who), md(t.text));
}

let ticking;
function timer(item) {
  const el = h("span", { className: "num", role: "timer" });
  const tick = () => { el.textContent = clock(item.seconds ?? (Date.now() - item.started) / 1000); };
  tick();
  clearInterval(ticking);
  ticking = setInterval(() => { if (el.isConnected) tick(); }, 500);
  return el;
}

function answerBox(item) {
  const back = item.phase === "return", last = item.presses >= PRESSES[round.mode];
  const length = h("span", { className: "small muted num" });
  const measure = () => { const s = spoken(item.text); length.textContent = s ? `About ${s} s if spoken${s > 60 && round.mode !== "concept" ? ". Aim for 30 to 45." : ""}` : ""; };
  const box = h("textarea", { className: "answer", value: item.text, "aria-label": back ? "Back to the talk" : "Your answer",
    placeholder: back ? "The sentence that takes the audience back to your slide" : "Answer as you would say it. Formulas can go between $ signs.",
    oninput: (e) => { item.text = e.target.value; measure(); },
    onkeydown: (e) => { if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); answer(item, false).catch(fail); } } });
  measure();
  queueMicrotask(() => box.focus({ preventScroll: item.turns.length === 1 }));
  return h("div", { className: "stack" }, back ? h("h2", {}, `Get back to the talk: “${item.slide.title}”`) : null, box,
    h("div", { className: "row between" }, h("div", { className: "row" },
      h("button", { className: "primary", title: "Ctrl+Enter", onclick: run(() => answer(item, false)) }, back ? "Continue" : round.self ? "Show the prepared answer" : "Answer"),
      !back && !last && !round.self ? h("button", { onclick: run(() => answer(item, true)) }, "Answer and finish") : null,
      back ? null : h("button", { className: "plain", onclick: run(() => { item.text = "I don't know."; return answer(item, false); }) }, "I don't know")), length));
}

function prepared(item) {
  const f = app.byId.get(item.id).fields, own = app.state.my_answers[item.id]?.text;
  if (round.mode === "concept") {
    return [section("Prepared sentence", md(f["One sentence"])), ["Whiteboard", "Derivation", "Misconceptions", "Check yourself"].map((k) => h("details", {}, h("summary", {}, k), md(f[k])))];
  }
  return [section("Prepared short answer", md(f["Short answer"])), own ? section("Your own version", md(own)) : null,
    ["Concede or defend", "Traps", "Follow-ups", "Full answer"].map((k) => h("details", { open: round.self && k === "Traps" }, h("summary", {}, k), md(f[k])))];
}

function verdictView(item) {
  const v = item.verdict;
  if (!v) return null;
  const list = (title, items) => (items.length ? section(title, h("ul", { className: "prose", style: "margin:0;padding-left:1.2em" }, items.map((x) => h("li", {}, x)))) : null);
  return h("div", { className: `panel stack verdict ${v.outcome}` },
    h("div", { className: "row" }, h("h2", {}, "Claude suggests"), tag(NAMES[v.outcome], v.outcome)), md(v.reason),
    list(round.mode === "concept" ? "Misconceptions" : "Traps you hit", v.traps.map((t) => [`“${t.said}” `, md(t.why, { inline: true })])),
    list("Missing", v.missing.map((m) => md(m, { inline: true }))),
    list("Not supported by the evidence", v.unsupported.map((m) => md(m, { inline: true }))),
    list("Facts from you that the dossier does not have", v.author_facts.map((m) => md(m, { inline: true }))),
    v.thread ? section("Back to the talk", md(v.thread)) : null);
}

function rateView(item) {
  const choice = h("div", { className: "choice", role: "group", "aria-label": "How it went" });
  const draw = () => choice.replaceChildren(...["solid", "shaky", "stalled"].map((o) => h("button", { className: o, "aria-pressed": String(item.outcome === o), onclick: () => { item.outcome = o; draw(); } }, NAMES[o])));
  draw();
  const lastOne = round.mode !== "interrupted-talk" && round.at + 1 >= round.queue.length;
  if (!item.shown) {  // bring the verdict into view once, not on every redraw
    item.shown = true;
    queueMicrotask(() => document.getElementById("result")?.scrollIntoView());
  }
  return h("div", { id: "result", className: "stack wide" }, verdictView(item),
    h("div", { className: "panel stack" }, h("h2", {}, round.self ? "How did it go?" : "You decide how it went"), choice,
      h("label", { className: "field" }, "Note for the log", h("input", { value: item.note, maxLength: 300, oninput: (e) => { item.note = e.target.value; } })),
      round.mode === "concept" ? h("label", { className: "check" }, h("input", { type: "checkbox", checked: item.whiteboard, onchange: (e) => { item.whiteboard = e.target.checked; } }), "I also explained it at a whiteboard without notes") : null,
      h("div", { className: "row" }, h("button", { className: "primary", onclick: confirm }, round.mode === "interrupted-talk" ? "Log it and go on with the talk" : lastOne ? "Log it and finish" : "Log it, next question"),
        h("a", { className: "button", href: `#/edit/${item.id}` }, "Fix this entry"))),
    prepared(item));
}

function itemView(item) {
  const label = { questioning: `Round ${round.number}, question ${round.at + 1} of ${round.queue?.length}`, "interrupted-talk": `Round ${round.number}, slide ${item.slide?.id}: ${item.slide?.title}`, concept: "Explain a concept" }[round.mode];
  const body = {
    answer: () => answerBox(item), return: () => answerBox(item),
    pressing: () => h("div", { className: "turn examiner" }, h("span", { className: "who" }, `${SEATS[item.seat]} examiner`), h("div", { id: "live", "aria-live": "polite" }, h("span", { className: "muted waiting" }, "Thinking"))),
    judging: () => h("p", { className: "muted waiting", role: "status" }, "Comparing your answer with the prepared one"),
    failed: () => h("div", { className: "warn stack" }, h("p", {}, item.error.message), h("div", { className: "row" }, h("button", { className: "primary", onclick: run(() => item.retry()) }, "Try again"),
      h("button", { onclick: () => { stopClock(item); item.phase = "rate"; redraw(); } }, "Rate it myself"))),
    rate: () => rateView(item),
  }[item.phase]();
  // The ID stays out of sight until the verdict, since its title often hints at the answer.
  return h("div", { className: "round stack wide" }, h("div", { className: "meta" }, h("span", {}, label, item.phase === "rate" ? ` · ${item.id}` : ""), h("span", { className: "row" }, timer(item), h("button", { className: "plain", onclick: stop }, "Stop"))),
    h("div", { className: "turns" }, item.turns.map(turnView)), body);
}

function talkView() {
  const slides = app.state.slides, slide = slides[round.slide], last = round.slide === slides.length - 1;
  const move = (step) => { round.slide += step; if (step > 0) interruptHere(); redraw(); };
  const next = h("button", { className: "primary", onclick: last ? run(async () => { await endTalk(true); redraw(); }) : () => move(1) }, last ? "I reached the end" : "Next slide");
  queueMicrotask(() => next.focus({ preventScroll: true }));
  return h("div", { className: "round stack wide" },
    h("div", { className: "meta" }, h("span", {}, `Round ${round.number}, ${slide.section.replace(/^\d+\.\s*/, "")}`), h("span", { className: "row" }, timer({ started: round.start }), h("button", { className: "plain", onclick: stop }, "Stop"))),
    h("div", { className: "slide" }, h("small", {}, `Slide ${slide.id}`), slide.title),
    h("p", { className: "muted" }, "Say this slide aloud with PowerPoint open, then move on here. The committee can interrupt at any slide."),
    h("div", { className: "row" }, next, h("button", { disabled: round.slide === 0, onclick: () => move(-1) }, "Back"), h("span", { className: "small muted num" }, `${round.slide + 1} of ${slides.length}`)));
}

function overView() {
  const done = round.results, count = (o) => done.filter((r) => r.outcome === o).length;
  const talk = round.mode === "interrupted-talk";
  const title = talk ? (round.reachedEnd ? "You reached the end of the talk" : "Talk stopped") : round.mode === "concept" ? "Concept logged" : `Round ${round.number} is over`;
  return h("div", { className: "round stack wide" }, h("div", { className: "stack" }, h("h1", {}, done.length || talk ? title : "Nothing was logged"),
    done.length ? h("p", {}, `${count("solid")} solid, ${count("shaky")} shaky, ${count("stalled")} stalled.`) : null,
    talk && round.reachedEnd && !round.fromStart ? h("p", { className: "muted" }, "It counts for the finish line only when you start from the first slide.") : null),
  h("ul", { className: "list" }, done.map((r) => h("li", {}, h("div", { className: "item" }, h("span", { className: "id" }, r.id),
    h("span", {}, md(app.byId.get(r.id).title, { inline: true }), r.note ? h("div", { className: "small muted" }, md(r.note, { inline: true })) : null),
    h("span", { className: "row" }, mark(r.outcome), h("a", { href: `#/edit/${r.id}` }, "Fix")))))),
  h("div", { className: "row" }, h("button", { className: "primary", onclick: () => { round = null; redraw(); } }, "Set up another round"), h("a", { className: "button", href: "#/today" }, "See where you stand")));
}

function setupView() {
  const s = app.state, f = setup;
  const matching = () => s.progress.order.filter((id) => {
    const q = s.questions.find((x) => x.id === id).fields;
    return (!f.tier || q.Tier === f.tier) && (!f.kind || q.Kind === f.kind) && (!f.seat || q.Seats.split(/,\s*/).includes(f.seat));
  });
  const pick = (key, label, options) => h("label", { className: "field" }, label, h("select", { onchange: (e) => { f[key] = e.target.value; redraw(); } }, options.map(([v, n]) => h("option", { value: v, selected: String(f[key]) === String(v) }, n))));
  const modes = { questioning: ["Questioning", "Questions one after another, each pressed up to twice."], "interrupted-talk": ["Interrupted talk", "Give your talk and get interrupted. Practise returning to the thread."], concept: ["Explain a concept", "Teach one idea as if at the whiteboard."] };
  const ids = matching().slice(0, Number(f.count));
  const self = h("label", { className: "check" }, h("input", { type: "checkbox", checked: f.self || !s.claude, disabled: !s.claude, onchange: (e) => { f.self = e.target.checked; } }), "Without Claude: show the prepared answer and rate myself");
  const body = {
    questioning: () => [h("div", { className: "filters" }, pick("tier", "Tier", [["", "Tier A first"], ["A", "A"], ["B", "B"], ["C", "C"]]),
      pick("kind", "Kind", [["", "Any"], ...[...new Set(s.questions.map((q) => q.fields.Kind))].sort().map((k) => [k, k[0].toUpperCase() + k.slice(1)])]),
      pick("seat", "Examiner", [["", "Any"], ...Object.entries(SEATS).filter(([k]) => k !== "seed")]), pick("count", "Questions", [1, 3, 5, 8, 12].map((n) => [n, n]))),
    h("p", { className: "muted" }, ids.length ? `${plural(ids.length, "question")}: stalled and shaky ones first, then those not asked yet. Questions solid two rounds running are left out.` : "No question matches this choice."),
    self, h("div", {}, h("button", { className: "primary", disabled: !ids.length, onclick: () => startQuestions({ ids }) }, `Start round ${s.progress.next_round}`))],
    "interrupted-talk": () => [h("div", { className: "filters" }, pick("start", "Start from slide", s.slides.map((x) => [x.id, `${x.id}: ${x.title.length > 52 ? `${x.title.slice(0, 50)}…` : x.title}`])), pick("interruptions", "Interruptions", [3, 6, 9].map((n) => [n, n]))),
      h("p", { className: "muted" }, "Open the deck in PowerPoint beside this page. Starting from the first slide counts toward the finish line. Preparing the interruptions takes a few seconds."),
      self, h("div", {}, h("button", { className: "primary", onclick: startTalk }, "Start the talk"))],
    concept: () => [h("ul", { className: "list" }, s.concepts.map((c) => h("li", {}, h("div", { className: "item" }, h("span", { className: "id" }, c.id), h("span", {}, md(c.title, { inline: true })),
      h("span", { className: "row" }, mark(c.fields.Readiness), h("button", { onclick: () => startConcept(c.id), "aria-label": `Explain ${c.title}` }, "Explain"))))))],
  }[f.mode]();
  return h("div", { className: "stack wide" }, h("h1", {}, "Practise"),
    h("div", { className: "stack" }, h("div", { className: "choice", role: "group", "aria-label": "Kind of practice" }, Object.entries(modes).map(([k, [name]]) => h("button", { "aria-pressed": String(f.mode === k), onclick: () => { f.mode = k; redraw(); } }, name))),
      h("p", {}, modes[f.mode][1])), h("div", { className: "stack" }, body),
    s.claude ? null : h("p", { className: "warn" }, "The claude command was not found on this computer, so you will rate your own answers."));
}

export function practisePage() {
  if (!round) return setupView();
  if (round.over) return overView();
  return round.item ? itemView(round.item) : talkView();
}
