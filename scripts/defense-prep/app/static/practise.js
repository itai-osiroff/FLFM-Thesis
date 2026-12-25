// Practice rounds: questioning, a short timed session, a mock exam, the interrupted talk, and explaining a concept.
import { h, md, stream, api, say, fail, run, tag, mark, plural, section, clock, spoken, linkTo, NAMES } from "./ui.js";
import { app, save, go, show, setState } from "./app.js";
import { figuresIn, figureStrip, closeFigure } from "./figures.js";
import { markQuotes, leadingQuote } from "./quotes.js";

const SEATS = { optics: "Optics", microscopy: "Microscopy", vision: "Computer vision", evaluation: "Evaluation", "prior-art": "Prior art", audience: "Audience", seed: "Committee" };
const PRESSES = { questioning: 2, exam: 2, "interrupted-talk": 1, concept: 1 };
const QUICK = 15 * 60, EXAM = 45 * 60;  // seconds; no new question starts after this

let round = null;       // { mode, number, queue, at, item, results, limit, ... }
let saved = null;       // a round found in the browser after a reload
const past = new Map(); // the last exchange on each entry, for the drafter
const unlogged = () => round?.mode === "exam" && round.over && !round.logged && round.results.length > 0;
export const inProgress = () => Boolean(round && (!round.over || unlogged()));
export const transcriptFor = (id) => (round?.item?.id === id ? round.item.turns : past.get(id)) || [];

const setup = { mode: "questioning", tier: "", kind: "", seat: "", count: 5, self: false, start: "1", interruptions: 6 };
const redraw = () => { persist(); if (location.hash.startsWith("#/practise")) show(false); };
const any = (list) => list[Math.floor(Math.random() * list.length)];
const shuffled = (list) => list.map((x) => [Math.random(), x]).sort((a, b) => a[0] - b[0]).map(([, x]) => x);
const here = (item) => round?.item === item;
const isConcept = (item) => item.id[0] === "C";

// Keeping a round over a reload

const storeKey = () => `defense-round:${app.state.root}`;
function persist() {
  if (!app.state) return;
  try {
    if (inProgress()) localStorage.setItem(storeKey(), JSON.stringify({ at: Date.now(), round }));
    else if (!saved) localStorage.removeItem(storeKey());
  } catch { /* a full or blocked store only costs the reload */ }
}
window.addEventListener("pagehide", persist);

export function findSaved() {
  try {
    const found = JSON.parse(localStorage.getItem(storeKey()));
    const ids = found ? [found.round.item?.id, ...(found.round.queue || []), ...found.round.results.map((r) => r.id)].filter(Boolean) : [];
    if (found && ids.every((id) => app.byId.has(id))) saved = found;
  } catch { saved = null; }
}

function resume() {
  const away = Date.now() - saved.at;
  round = saved.round;
  saved = null;
  round.start += away;  // the time away does not count
  round.summing = false;
  for (const item of [round.item, ...round.results]) {
    if (!item) continue;
    if (item.started) item.started += away;
    if (item.phase === "pressing" || item.phase === "judging") Object.assign(item, { failed: item.phase === "pressing" ? "press" : "judge", phase: "failed", error: "The page was reloaded while Claude was answering." });
  }
  if (round.mode === "exam") round.results.filter((r) => r.phase === "failed").forEach((r) => judge(r));
  if (location.hash.startsWith("#/practise")) redraw(); else go("#/practise");
}

export function resumeNote() {
  if (!saved) return null;
  const { mode, results, item } = saved.round;
  const name = { exam: "mock exam", concept: "concept", "interrupted-talk": "talk" }[mode] || "round";
  return h("div", { className: "panel row between" }, h("p", {}, `You left a ${name} unfinished${results.length ? `, with ${plural(results.length, "answer")} done` : item?.text ? ", with an answer started" : ""}.`),
    h("div", { className: "row" }, h("button", { className: "primary", onclick: resume }, "Continue it"), h("button", { onclick: () => { saved = null; persist(); show(false); } }, "Discard it")));
}

function free() {  // may a new round start?
  if (inProgress()) { say(unlogged() ? "Log or discard your mock exam first." : "Finish or stop your current round first."); go("#/practise"); return false; }
  if (saved && !window.confirm("This replaces the round you left unfinished. Go on?")) return false;
  saved = null;
  return true;
}

// Starting

function newItem(id, turns, extra = {}) {
  closeFigure();
  return { id, turns, phase: "answer", text: "", started: Date.now(), presses: 0, verdict: null, outcome: null, note: "", whiteboard: false, tries: [], ...extra };
}

