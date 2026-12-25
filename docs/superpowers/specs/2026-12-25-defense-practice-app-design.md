# Defense Practice App Design

> **Status:** active (approved by the author 2026-12-25)
>
> **Reviewed:** 2026-12-25

## Context

The dossier in `supporting-material/defense/` holds 66 questions, 14 concepts and 18 author tasks, but it is about 540 KB of Markdown and practice has not started: every entry is marked "not yet" and the log is empty. The dossier design (2026-12-13) planned an interactive platform on top of these files as the next step. This is that platform. It should help you:

1. **Face the committee:** be questioned, pressed and judged on what you actually wrote.
2. **Maintain the dossier:** fix weak or outdated answers without breaking the format.
3. **See your readiness:** measured against the finish line the README already defines.

**You decided:** Claude plays the examiner inside the app; you type your answers; Claude drafts dossier changes and you approve them.

## What you will see

Six pages: **Today, Practise, Questions, Concepts, Tasks, Upkeep**.

```text
TODAY                                             Defense: [set date]
Finish line
  Tier A solid two rounds running     0 / 19   [...................]
  Concepts explained cleanly          0 / 14   [..............]
  Full interrupted talk               not yet
Next up:  Q-003  Q-007  Q-008  Q-010  Q-014        [ Start round 1 ]
Only you can close these: 27 answers need your evidence;
  T-005 (small effort) serves 14 questions         [ Open tasks ]
Upkeep: 0 quotes out of date · checker OK
```

```text
PRACTISE  round 1 · question 2 of 5 · Q-003 · microscopy examiner   01:12
EXAMINER  A microscope stopped down to NA 0.1 has the same resolution...
YOU       In sharpness, yes. But the views collect 49 times the light...
EXAMINER  49? Are the corner views as bright as the central one?
[ your answer                              ]  about 35 s if spoken
------------------------------------------------------------------------
Suggested: SHAKY   Trap hit: "49 times the light" (pupil area gives ~42)
Missing: the conventional image is the sharpness baseline
[ Solid ] [ Shaky ] [ Stalled ]  note [          ]  [ Fix this entry ]
```

### Practise: three modes

- **Questioning.** Choose tier, kind, examiner and count, or take the suggested set. Order: tier first, then stalled, shaky and never asked, then longest ago; entries solid in their last two rounds are skipped. Claude asks one of the prepared wordings, presses at most twice, then judges against the short answer, traps and concessions. The prepared answer stays hidden until the verdict. **You confirm or change every verdict; nothing is logged without that.**
- **Interrupted talk.** You present from PowerPoint and step through the slide list in the app. Claude interrupts at some slides, using the 43 rows of `talk-notes.md`; you answer, then type the sentence that takes you back to the talk. Reaching the end counts toward the finish line.
- **Teach a concept.** You explain it in writing; Claude checks it against the derivation, misconceptions and self-check questions. You tick "done at the whiteboard" separately, and only then can it be solid.

If Claude is unavailable, the app falls back to a timer, reveal and self-rating.

### Upkeep

- **Edit an entry.** Say what is wrong. Claude reads the thesis and repository notes (read-only), then proposes new field values, linked entries included. You see before and after per field, and accept or reject each. You can also edit any field by hand.
- **Your own words.** Each tier-A question has a box for your version of the short answer (README step 2). The examiner judges against the prepared facts, never the exact wording.
- **Out-of-date check.** The app looks up every quoted trigger in the current thesis and talk text, and lists thesis commits since the last recheck (`a467753`). I tried this: 128 of 131 quotes match directly. The other three are matching problems, not changed text (one has `\cite` commands inside it, two are quotes split wrongly), so the matcher must handle both.
- **Tasks.** Set do, skip or done, sorted by how many questions each one serves, with those whose answers do not stand without it first.

## Approaches considered

