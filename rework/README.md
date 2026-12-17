# The units reworked against their sources and checked

This folder holds the units of the reference that have been reworked against their sources and checked, as the site
([the list](https://kokunoyumeto.github.io/microlocal-analysis-reference/rework/index.html)) and the PDF ([`MA_REFERENCE.pdf`](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-17b/MA_REFERENCE.pdf), attached to a release) print them.

**The rework.** Since 8 December 2026 a rework run (GPT-6 Astra (OpenAI), ChatGPT Pro mode; run SER_PDE_MICROLOCAL, continued in later sessions) takes the 25,865 units of the
reference one at a time, in the reading order. For each unit it compares the lessons' text and the text of the integration pass of
4 to 7 December 2026 with the human source the unit is credited to, read at its locator; establishes the correct statement and
proof; and writes both in full, in LaTeX, to the standard of the Stacks project.

**When a unit counts as done.** The run's prompt: "A unit counts once it has its complete and checked row in `REWORK.jsonl` and
the check event of a separate worker of this run who did not write it." The row holds the statement and the proof in full LaTeX;
which text each comes from, or that it is new; the source and the exact locator read; the outcome (correct as the lessons have
it; the pass's change kept; corrected, with the reason); and the check event of the separate worker, who checks "the statement
against the source and the proof, the proof step by step, and the LaTeX". A check script of the run tests every row at every
checkpoint for its form: the mathematics in LaTeX, a source with its locator, the separate check present.

**What is here: checkpoint 14 of 13 December 2026.** The run had done 4,461 of the 25,865 units; 4,461 of them are here:

- 3,036 correct as the lessons had them, 742 with the integration pass's change kept, 683 corrected;
- 4,305 kept as units of their own, 153 presented with another unit that states the same, 3 not kept as separate results;
- their strongest check by a worker other than the writer: an independent re-proof for 3,121, a targeted proof check for 1,338, and for 2 the check that refuted the lessons' statement and checked the refined one;
  196 of them were checked by two or more workers.

Every accepted unit of the checkpoint is published.
In 3 units the run's LaTeX had '%' in a link's address or a literal `&` outside an alignment, set as LaTeX with the same words (3 places, listed in `LATEX_FIXES.tsv`).
Where a unit's text gives the address of the copy the run read and that copy is a book put online by someone other than its author or publisher, the address is not printed (232 addresses in 191 units); the citation stays.
4 figures that reworked units include were made by the run; the files come from its checkpoint and are in `assembled/figures/`.
Before publication a script (`rework_overlay.py`, written by Claude Opus 5.5 at effort max) tested each unit again: its row
complete, its LaTeX free of Unicode stand-ins for mathematics, its source with a locator, the check event of a worker other than
its writer, and nothing in its title, statement, proof or literature note that LaTeX reads otherwise than written
(`rework_sweep.py`). No unit has been reviewed by a human expert, and none has a formal proof.

The other 21,404 units still show the lessons' text of 2 December 2026, unchanged, and each of them says so. The site, the PDF and this folder are brought up
to date as the rework goes on.
Where the integration pass of 4 to 7 December 2026 decided to present one of these units with another unit that states the same (608 units) or not to keep it as a separate result (137), the unit says that too, as the pass's decision, not yet reviewed in the rework (`PASS_DISPOSITIONS.tsv`). The pass's own text of these units is not printed (it is kept in `integration/`); its decisions are. The reasons it gave for its merges are not printed either: in many of them the conversion to plain text lost the spaces around numbers and formulas, and their numbers are the pass's own row numbers.
For 116 reworked units the place in the series comes from the run's ledger (`INVENTORY.tsv`), because the unit's row does not carry it (`REWORK_DISPOSITIONS_FROM_LEDGER.tsv`); the ledger's sentences about the run's own files are left out of the reasons.
Session 10 of the run began from checkpoint 12 of session 9, which went on to its checkpoint 27; the two sessions accepted 121 of the same units in different words. The site and the PDF print the versions of session 10, the session that went on; session 9's rows are in `RUN9_ALTERNATIVES.jsonl` and are compared in `RUN9_ALTERNATIVES.tsv`, and each of these units says so. In session 9's rows too, the address of a copy that someone other than its author or publisher put online is not given (1,171 addresses); the citation stays.

## Files

- `rework.csv`, `rework.json`: every reworked unit: tag, label, title, outcome, statement and proof (LaTeX), the sources read with
  their locators, the literature note, origin and source class, corrections with their reasons, its place in the series, run and
  checkpoint.
- `rework_checks.csv`, `rework_checks.json`: every check event of these units: date, who, the worker, type, outcome, finding.
- `HELD_BACK.tsv`: accepted units not published, with the reason.
- `LATEX_FIXES.tsv`: every mechanical fix of the run's LaTeX: unit, field, kind, the text before and after.
- `REWORK.json`: the counts.
- `NOT_CORRECT_AS_PRINTED.tsv`: the 19 units whose printed text a check found false, with the note each prints at its head: the date of the check and who made it, what fails, with the counterexample, and the correct form; `\unitref{TAG}` in a note stands for the unit with that tag.
- `PASS_DISPOSITIONS.tsv`: the integration pass's decisions on units not yet reworked: unit, tag, merge or set aside, the unit it is presented with, the reason.
- `REWORK_DISPOSITIONS_FROM_LEDGER.tsv`: the reworked units whose place in the series is taken from the run's ledger, with the pass's decision and what the unit's row said.
- `RUN9_ALTERNATIVES.jsonl`, `RUN9_ALTERNATIVES.tsv`: session 9's rows of the units both sessions accepted, and how far the two versions differ.

The run's records keep the addresses of the copies it read; they are not reproduced here.