function questionItem(id) {
  const q = app.byId.get(id);
  let pool = setup.seat && !round.session ? q.wordings.filter((w) => w.seat === setup.seat) : q.wordings;
  if (round.mode === "exam") pool = q.wordings.filter((w) => w.seat && w.seat !== round.lastSeat);  // the examiners take turns
  const w = any(pool.length ? pool : q.wordings), seats = q.fields.Seats.split(/,\s*/);
  const seat = w.seat || (setup.seat && !round.session && seats.includes(setup.seat) ? setup.seat : any(seats));
  round.lastSeat = seat;
  return newItem(id, [{ who: "examiner", text: w.text }], { seat });
}

function begin(mode, ids, extra = {}) {
  round = { mode, number: app.state.progress.next_round, queue: ids, at: 0, results: [], self: setup.self || !app.state.claude, start: Date.now(), limit: null, session: null, ...extra };
  round.item = questionItem(ids[0]);
  persist();
  if (location.hash.startsWith("#/practise")) show(); else go("#/practise");
}

export function startQuestions({ ids }) {
  if (!ids.length) { say("No question matches. Widen the choice."); return; }
  if (free()) begin("questioning", ids);
}

export function startQuick() {
  if (free()) begin("questioning", app.state.progress.order.slice(0, 12), { limit: QUICK, session: "quick" });
}

// Two tier-A questions to one of tier B, in random order; the finished ones only when nothing else is left.
function examQueue() {
  const done = new Set(app.state.progress.finished);
  const tier = (t) => { const ids = shuffled(app.state.questions.filter((q) => q.fields.Tier === t).map((q) => q.id)); return [...ids.filter((id) => !done.has(id)), ...ids.filter((id) => done.has(id))]; };
  const a = tier("A"), b = tier("B"), out = [];
  while (out.length < 18 && (a.length || b.length)) out.push(...a.splice(0, 2), ...b.splice(0, 1));
  return out;
}
const startExam = () => { if (free()) begin("exam", examQueue(), { limit: EXAM, session: "exam" }); };
export function openExam() { setup.mode = "exam"; go("#/practise"); }

export function startConcept(id) {
  if (!free()) return;
  const title = app.byId.get(id).title;
  round = { mode: "concept", queue: [id], at: 0, results: [], self: !app.state.claude, start: Date.now() };
  round.item = newItem(id, [{ who: "examiner", text: `Explain this as you would at the whiteboard, and say what you draw first: **${title}**` }], { seat: "seed" });
  persist();
  if (location.hash.startsWith("#/practise")) show(); else go("#/practise");
}

