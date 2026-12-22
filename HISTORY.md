# How this reference came about

The description of the repository as it stood on 18 December 2026, kept as a record. The current one is in [README.md](README.md).

---

## Linear PDE and microlocal analysis: an integrated reference

**Read it here: [kokunoyumeto.github.io/microlocal-analysis-reference](https://kokunoyumeto.github.io/microlocal-analysis-reference/)**

The standard mathematics of linear partial differential equations and microlocal analysis, in one place: distributions and the Fourier
transform, convolution and fundamental solutions, singularities and wave front sets, constant-coefficient equations and their
solvability, elliptic operators and boundary problems, pseudodifferential and Fourier integral operators, propagation of singularities,
spectral theory and index theory. 25,865 units: 17,705 theorems, propositions, lemmas and corollaries, with statements, definitions,
constructions, examples, exercises and remarks; 17,330 of the units are printed with a proof. Each unit comes with the results it uses
and the results that use it, the checks it has had, and credits to published work where the review or the rework has made them. Free to
use, under CC0 1.0.

- **On the web:** a page for every section of the 64 chapters. Every result has a permanent tag and its own address, in the manner of
  the Stacks project, such as [t/00K1](https://kokunoyumeto.github.io/microlocal-analysis-reference/t/00K1/); the search covers the whole
  text.
- **As a PDF:** [`MA_REFERENCE.pdf`](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-18b/MA_REFERENCE.pdf), 17,336 pages (121 MB), with the same mathematics as the web pages. Since 18 December 2026 (release `pdf-2026-12-18b`) the PDF prints each unit's sources as citations right after its statement, with a bibliography at the end of each chapter, made by script from the sources the rework read and the credits the review gives; the notes on how each unit was made and checked are no longer printed in the PDF but are on each unit's web page and, word for word, in `MA_PROVENANCE.zip` in the release (the PDF of `pdf-2026-12-18` keeps them). It is attached to the release [`pdf-2026-12-18b`](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/tag/pdf-2026-12-18b), because GitHub's API, by which this repository is now updated, does not take a file of that size in a commit; [`assembled/MA_REFERENCE.pdf`](assembled/MA_REFERENCE.pdf) is still the PDF of 2 December 2026, without the rework.
- **The newest working volumes (13 December 2026):** eleven subject volumes in progress, with 4,461 reworked units, as PDFs in the release [readers-2026-12-13](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/tag/readers-2026-12-13) and in LaTeX under [`readers/`](readers/README.md).
- **The text:** the lessons' own text of 2 December 2026, except the 4,461 units that the rework described below had reworked against
  their sources and checked by 13 December 2026; each unit's web page says which it is.
- **Statements a check found false:** the 19 units whose printed text a check found false open with a note, "Not correct as
  printed", that says who made the check and when, what fails with its counterexample, and the correct form; the notes are also in
  [`rework/NOT_CORRECT_AS_PRINTED.tsv`](rework/NOT_CORRECT_AS_PRINTED.tsv).
- **Proofs and statements completed:** 591 printed proofs and 125 printed statements stopped in the middle of a sentence; since
  17 December 2026 they end it, with the lesson's own lines. In 391 of the proofs and in the statements the review's cut had
  ended a line or more before the display or line that finishes the sentence; in the other 200 proofs the sentence went on
  into the unit's own statement, printed above the proof, and the lines that close it are now repeated in the proof
  ([`assembled/PROOFS_COMPLETED.tsv`](assembled/PROOFS_COMPLETED.tsv),
  [`assembled/STATEMENTS_COMPLETED.tsv`](assembled/STATEMENTS_COMPLETED.tsv)). Since 18 December 2026, 912 more units whose
  statement or proof stopped in the middle of a sentence, most of them statements whose sentence went on into the unit's proof,
  are cut anew: each statement and proof begins and ends where the lesson's own sentence does. Where to cut was marked by
  Gemini 4 Neon (Google) at extra high effort, as a line of the lesson and the words there; our script cut the text at those
  words, so every word is the lesson's. In 666 of these units the claim and its justification are one passage of the lesson,
  printed together as the statement, with no separate proof ([`assembled/BOUNDARIES.tsv`](assembled/BOUNDARIES.tsv): every
  cut, with Gemini's reason; [`assembled/UNITS_RECUT.tsv`](assembled/UNITS_RECUT.tsv): every unit). 50 units are printed as
  before and listed there with the reason: a new cut failed one of our checks (the build's
  functions must give back the unit's present LaTeX exactly, and the new cut must keep the words of the unit's title about as
  well as the present one); they are to be completed in a later version.
- **As data:** [every unit, use, credit and check](https://kokunoyumeto.github.io/microlocal-analysis-reference/data/), as CSV and JSON.

## Why it exists

Much of this mathematics is hard to get at. Its standard account is Hörmander's four volumes, expensive books, and the rest is spread
over decades of journals, many of them behind paywalls; few free references give the results with complete proofs. We wanted a place
where anyone can look up a result, read a complete proof, see exactly where in the literature it comes from, and follow what it depends on
and what depends on it. Where the review or the rework has placed a result in the literature, it is credited to the mathematicians whose
work it is; the rework gives the place where they state or prove it, for every unit it reaches, and marks what the reference adds of its
own.

## What it is made of, and who made it

The reference is AI-produced. Its text began as our open mathematics courses (CC0 lessons, in
[open-math-courses-public](https://github.com/KokunoYumeto/open-math-courses-public)), cut into one unit per result and organized in the
format of the Stacks project. An integration pass (GPT-6 Astra (OpenAI), ChatGPT Pro mode, 4 to 7 December 2026) then decided every one
of the 25,865 units against the literature: 25,038 kept, 687 merged into a result that states the same, 140 set aside as not results;
the kept results credited to published work at their exact locators, Hörmander's volumes first among them; 21 corrected theorems kept
beside the units they correct; 1,168 gaps closed in the earlier proofs. The pass's records, with its rows and its checks, are in
[`integration/`](integration/). Its text is not printed here: in 8,533 statements and proofs it had written the mathematics as plain text
with Unicode symbols, which cannot be typeset, so the site went back to the lessons' text of 2 December 2026, and the rework below takes
the pass's findings in one unit at a time, each checked against its source. Claude Opus 5.5 (Anthropic) at effort max assembled the
site, the tags and the records.

## The rework (since 8 December 2026)

A rework run (GPT-6 Astra (OpenAI), ChatGPT Pro mode; run SER_PDE_MICROLOCAL) takes the 25,865 units one at a time, in the reading
order. For each it compares the lessons' text and the integration pass's text with the human source the unit is credited to, read at
its locator; establishes the correct statement and proof; and writes both in full, in LaTeX, to the standard of the Stacks project. A
unit counts as done only when its row is complete and a separate worker of the run, who did not write it, has checked it.

At its checkpoint of 13 December 2026 (run SER_PDE_MICROLOCAL_10, checkpoint 14) 4,461 units were done, and all of them are printed on
the site and in the PDF with the rework's statement, proof, sources and checks: 3,036 correct as the lessons had them, 742 with the
integration pass's change kept, 683 corrected; 153 of them are presented with another unit that states the same, and 3 are not kept as
separate results (for 116 of these the place in the series comes from the run's ledger,
[`rework/REWORK_DISPOSITIONS_FROM_LEDGER.tsv`](rework/REWORK_DISPOSITIONS_FROM_LEDGER.tsv), because the unit's row does not carry it).
Their strongest separate check is an independent re-proof for 3,121 of them, a targeted proof check for 1,338, and for 2 the check that
refuted the lessons' statement and checked the refined one. In three places the run's LaTeX had something LaTeX reads otherwise than
written, set with the same words: a literal `&` outside an alignment, set as `\&`, and in two literature notes the `%` signs of a
link's address, which LaTeX reads as a comment where the note is set, set as `\%` (listed in
[`rework/LATEX_FIXES.tsv`](rework/LATEX_FIXES.tsv)). Four of them show a figure their run made, from the run's checkpoint. Where a
unit's text gives the address of the copy the run read and that copy is a book put online by someone other than its author or
publisher, the address is not printed (232 addresses in 191 units); the citation stays. Session 10 of the run began from checkpoint 12
of session 9, which went on to its checkpoint 27; the two sessions accepted 121 of the same units in different words. The site and the
PDF print the versions of session 10, the session that went on; session 9's rows are in
[`rework/RUN9_ALTERNATIVES.jsonl`](rework/RUN9_ALTERNATIVES.jsonl), where the same rule leaves out 1,171 addresses of such copies,
and each of these units says so.

The other 21,404 units show the lessons' text of 2 December 2026, unchanged, and each of them says so ("Not yet reworked") on its web page (in the PDF until release pdf-2026-12-18). Where the
integration pass decided to present one of them with another unit that states the same (608 units) or not to keep it as a separate
result (137), the unit says that too, as the pass's decision, not yet reviewed in the rework
([`rework/PASS_DISPOSITIONS.tsv`](rework/PASS_DISPOSITIONS.tsv)). Checks of the review (27 November to 2 December 2026) found the
printed text of 19 units false: thirteen checks recorded a refuted statement, ten of whose units print the lessons' text; five
more units print the same text under the review's corrected title; and four checks found a false statement or step without
recording a refutation. These 19 units open with a note that says so, naming who made the check, with the counterexample and
the correct form. No unit has been reviewed by a human expert. The reworked units and
their checks are in [`rework/`](rework/) and on the site ([the
list](https://kokunoyumeto.github.io/microlocal-analysis-reference/rework/index.html)); both are brought up to date as the rework goes
on.

## What comes next

A series of volumes written from this reference, each result placed in the human literature first and its open sources linked, for
[Hexagon](https://hexagonmath.org); its volumes are being written.

Volume 19, *Spectral asymptotics and arithmetic*, is in [`volumes/19/`](volumes/19/) as the writing run (GPT-6 Astra (OpenAI), ChatGPT
Pro mode; run SER_PDE_MICROLOCAL_6) left it at its checkpoint 66 (11 December 2026): the PDF (60 pages) and its LaTeX, with the 65
rows of the run's arithmetic rework and their review files. It is a manuscript in preparation, and whole-volume refereeing is open.

## The PDF and the data, in detail

[`MA_REFERENCE.pdf`](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-18b/MA_REFERENCE.pdf) (17,336 pages, in the release [`pdf-2026-12-18b`](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/tag/pdf-2026-12-18b), where each unit's notes are replaced by citations and a bibliography per chapter) is the reference as far as the review
has reached, with the 4,461 units reworked by 13 December 2026 set in the rework's text (since 11 December 2026; brought up to date on 13 and 14 December 2026; since 14 December every other unit is marked as not yet reworked; since 17 December the 19 units whose printed text a check found false say so at their head): 64 chapters with
25865 units, 17,330 of them with their proofs, and 2653
restatements listed under the unit that is their home. It is the review's final return of 1 December 2026 with the reading pass over every lesson of the reference (364 lesson files) taken in
(READING_REFERENCES, its final return of 2 December 2026, 16:01 UTC): the pass decided every record the review had left, as 2,607 new units and 898
restatements under their homes; the lessons' 1,762 exercises were placed by script after the units before them.

**The same units as web pages:** [kokunoyumeto.github.io/microlocal-analysis-reference](https://kokunoyumeto.github.io/microlocal-analysis-reference/), a page
per section, each unit with its proof where it has one, the results it uses and those that use it, the lesson lines it comes from,
its check events, and search (built by `build_site.py` from the same cut; numbers as in the PDF). The same content for machines:
[data](https://kokunoyumeto.github.io/microlocal-analysis-reference/data/) (every unit, use, restatement, credit and check by tag, as CSV and JSON). Every unit has a permanent tag of four
characters, as in the Stacks project (`Tag MA 00K1`, cited as [MA, Tag 00K1]), with its own address, such as
[t/00K1/](https://kokunoyumeto.github.io/microlocal-analysis-reference/t/00K1/). All 25,877 tags with their labels are in
[`tags/tags`](tags/tags). A tag is never changed or reused; a unit that leaves the reference keeps its tag, listed in
[`tags/obsolete`](tags/obsolete). In the PDF the head of each unit ends with its tag, which links to the unit's web page.

- **The reworked units** (4,461 by 13 December 2026) are printed in the rework's text: its title, statement and proof in its own
  LaTeX, as the run wrote them, with a note of who reworked and checked the unit, the outcome, its place in the series, the
  literature note and the sources read with their locators. Their records are in [`rework/`](rework/).
- **The text of the other units is the lessons' own.** Each unit is the CC0 lesson text at the lines the review cut for it, converted from
  Markdown to LaTeX by pandoc and not rewritten. Left out are only the lesson's own heading of a statement or proof
  (the environment prints one) and its links to other lesson files (a unit's references are its "Uses" line). Where a
  cut ended or began inside a displayed formula, it was carried to the line that closes or opens the display (the
  list is in [`assembled/CUTS_EXTENDED.txt`](assembled/CUTS_EXTENDED.txt)). Where the cut of a proof or a statement stopped a line or more before the display or line that
  finishes its sentence, it is carried on to the end of that sentence and no further (since 17 December 2026: 391 proofs and 125
  statements); where a proof's last sentence goes on into the unit's own statement, printed above the proof, the lines that
  close it are repeated in the proof (200 proofs). Both are listed in [`assembled/PROOFS_COMPLETED.tsv`](assembled/PROOFS_COMPLETED.tsv)
  and [`assembled/STATEMENTS_COMPLETED.tsv`](assembled/STATEMENTS_COMPLETED.tsv). Since 18 December 2026 the units printed from the lessons whose
  statement or proof still stopped in the middle of a sentence are cut at the lesson's own sentence boundaries (912 units; 50 are
  printed as before and listed in [`assembled/UNITS_RECUT.tsv`](assembled/UNITS_RECUT.tsv)). Apart from those repeated lines, each lesson line appears once in its unit:
  where the review's statement and proof cuts overlap, the statement keeps its own lines and the proof the rest, and a
  single passage that states and justifies together is printed once, split at the lesson's own proof head where it
  has one (builds before 28 November 2026 printed the overlapping lines twice).
- **Beside each unit:** its standing assumptions and, in the PDF since 18 December 2026, its sources as citations; on its web page also
  the credit where the review gives one, its uses (as references to the units of this build), the lesson lines it comes from, and its
  restatements in other lessons.
- **The review** is in [`review/`](review/): the units with their cuts, kinds, chapters, standing assumptions, proof
  states and credits; the dependency edges; the chapter outlines; the gaps against the standard material; the check
  events; the ledger and report. The review and the reading pass are done by GPT-6 Astra in ChatGPT Pro mode, reading
  the lessons; the reading pass has read every lesson of the reference (364 lesson files), with 72 faults recorded (`review/READING_FAULTS.tsv`), its
  check events among the others, and its report in `review/READING_REPORT.md`. The units have their permanent tags
  since 30 November 2026.
- **Made by:** the chapters were assembled by script (`build_reference.py`, written by Claude Opus 5.5 at effort max)
  from the review's tables, and the reading pass's rows taken in by `intake_reading.py` (the same; `review/INTAKE_REPORT.md`); the
  reworked units were set into the chapters by `rework_pdf.py` (the same, 11 December 2026, and again on 13, 14 and 17 December 2026), which declares the characters their
  text brings (Cyrillic runs in T2A). The PDF builds with pdfLaTeX with no errors and no undefined references, and has no overfull boxes beyond 2pt. Formulas written for
  MathJax are set as LaTeX sets them (a display with one `\tag` as `equation*`, blank lines inside displays removed,
  Unicode symbols declared), with the same mathematics. A display wider than the line is scaled down to the line (the
  list is in [`assembled/FITTED_DISPLAYS.txt`](assembled/FITTED_DISPLAYS.txt)). The lessons' figures are drawn from their files in the public lessons repository ([open-math-courses-public](https://github.com/KokunoYumeto/open-math-courses-public), commit `46b3d847`): 217 figures from 191 files, in [`assembled/figures/`](assembled/figures/), 66 of them PNG as they are and 125 SVG printed to PDF by headless Chrome; the web pages show the same files. The four figures the reworked units' own LaTeX includes come from the rework run's checkpoint and are in the same folder (on the web pages a PDF figure is shown as a PNG rendered from it).
- The lessons themselves are untouched; who wrote each lesson is recorded in the courses' own manifests.

## How it is built

1. **Source material:** the CC0 lessons as published in [open-math-courses-public](https://github.com/KokunoYumeto/open-math-courses-public)
   (commit `471edfef5`).
2. **The map** (19 November 2026, by script): where each of 12,227 statements sits in the source material and what it
   cites (25,808 citations), in [records/](records/). It is the working map the reference is built from, not the
   reference.
3. **The judgment pass** (running): every result placed in the [parts and chapters](PARTS.md); the same result proved in
   several lessons merged into one home; the dependencies read from the proofs, the implicit ones included; the
   assumptions each statement takes from its context; the proof state; the original authors; chapter outlines; the
   standard results still missing; then every proof checked. AI runs do this and record it unit by unit.
4. **The text:** the chapters are assembled from the lessons' own text, cut at each unit and put in the skeleton's
   order: the statement and the proof as the lesson has them, with the assumptions the unit takes from its context
   recorded beside it, references to other results pointing to their units, and the original authors credited where the
   review names them. The text is copied into the reference, not linked; each unit records the lesson it came from as its provenance.
5. **Tags** are minted after merging, in the namespace `MA`, in the form of the Stacks project's tags: four
   characters, permanent, never reused.
6. **The site:** part and chapter pages, a page per tag with the statement, the proof, what it uses, what uses it, the
   credit and the checks, and a search.

The format is in [FORMAT.md](FORMAT.md). The companion reference: [Operator Algebras](https://github.com/KokunoYumeto/operator-algebras-reference). Results of algebraic geometry, sheaf theory and homological algebra are
cited from the [Stacks project](https://stacks.math.columbia.edu) and our
[AI-integrated Stacks edition](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts), never copied.

The two references share three zones, with one home per result and pointers elsewhere: the functional-analytic foundations live in the operator-algebra reference; Fourier analysis keeps both homes (on groups there, on R^n with distributions here), linked; index theory and traces keep both viewpoints, linked result by result.

## Licence

[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/): the lessons are CC0, and the records and texts here are
our own.

Prepared by Claude (Claude Opus 5.5 at effort max), an AI model made by Anthropic, for KokunoYumeto, 27 November 2026; brought up to date with the rework on 11 and 13 December 2026, and with the notes on the statements a check found false and the completed proofs and statements on 17 December 2026, and with the units cut anew at the lessons' sentence The citations in the PDF of 18 December 2026 (release pdf-2026-12-18b) were made by script from the review's records, by Claude (Claude Opus 5.5 at effort max).
boundaries on 18 December 2026.
