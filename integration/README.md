# The integration pass: its records at checkpoint 42

This folder holds the records of a second pass over this reference as they stood at its checkpoint 42. The pass decides every
unit of the assembled chapters: kept,
merged into the same result elsewhere, or dropped as not a result. Each kept unit is restated in the terms of the literature, its
proof completed where it had a gap and shortened where a step is a published theorem, and it is credited to the works that state it,
at the place (work, theorem, page). The first source is Hörmander's *The Analysis of Linear Partial Differential Operators* I, II, III and IV. Where a row restates or corrects a unit of `../assembled/`, the row
is the newer text.

**State at checkpoint 42 (6 December 2026, 23:31 UTC; assembled and verified 7 December, 00:11 UTC):** every one of the 25,865 units decided (25,038 kept, 687 merged into the same result elsewhere, 140 dropped as not results); all 64 chapters complete, and each of the 40 chapters of the outline has its exposition and what was learned; of the kept units, 25,036 are credited to the literature that states them (origin `known`) and 2 refine a published statement; 1,168 gaps in the earlier proofs closed and none open; hypotheses removed from 5 units because a theorem proves them; corrected theorems kept beside the units they correct (`refinements/`); the run's checker reports no error.

**After checkpoint 42.** This is the newest state of the pass taken into this repository, and every unit is decided in it. The pass's text is not printed on the site or in the PDF: in 8,533 statements and proofs it had written the mathematics as plain text with Unicode symbols, which cannot be typeset (see `../README.md`). The rework in `../rework/` takes the pass's findings in one unit at a time, each checked against its source.

**Who did what.** The pass is run by GPT-6 Astra (OpenAI), ChatGPT Pro mode, from a
prompt written by Claude Opus 5.5 (Anthropic) at effort max. The run checks its own rows (`tools/check_rows.py`, `CHECK_EVENTS.tsv`
names each check with its type). Claude Opus 5.5 at effort max read this checkpoint's note and a sample of its newest rows before publishing it. No human
has checked any of it.

**Files.**
- `rows/`: one file per chapter, one decision a line: the action, the rewritten statement and proof, the literature with its
  locators and relation, the origin, the checks;
- `STRUCTURE.json`: the integrated outline (parts, chapters, sections, the units placed in them);
- `LITERATURE.tsv`: the works cited; `CHECK_EVENTS.tsv`: every check, with who, when and of which type;
- `LEDGER.md`, `PROGRESS_LEDGER.md`: counts and progress; `OPEN_DECISIONS.md`: the decisions the run took and why;
- `INTEGRATE_LINEAR_PDE_MICROLOCAL_report.md` and `INTEGRATE_LINEAR_PDE_MICROLOCAL_checkpoint_42_out.md`: the run's report and its note for this checkpoint;
- `tools/check_rows.py`: the checker, run from a folder that also holds the reference's units.