const startTalk = run(async () => {
  if (!free()) return;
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

// One exchange

const isRetry = (item) => item.tries.length > 0;

async function answer(item, finish) {
  const text = item.text.trim();
  if (!text) { say("Type an answer first, or choose “I don't know”."); return; }
  item.turns.push({ who: item.phase === "return" ? "return" : "candidate", text });
  item.text = "";
  if (item.phase === "return" || isRetry(item)) { await judge(item); return; }
  if (round.self) {
    stopClock(item);
    if (round.mode === "exam") { nextExamQuestion(item); return; }
    item.phase = "rate"; redraw(); return;
  }
  if (finish || item.presses >= PRESSES[round.mode]) { await afterAnswers(item); return; }
  await press(item);
}

async function press(item) {
  if (isConcept(item)) {  // the check questions are prepared, so there is nothing to wait for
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
  } catch (error) { Object.assign(item, { phase: "failed", failed: "press", error: error.message }); }
  if (here(item)) redraw();
}

async function afterAnswers(item) {
  if (round.mode === "interrupted-talk") { item.phase = "return"; redraw(); return; }
  if (round.mode === "exam") { nextExamQuestion(item); return; }
  await judge(item);
}

const stopClock = (item) => { item.seconds ??= Math.round((Date.now() - item.started) / 1000); };
const timeUp = () => Boolean(round.limit) && Date.now() - round.start >= round.limit * 1000;

async function judge(item) {
  stopClock(item);
  if (round.self) { item.phase = "rate"; redraw(); return; }
  const own = round, shown = () => round === own && (here(item) || round.over);
  Object.assign(item, { phase: "judging", error: null });
  if (shown()) redraw();
  const before = item.tries.at(-1);
  try {
    const { verdict } = await stream("/api/judge", { id: item.id, transcript: item.turns, slide: item.slide,
      ...(before ? { earlier: { transcript: before.turns, missing: before.verdict?.missing || [] } } : {}) });
    Object.assign(item, { verdict, phase: "rate" });
    if (!before) Object.assign(item, { outcome: verdict.outcome, note: verdict.note });  // the log counts the first answer
  } catch (error) { Object.assign(item, { phase: "failed", failed: "judge", error: error.message }); }
  if (shown()) redraw(); else if (round === own) persist();
  if (round === own && round.mode === "exam") sumUp();
}

function answerAgain(item) {
  item.tries.push({ turns: item.turns, verdict: item.verdict, seconds: item.seconds });
  Object.assign(item, { turns: [item.turns[0]], verdict: null, phase: "answer", text: "", started: Date.now(), seconds: undefined });
  redraw();
  window.scrollTo(0, 0);
}

function backToReview(item) {
  Object.assign(item, item.tries.pop(), { phase: "rate", text: "" });
  redraw();
  window.scrollTo(0, 0);
}

function nextQuestion() {
  round.item = null;
  round.at += 1;
  if (round.at < round.queue.length && !timeUp()) round.item = questionItem(round.queue[round.at]);
  else { round.over = true; closeFigure(); }
}

async function logItem(item) {
  const all = [...item.tries, { turns: item.turns, verdict: item.verdict, seconds: item.seconds }], [first, ...later] = all;
  const last = later.at(-1), tried = last ? `${plural(all.length, "try", "tries")}${last.verdict ? `, the last ${last.verdict.outcome}` : ""}` : "";
  const note = [item.note.trim().replace(/\.$/, ""), tried].filter(Boolean).join("; ");
  const body = { outcome: item.outcome, suggested: first.verdict?.outcome ?? null, note, transcript: first.turns, seconds: first.seconds,
    retries: later.map((t) => ({ suggested: t.verdict?.outcome ?? null, transcript: t.turns })) };
  if (isConcept(item)) await save("/api/concept", { ...body, id: item.id, whiteboard: item.whiteboard });
  else await save("/api/log", { ...body, question: item.id, round: round.number, mode: round.mode === "exam" ? "questioning" : round.mode, session: round.session, slide: item.slide?.id ?? null });
  past.set(item.id, first.turns);
  return note;
}

const confirm = run(async () => {
  const item = round.item;
  if (!item.outcome) { say("Choose solid, shaky or stalled first."); return; }
  const note = await logItem(item);
  round.results.push({ id: item.id, outcome: item.outcome, note });
  if (round.mode === "interrupted-talk") { round.item = null; closeFigure(); } else nextQuestion();
  redraw();
  window.scrollTo(0, 0);
});

const stop = run(async () => {
  const typed = round.item && (round.item.turns.length > 1 || round.item.text.trim());
  if (typed && !window.confirm(round.mode === "exam" ? "End the exam here? The question you are on is left out." : "Stop here? The question you are on will not be logged.")) return;
  if (round.mode === "interrupted-talk") await endTalk(false);
  round.over = true;
  round.item = null;
  closeFigure();
  redraw();
  if (round.mode === "exam") sumUp();
});

async function endTalk(reachedEnd) {
  setState(await api("/api/talk", { round: round.number, from_start: round.fromStart, reached_end: reachedEnd,
    last_slide: app.state.slides[round.slide].id, seconds: Math.round((Date.now() - round.start) / 1000) }));
  round.over = true;
  round.reachedEnd = reachedEnd;
}

// The mock exam: no verdict is shown until the end, and the judging runs behind the next question.

function nextExamQuestion(item) {
  stopClock(item);
  item.phase = "waiting";
  round.results.push(item);
  round.spent = Math.round((Date.now() - round.start) / 1000);
  nextQuestion();
  redraw();
  window.scrollTo(0, 0);
  judge(item);
}

const settled = () => round.results.every((r) => r.phase === "rate" || r.phase === "failed");

async function sumUp() {
  const own = round, judged = round.results.filter((r) => r.verdict);
  if (!round.over || round.self || round.report || round.summing || !settled() || judged.length < 2) return;
  round.summing = true; round.sumError = null;
  redraw();
  try {
    round.report = await stream("/api/report", { results: judged.map(({ id, verdict: v }) => ({ id, outcome: v.outcome, reason: v.reason, traps: v.traps, missing: v.missing, unsupported: v.unsupported })) });
  } catch (error) { own.sumError = error.message; }
  own.summing = false;
  if (round === own) redraw();
}

const logExam = run(async () => {
  const open = round.results.filter((r) => !r.outcome);
  if (open.length) { say(`Choose an outcome for ${open.map((r) => r.id).join(", ")} first.`); return; }
  for (const item of round.results) {
    if (item.logged) continue;
    await logItem(item);
    item.logged = true;  // if a later one fails, the next press goes on from there
    persist();
  }
  round.logged = true;
  say(`Logged ${plural(round.results.length, "outcome")}.`, { ok: true });
  redraw();
});

// Views

const whoIs = (item, t) => ({ examiner: `${SEATS[item.seat]} examiner`, candidate: "You", return: "You, back to the talk" }[t.who]);
function turnView(item, t) {
  return h("div", { className: `turn ${t.who === "examiner" ? "examiner" : "candidate"}` }, h("span", { className: "who" }, whoIs(item, t)), md(t.text));
}

let ticking;
function timer(item, limit) {
  const el = h("span", { className: "num", role: "timer" });
  const tick = () => {
    const spent = item.seconds ?? (Date.now() - item.started) / 1000;
    el.textContent = !limit ? clock(spent) : spent < limit ? `${clock(limit - spent)} left` : "Time is up, this is the last question";
  };
  tick();
  clearInterval(ticking);
  ticking = setInterval(() => { if (el.isConnected) tick(); }, 500);
  return el;
}

function answerBox(item) {
  const back = item.phase === "return", again = isRetry(item), last = again || item.presses >= PRESSES[round.mode];
  const length = h("span", { className: "small muted num" });
  const measure = () => { const s = spoken(item.text); length.textContent = s ? `About ${s} s if spoken${s > 60 && !isConcept(item) ? ". Aim for 30 to 45." : ""}` : ""; };
  const box = h("textarea", { className: "answer", value: item.text, "aria-label": back ? "Back to the talk" : "Your answer",
    placeholder: back ? "The sentence that takes the audience back to your slide" : "Answer as you would say it. Formulas can go between $ signs.",
    oninput: (e) => { item.text = e.target.value; measure(); persist(); },
    onkeydown: (e) => { if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); answer(item, false).catch(fail); } } });
  measure();
  queueMicrotask(() => box.focus({ preventScroll: item.turns.length === 1 }));
  const name = back ? "Continue" : !round.self || round.mode === "exam" ? "Answer" : "Show the prepared answer";
  return h("div", { className: "stack" }, back ? h("h2", {}, `Get back to the talk: “${item.slide.title}”`) : null, box,
    h("div", { className: "row between" }, h("div", { className: "row" },
      h("button", { className: "primary", title: "Ctrl+Enter", onclick: run(() => answer(item, false)) }, name),
      !back && !last && !round.self ? h("button", { title: "No more follow-ups on this question", onclick: run(() => answer(item, true)) }, "Answer and finish") : null,
      again ? h("button", { onclick: () => backToReview(item) }, "Back to the review")
        : back ? null : h("button", { className: "plain", onclick: run(() => { item.text = "I don't know."; return answer(item, false); }) }, "I don't know")), length));
}