- **Who examines.** Claude inside the app (chosen by the author); self-rating only (instant, but nobody reacts to the answer actually given); rounds in a Claude Code chat with the app only tracking (smallest build, but two windows).
- **How answers are given.** Typed (chosen by the author); spoken with on-device transcription; spoken both ways.
- **How the dossier changes.** Claude drafts and the author approves (chosen by the author); hand edits only; the app only flags entries.
- **How it is built** (Claude's call). A local Python server with plain pages; an online page (rejected: the thesis is unpublished); a packaged desktop app (rejected: packaging for no gain).

## How it is built

**My calls; change any you dislike.**

- **A local page served by a small Python program.** Python standard library and plain JavaScript, with no build step, as in the existing `scripts/defense-prep/` code. An online page was rejected because the thesis is unpublished; a desktop app adds packaging for no gain.
- **The Markdown files stay the only source.** No second database.
- **Claude runs through the `claude` command already signed in here** (2.1.322). The examiner gets no tools, only the entry text. The drafter gets Read, Grep and Glob in this repository. Neither can write files, run commands or use the web. Dossier and thesis text goes to Claude, as in these sessions, and rounds count against your Claude usage. Default models: Sonnet for the examiner (faster replies), Opus for drafting; both are settings.
- **Readiness follows the log.** Solid in the last two different rounds gives `solid`; any other attempt gives `shaky`; stalled in the latest round gives `not yet`. You can override it.
- **Two downloads, covered by approving this plan:** `katex` 0.19.1 (formulas; about 4 MB unpacked, only the script, stylesheet and fonts kept) and `markdown-it` 15.2.1, both MIT, from the npm registry. They are stored in the repository, so the app works offline apart from Claude.

### Files

| Path | Role |
| --- | --- |
| `scripts/defense-prep/app/serve.py` | Starts the server on 127.0.0.1, opens the browser, routes requests |
| `scripts/defense-prep/app/store.py` | Reads the dossier; replaces single fields; appends log rows |
| `scripts/defense-prep/app/readiness.py` | Finish line, next-question order, readiness rule |
| `scripts/defense-prep/app/staleness.py` | Quote lookup and commits since the last recheck |
| `scripts/defense-prep/app/examiner.py` | Prompts and calls to `claude` for examining, judging, drafting |
| `scripts/defense-prep/app/static/` | Page, styles, scripts, `vendor/` |
| `scripts/defense-prep/tests/test_app_*.py` | Tests, plus a stand-in for `claude` |
| `supporting-material/defense/practice/` | `sessions.jsonl` (transcripts, talks), `my-answers.json`, `settings.json` (defense date, recheck commit, models) |

Reuse from `scripts/defense-prep/check_dossier.py`: `parse_entries`, `parse_tables`, `SPECS`, the value lists and `check_dossier()`. The checker itself does not change.

### Rules that protect the dossier

- Every save is tried on a temporary copy first. If `check_dossier()` finds a problem, nothing is written and the message is shown.
- Only the changed field's text is replaced. Each file keeps its own line endings (`questions.md` uses LF, `concepts.md` CRLF).
- If a file changed on disk since the page loaded it, the save is refused and the page reloads, so a parallel Claude session or editor is safe.
- Writes are atomic. A `|` or line break in a log note is cleaned so the table stays valid.
- The server accepts only requests from its own page (host and origin check plus a per-launch token).
- The app never edits `overleaf/`, never commits, and never fills an `[author: …]` placeholder: the drafter must ask you for that fact.
- The drafter prompt carries the evidence rules of `CLAUDE.md`: name the source, invent no numbers, and mark unread papers as unverified.

## Steps

1. **Record the design** in `docs/superpowers/specs/2026-12-25-defense-practice-app-design.md` (this plan, with the approaches considered).
2. **Prove the Claude link first:** one examiner turn and one structured verdict on Q-003 with `claude -p --safe-mode --tools "" --no-session-persistence`, prompt through stdin; check reply time and that no tools are available. Do the same for the read-only drafter. If a flag behaves differently, settle that before building on it.
3. **`store.py`, test first.** On a copy of the real dossier: every field round-trips byte for byte, and bad edits and conflicts are refused.
4. **`readiness.py` and `staleness.py`, test first.** Includes the two-round rule, question order, slide ids such as `23a-23c` and "7 … and 27" resolving to real slides, and quote matching.
5. **`examiner.py` and `serve.py`**, tested with the stand-in: streaming, invalid output, timeout, `claude` missing.
6. **Pages, in order of use:** Today and Questions, then questioning rounds, Upkeep and Tasks, Concepts, interrupted talk.
7. **Documentation:** a "Practice app" section and file rows in the defense `README.md`, the `Reviewed` date, and a row in `planning/writing-log.md`.

No commit unless you ask.

## Verification

- **Tests:** `python -m unittest discover -s scripts/defense-prep/tests`, existing checker tests included.
- **In the browser, on a temporary copy of the dossier:** a full round with real Claude, including a deliberate trap ("49 times the light" on Q-003) that the verdict must catch; a talk run to the end; a concept; a proposed edit accepted and one rejected; an edit that breaks the format, refused.
- **Display:** formulas render in all 66 questions and 14 concepts with no KaTeX errors; pages checked at laptop width, in light and dark.
- **Real dossier:** start the app on it, confirm the counts match the checker (66, 14, 18), and confirm `git status` shows no dossier content change from only browsing.

Start it with:

```powershell
python scripts/defense-prep/app/serve.py
```

## Not in this version

Speech, slide pictures, access from other devices, and any change to the thesis or the slides.
