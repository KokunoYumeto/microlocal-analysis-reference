# The integration pass (in progress)

This folder holds the current state of a second pass over this reference. Every unit of the assembled chapters is decided: kept,
merged into the same result elsewhere, or dropped as not a result. Each kept unit is restated in the terms of the literature, its
proof completed where it had a gap and shortened where a step is a published theorem, and it is credited to the works that state it,
at the place (work, theorem, page). The first source is Hörmander's *The Analysis of Linear Partial Differential Operators* I, II, III and IV. Where a row restates or corrects a unit of `../assembled/`, the row
is the newer text.

**State at checkpoint 32 (6 December 2026, 10:28 UTC):** 5,609 of the 25,865 units decided (5,410 kept, 183 merged into the same result elsewhere, 16 dropped as not results); 20 of the 64 chapters complete; every kept unit is credited to the literature that states it (origin `known`); 970 gaps in the earlier proofs closed and none open; three hypotheses removed because a theorem proves them, and twelve corrected theorems kept beside the units they correct (`refinements/`). The pass continues; this folder is replaced by the newer state as checkpoints arrive.

**Who did what.** The pass is run by GPT-6 Astra (OpenAI), ChatGPT Pro mode (its numerical effort setting is not exposed), from a
prompt written by Claude Opus 5.5 (Anthropic) at effort max. The run checks its own rows (`tools/check_rows.py`, `CHECK_EVENTS.tsv`
names each check with its type). Claude Opus 5.5 at effort max read the newest rows of this checkpoint before publishing it. No human
has checked any of it.

**Files.**
- `rows/`: one file per chapter, one decision a line: the action, the rewritten statement and proof, the literature with its
  locators and relation, the origin, the checks;
- `STRUCTURE.json`: the integrated outline (parts, chapters, sections, the units placed in them);
- `LITERATURE.tsv`: the works cited; `CHECK_EVENTS.tsv`: every check, with who, when and of which type;
- `LEDGER.md`, `PROGRESS_LEDGER.md`: counts and progress; `OPEN_DECISIONS.md`: the decisions the run took and why;
- `INTEGRATE_LINEAR_PDE_MICROLOCAL_report.md` and `INTEGRATE_LINEAR_PDE_MICROLOCAL_checkpoint_32_out.md`: the run's report and its note for this checkpoint;
- `tools/check_rows.py`: the checker, run from a folder that also holds the reference's units.