const bullets = (items) => h("ul", { className: "prose tight" }, items.map((x) => h("li", {}, x)));

// What you typed, with the phrases the judge quoted marked in place
function yourSide(item) {
  const v = item.verdict, el = h("div", { className: "turns" }, item.turns.slice(1).map((t) => turnView(item, t)));
  if (!item.turns.slice(1).length) return null;
  const typed = [...el.querySelectorAll(".turn.candidate .prose")];
  const point = (quote) => typed.some((body) => markQuotes(body, [quote]).length);
  const traps = (v?.traps || []).map((t, i) => ({ ...t, n: i + 1, found: point({ text: t.said, className: "trap", label: String(i + 1) }) }));
  (v?.unsupported || []).forEach((u) => { const text = leadingQuote(u); if (text) point({ text, className: "loose" }); });
  return h("div", { className: "panel stack" }, h("h2", {}, "What you said"), el,
    traps.length ? section(isConcept(item) ? "Misconceptions" : "Traps you hit", h("ol", { className: "prose tight" }, traps.map((t) => h("li", {}, t.found ? null : `“${t.said}” `, md(t.why, { inline: true }))))) : null,
    v?.unsupported.length ? section("Not supported by the evidence", bullets(v.unsupported.map((m) => md(m, { inline: true })))) : null,
    v?.author_facts.length ? section("Facts from you that the dossier does not have", bullets(v.author_facts.map((m) => md(m, { inline: true })))) : null);
}

