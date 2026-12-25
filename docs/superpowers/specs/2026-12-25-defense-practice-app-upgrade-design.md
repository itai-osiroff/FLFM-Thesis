# Defense Practice App Upgrade Design

> **Status:** active (approved by the author 2026-12-25)
>
> **Reviewed:** 2026-12-25

Extends `2026-12-25-defense-practice-app-design.md`, whose rules for saving, privacy and evidence stay as they are.

## Why

A walk through the first version showed that a weak answer was a dead end, that the verdict pushed the author's own words out of view, that 39 of the 66 questions cite a figure the app could not show, and that a reload lost the round. The author will use the app both in short daily sessions and in long rehearsals.

## Approaches

Four packages were offered. The author chose **answer review with retry** and **figures**, not "live exam feel" (visible countdown, distinct examiners, full keyboard control) or "memory and progress" (rereading past exchanges, trends). For figures, copying the source PDFs was rejected because several figures are drawn inside the LaTeX; cutting all of them from the built thesis PDF covers every one with its caption.

## Design

- **Review.** The author's answers stand beside the prepared answer. Phrases the judge quotes are highlighted in the author's text, with the reason under the answer.
- **Retry.** "Answer it again" keeps the first answer and its missing points in view. The judge gets the first attempt and says what improved. The log keeps the outcome of the first attempt; the second goes into the note and the saved session.
- **Figures.** `make_figures.py` cuts each figure and caption from `overleaf/thesis.pdf` into the app. While answering, only figures named in what the examiner said are offered, because the others can hint at the answer; the review offers every figure of the entry. Upkeep says when the thesis source is newer than the pictures.
- **15 minutes.** One button on Today takes questions in the usual order and starts no new question after 15 minutes.
- **Mock exam.** 45 minutes, mostly tier A, examiners mixed, no verdicts until the end. Judging runs in the background. The report shows every outcome for confirmation, what repeats, and what to fix first. Only confirmed outcomes are logged.
- **Reload.** A round in progress is kept in the browser's local storage and offered again after a reload.

## Not included

Everything the author did not choose, slide pictures, and speech.