function preparedSide(item) {
  const f = app.byId.get(item.id).fields, own = app.state.my_answers[item.id]?.text, v = item.verdict;
  return h("div", { className: "panel stack" }, h("h2", {}, "Prepared answer"), md(isConcept(item) ? f["One sentence"] : f["Short answer"]),
    v?.missing.length ? section("Missing from yours", bullets(v.missing.map((m) => md(m, { inline: true })))) : null,
    own ? section("Your own version", md(own)) : null);
}

function entryFigures(item) {
  const f = app.byId.get(item.id).fields;
  return figuresIn([...item.turns.map((t) => t.text), ...["Question", "Trigger", "Short answer", "One sentence", "Whiteboard", "Concede or defend", "Traps", "Full answer", "Derivation", "Evidence"].map((k) => f[k] || "")].join("\n"));
}

function reviewBody(item) {
  const v = item.verdict, f = app.byId.get(item.id).fields, before = item.tries[0];
  const more = isConcept(item) ? ["Whiteboard", "Derivation", "Misconceptions", "Check yourself"] : ["Concede or defend", "Traps", "Follow-ups", "Full answer"];
  return [v ? h("div", { className: "stack" },
    h("div", { className: "row" }, h("h2", {}, before ? "This try" : "Claude suggests"), tag(NAMES[v.outcome], v.outcome), before?.verdict ? h("span", { className: "small muted" }, "First answer: ", NAMES[before.verdict.outcome].toLowerCase()) : null),
    v.improved ? md(v.improved) : null, md(v.reason), v.thread ? section("Back to the talk", md(v.thread)) : null) : null,
  h("div", { className: "sides" }, yourSide(item), preparedSide(item)),
  figureStrip(entryFigures(item)),
  h("div", { className: "stack" }, more.map((k) => h("details", { open: round.self && k === "Traps" }, h("summary", {}, k), md(f[k]))))];
}

function outcomePicker(item) {
  const el = h("div", { className: "choice", role: "group", "aria-label": `How ${item.id} went` });
  const draw = () => el.replaceChildren(...["solid", "shaky", "stalled"].map((o) => h("button", { className: o, "aria-pressed": String(item.outcome === o), onclick: () => { item.outcome = o; persist(); draw(); } }, NAMES[o])));
  draw();
  return el;
}

const noteField = (item) => h("label", { className: "field grow" }, "Note for the log", h("input", { value: item.note, maxLength: 250, oninput: (e) => { item.note = e.target.value; persist(); } }));

function rateView(item) {
  const lastOne = round.mode !== "interrupted-talk" && (round.at + 1 >= round.queue.length || timeUp());
  if (!item.shown) { item.shown = true; queueMicrotask(() => window.scrollTo(0, 0)); }
  const good = item.verdict?.outcome === "solid";
  const again = h("button", { onclick: () => answerAgain(item) }, "Answer it again");
  return [reviewBody(item), h("div", { className: "decide stack" },
    isConcept(item) ? h("label", { className: "check" }, h("input", { type: "checkbox", checked: item.whiteboard, onchange: (e) => { item.whiteboard = e.target.checked; persist(); } }), "I also explained it at a whiteboard without notes") : null,
    h("div", { className: "row end" }, h("div", { className: "field" }, h("h2", {}, isRetry(item) ? "Your first answer, for the log" : round.self ? "How did it go?" : "You decide how it went"), outcomePicker(item)), noteField(item), good ? null : again,
      h("button", { className: "primary", onclick: confirm }, round.mode === "interrupted-talk" ? "Log it and go on with the talk" : lastOne ? "Log it and finish" : "Log it, next question"),
      good ? again : null, h("a", { className: "button", href: `#/edit/${item.id}` }, "Fix this entry")))];
}

function failedView(item, view = "Rate it myself") {
  return h("div", { className: "warn stack" }, h("p", {}, item.error), h("div", { className: "row" },
    h("button", { className: "primary", onclick: run(() => (item.failed === "press" ? press(item) : judge(item))) }, "Try again"),
    h("button", { onclick: () => { stopClock(item); if (round.mode === "exam" && !round.over) nextExamQuestion(item); else { item.phase = "rate"; redraw(); } } }, round.mode === "exam" && !round.over ? "Go on to the next question" : view)));
}

function earlierTry(item) {
  const t = item.tries.at(-1), v = t.verdict;
  return h("div", { className: "sides" }, h("div", { className: "stack" }, h("h2", { className: "small muted" }, "Your last answer"), t.turns.filter((x) => x.who === "candidate").map((x) => md(x.text))),
    v && (v.missing.length || v.traps.length) ? h("div", { className: "stack" }, h("h2", { className: "small muted" }, "What to change"), bullets([...v.traps.map((x) => md(`“${x.said}”: ${x.why}`, { inline: true })), ...v.missing.map((m) => md(m, { inline: true }))])) : null);
}

function itemView(item) {
  const count = round.limit ? `question ${round.at + 1}` : `question ${round.at + 1} of ${round.queue?.length}`;
  const label = { questioning: `Round ${round.number}, ${count}`, exam: `Mock exam, ${count}`, "interrupted-talk": `Round ${round.number}, slide ${item.slide?.id}: ${item.slide?.title}`, concept: "Explain a concept" }[round.mode];
  const rating = item.phase === "rate";
  const body = {
    answer: () => [answerBox(item), isRetry(item) ? earlierTry(item) : null], return: () => answerBox(item),
    pressing: () => h("div", { className: "turn examiner" }, h("span", { className: "who" }, `${SEATS[item.seat]} examiner`), h("div", { id: "live", "aria-live": "polite" }, h("span", { className: "muted waiting" }, "Thinking"))),
    judging: () => h("p", { className: "muted waiting", role: "status" }, "Comparing your answer with the prepared one"),
    failed: () => failedView(item), rate: () => rateView(item),
  }[item.phase]();
  // The ID stays out of sight until the verdict, since its title often hints at the answer; so do the figures no one named.
  const clocks = round.limit ? timer({ started: round.start }, round.limit) : timer(item);
  return h("div", { className: `round stack wide${rating ? " review" : ""}` }, h("div", { className: "meta" }, h("span", {}, label, rating ? [" · ", h("a", { href: linkTo(item.id) }, item.id)] : ""), h("span", { className: "row" }, clocks, h("button", { className: "plain", onclick: stop }, round.mode === "exam" ? "End the exam" : "Stop"))),
    h("div", { className: "turns" }, (rating ? item.turns.slice(0, 1) : item.turns).map((t) => turnView(item, t))),
    rating ? null : figureStrip(figuresIn(item.turns.filter((t) => t.who === "examiner").map((t) => t.text).join("\n"))), body);
}

function talkView() {
  const slides = app.state.slides, slide = slides[round.slide], last = round.slide === slides.length - 1;
  const move = (step) => { round.slide += step; closeFigure(); if (step > 0) interruptHere(); redraw(); };
  const next = h("button", { className: "primary", onclick: last ? run(async () => { await endTalk(true); redraw(); }) : () => move(1) }, last ? "I reached the end" : "Next slide");
  queueMicrotask(() => next.focus({ preventScroll: true }));
  return h("div", { className: "round stack wide" },
    h("div", { className: "meta" }, h("span", {}, `Round ${round.number}, ${slide.section.replace(/^\d+\.\s*/, "")}`), h("span", { className: "row" }, timer({ started: round.start }), h("button", { className: "plain", onclick: stop }, "Stop"))),
    h("div", { className: "slide" }, h("small", {}, `Slide ${slide.id}`), slide.title),
    h("p", { className: "muted" }, "Say this slide aloud with PowerPoint open, then move on here. The committee can interrupt at any slide."),
    h("div", { className: "row" }, next, h("button", { disabled: round.slide === 0, onclick: () => move(-1) }, "Back"), h("span", { className: "small muted num" }, `${round.slide + 1} of ${slides.length}`)));
}


function examReport() {
  const all = round.results, waiting = all.filter((r) => ["waiting", "judging"].includes(r.phase)).length, rep = round.report;
  const ids = (list) => list.map((id, i) => [i ? ", " : "", h("a", { href: linkTo(id) }, id)]);
  const weak = all.filter((r) => r.outcome !== "solid").map((r) => r.id);
  const count = (o) => all.filter((r) => r.outcome === o).length;
  const summary = round.self ? h("p", {}, "Compare each answer with the prepared one, then choose how it went.")
    : waiting || round.summing ? h("p", { className: "muted waiting", role: "status" }, waiting ? `Judging your answers, ${all.length - waiting} of ${all.length} done` : "Looking for what repeats")
      : h("p", {}, `${count("solid")} solid, ${count("shaky")} shaky, ${count("stalled")} stalled.`);
  return h("div", { className: "round review stack wide" },
    h("div", { className: "stack" }, h("h1", {}, "Mock exam report"), h("p", { className: "muted" }, `${plural(all.length, "question")} in ${plural(Math.max(1, Math.round((round.spent || 0) / 60)), "minute")}.`), summary),
    round.sumError ? h("div", { className: "warn row between" }, h("p", {}, `The summary failed: ${round.sumError}`), h("button", { onclick: run(sumUp) }, "Try again")) : null,
    rep ? h("div", { className: "sides" },
      h("div", { className: "panel stack" }, h("h2", {}, "Work on these first"), rep.first.length ? h("ul", { className: "list" }, rep.first.map((f) => h("li", { className: "stack", style: "padding:10px 0;gap:4px" }, h("a", { href: linkTo(f.id) }, `${f.id}, ${app.byId.get(f.id).title}`), md(f.why, { plain: true })))) : h("p", {}, "Nothing stands out.")),
      h("div", { className: "panel stack" }, h("h2", {}, "What repeats"), rep.repeats.length ? h("ul", { className: "list" }, rep.repeats.map((p) => h("li", { className: "stack", style: "padding:10px 0;gap:4px" }, md(p.pattern, { plain: true }), h("p", { className: "small muted" }, ids(p.ids))))) : h("p", {}, "No weakness showed twice."),
        rep.strength ? section("What works", md(rep.strength, { plain: true })) : null)) : null,
    section("Every question", h("ul", { className: "list" }, all.map((item) => h("li", { className: "stack", style: "padding:16px 0" },
      h("div", { className: "row between" }, h("h3", {}, h("span", { className: "muted num" }, `${item.id} `), md(app.byId.get(item.id).title, { inline: true }), h("span", { className: "small muted num" }, `  ${clock(item.seconds)}`)),
        round.logged ? mark(item.outcome) : item.phase === "rate" ? outcomePicker(item) : item.phase === "failed" ? null : h("span", { className: "muted waiting small" }, "Judging")),
      item.phase === "failed" ? failedView(item) : null,
      item.verdict ? md(item.verdict.reason, { plain: true }) : null,
      item.phase === "rate" ? h("details", { open: Boolean(item.open), ontoggle: (e) => { item.open = e.target.open; } }, h("summary", {}, "Compare your answer"), h("div", { className: "stack wide" }, turnView(item, item.turns[0]), reviewBody(item))) : null)))),
    h("div", { className: "row" }, round.logged
      ? [weak.length ? h("button", { className: "primary", onclick: () => { round = null; startQuestions({ ids: weak }); } }, weak.length === 1 ? "Practise the weak one" : `Practise the ${weak.length} weak ones`) : null, h("button", { className: weak.length ? "" : "primary", onclick: () => { round = null; redraw(); } }, "Set up another round")]
      : [h("button", { className: "primary", disabled: !settled(), onclick: logExam }, `Log these ${plural(all.length, "outcome")}`),
        h("button", { onclick: () => { if (window.confirm("Discard the exam? None of its outcomes will be logged.")) { round = null; redraw(); } } }, "Discard the exam")]));
}

function overView() {
  if (round.mode === "exam" && round.results.length) return examReport();
  const done = round.results, count = (o) => done.filter((r) => r.outcome === o).length;
  const talk = round.mode === "interrupted-talk", weak = done.filter((r) => r.outcome !== "solid").map((r) => r.id);
  const title = talk ? (round.reachedEnd ? "You reached the end of the talk" : "Talk stopped") : round.mode === "concept" ? "Concept logged" : `Round ${round.number} is over`;
  return h("div", { className: "round stack wide" }, h("div", { className: "stack" }, h("h1", {}, done.length || talk ? title : "Nothing was logged"),
    done.length ? h("p", {}, `${count("solid")} solid, ${count("shaky")} shaky, ${count("stalled")} stalled.`) : null,
    talk && round.reachedEnd && !round.fromStart ? h("p", { className: "muted" }, "It counts for the finish line only when you start from the first slide.") : null),
  h("ul", { className: "list" }, done.map((r) => h("li", {}, h("div", { className: "item" }, h("span", { className: "id" }, r.id),
    h("span", {}, md(app.byId.get(r.id).title, { inline: true }), r.note ? h("div", { className: "small muted" }, md(r.note, { inline: true })) : null),
    h("span", { className: "row" }, mark(r.outcome), h("a", { href: `#/edit/${r.id}` }, "Fix")))))),
  h("div", { className: "row" }, h("button", { className: "primary", onclick: () => { round = null; redraw(); } }, "Set up another round"),
    round.mode === "questioning" && weak.length ? h("button", { onclick: () => { round = null; startQuestions({ ids: weak }); } }, weak.length === 1 ? "Ask the weak one again" : `Ask the ${weak.length} weak ones again`) : null,
    h("a", { className: "button", href: "#/today" }, "See where you stand")));
}

function setupView() {
  const s = app.state, f = setup;
  const matching = () => s.progress.order.filter((id) => {
    const q = s.questions.find((x) => x.id === id).fields;
    return (!f.tier || q.Tier === f.tier) && (!f.kind || q.Kind === f.kind) && (!f.seat || q.Seats.split(/,\s*/).includes(f.seat));
  });
  const pick = (key, label, options) => h("label", { className: "field" }, label, h("select", { onchange: (e) => { f[key] = e.target.value; redraw(); } }, options.map(([v, n]) => h("option", { value: v, selected: String(f[key]) === String(v) }, n))));
  const modes = { questioning: ["Questioning", "Questions one after another, each pressed up to twice, with a review after each."],
    exam: ["Mock exam", "45 minutes of questions from the whole committee. You see no verdict until the end."],
    "interrupted-talk": ["Interrupted talk", "Give your talk and get interrupted. Practise returning to the thread."], concept: ["Explain a concept", "Teach one idea as if at the whiteboard."] };
  const ids = matching().slice(0, Number(f.count));
  const self = h("label", { className: "check" }, h("input", { type: "checkbox", checked: f.self || !s.claude, disabled: !s.claude, onchange: (e) => { f.self = e.target.checked; } }), "Without Claude: show the prepared answer and rate myself");
  const body = {
    questioning: () => [h("div", { className: "filters" }, pick("tier", "Tier", [["", "Tier A first"], ["A", "A"], ["B", "B"], ["C", "C"]]),
      pick("kind", "Kind", [["", "Any"], ...[...new Set(s.questions.map((q) => q.fields.Kind))].sort().map((k) => [k, k[0].toUpperCase() + k.slice(1)])]),
      pick("seat", "Examiner", [["", "Any"], ...Object.entries(SEATS).filter(([k]) => k !== "seed")]), pick("count", "Questions", [1, 3, 5, 8, 12].map((n) => [n, n]))),
    h("p", { className: "muted" }, ids.length ? `${plural(ids.length, "question")}: stalled and shaky ones first, then those not asked yet. Questions solid two rounds running are left out.` : "No question matches this choice."),
    self, h("div", {}, h("button", { className: "primary", disabled: !ids.length, onclick: () => startQuestions({ ids }) }, `Start round ${s.progress.next_round}`))],
    exam: () => [h("p", { className: "muted" }, "Mostly tier A, in random order, and the examiners take turns. After 45 minutes no new question starts. Then you get a report, and you confirm the outcomes before anything is logged."),
      self, h("div", {}, h("button", { className: "primary", onclick: startExam }, "Start the exam"))],
    "interrupted-talk": () => [h("div", { className: "filters" }, pick("start", "Start from slide", s.slides.map((x) => [x.id, `${x.id}: ${x.title.length > 52 ? `${x.title.slice(0, 50)}…` : x.title}`])), pick("interruptions", "Interruptions", [3, 6, 9].map((n) => [n, n]))),
      h("p", { className: "muted" }, "Open the deck in PowerPoint beside this page. Starting from the first slide counts toward the finish line. Preparing the interruptions takes a few seconds."),
      self, h("div", {}, h("button", { className: "primary", onclick: startTalk }, "Start the talk"))],
    concept: () => [h("ul", { className: "list" }, s.concepts.map((c) => h("li", {}, h("div", { className: "item" }, h("span", { className: "id" }, c.id), h("span", {}, md(c.title, { inline: true })),
      h("span", { className: "row" }, mark(c.fields.Readiness), h("button", { onclick: () => startConcept(c.id), "aria-label": `Explain ${c.title}` }, "Explain"))))))],
  }[f.mode]();
  return h("div", { className: "stack wide" }, h("h1", {}, "Practise"), resumeNote(),
    h("div", { className: "stack" }, h("div", { className: "choice", role: "group", "aria-label": "Kind of practice" }, Object.entries(modes).map(([k, [name]]) => h("button", { "aria-pressed": String(f.mode === k), onclick: () => { f.mode = k; redraw(); } }, name))),
      h("p", {}, modes[f.mode][1])), h("div", { className: "stack" }, body),
    s.claude ? null : h("p", { className: "warn" }, "The claude command was not found on this computer, so you will rate your own answers."));
}

export function practisePage() {
  if (!round) return setupView();
  if (round.over) return overView();
  return round.item ? itemView(round.item) : talkView();
}
