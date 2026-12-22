# Linear Partial Differential Equations and Microlocal Analysis: a free reference

**Read it here: [kokunoyumeto.github.io/microlocal-analysis-reference](https://kokunoyumeto.github.io/microlocal-analysis-reference/)**

The standard mathematics of linear partial differential equations and microlocal analysis in one place, with proofs and references: distributions and kernels, Fourier analysis, wavefront sets and propagation of singularities, equations with constant coefficients, pseudodifferential operators and elliptic theory, Fourier integral operators, estimates, solvability and uniqueness, spectral theory and scattering, and the analysis they rest on. 25,827 entries (theorems,
propositions, lemmas, definitions, examples, exercises) in 64 chapters.

Much of this mathematics sits in expensive books and in papers spread over decades of journals. Here anyone can look up a result, read a
proof, see where in the literature it comes from, and follow what it uses and what uses it. The results are those of the mathematicians cited
with them. Small extensions and results of our own are spread through the text; it is meant for looking things up, not as a claim to new
research.

## Ways to read it

- **On the web:** [https://kokunoyumeto.github.io/microlocal-analysis-reference/](https://kokunoyumeto.github.io/microlocal-analysis-reference/), chapter by chapter, with search.
- **As one PDF:** [MA_REFERENCE.pdf](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-22/MA_REFERENCE.pdf) (15,182 pages).
- **As one PDF for each part.** Chapters and results have the same numbers in all of them:

| Part | Volume | Chapters | Pages |
|---|---|---|---|
| I | [Distributions and kernels](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-22/MA-part-01.pdf) | 10 | 2,318 |
| II | [Fourier analysis](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-22/MA-part-02.pdf) | 8 | 1,678 |
| III | [Singularities](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-22/MA-part-03.pdf) | 6 | 905 |
| IV | [Operators with constant coefficients](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-22/MA-part-04.pdf) | 8 | 1,084 |
| V | [Pseudodifferential operators and elliptic theory](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-22/MA-part-05.pdf) | 8 | 2,404 |
| VI | [Fourier integral operators](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-22/MA-part-06.pdf) | 6 | 2,279 |
| VII | [Estimates, solvability and uniqueness](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-22/MA-part-07.pdf) | 5 | 721 |
| VIII | [Spectral theory and scattering](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-22/MA-part-08.pdf) | 6 | 744 |
| IX | [Power series and comparison of cohomology](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-22/MA-part-09.pdf) | 2 | 12 |
| X | [Analytic preliminaries](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-22/MA-part-10.pdf) | 5 | 3,063 |

- **As data:** [every entry, reference, use and check](https://kokunoyumeto.github.io/microlocal-analysis-reference/data/), as CSV and JSON.

## Citing a result

Every entry has a permanent tag of four characters, in the manner of the [Stacks project](https://stacks.math.columbia.edu). Cite it as
[MA, Tag 0JKT], with the address [https://kokunoyumeto.github.io/microlocal-analysis-reference/t/0JKT/](https://kokunoyumeto.github.io/microlocal-analysis-reference/t/0JKT/). Numbers can change from one edition to the next; tags do not, and
none is used twice. All tags are in [`tags/tags`](tags/tags).

## How it was made, and how far it has been checked

The text was written by AI systems. It began as a collection of open lessons
([open-math-courses-public](https://github.com/KokunoYumeto/open-math-courses-public)). In November and December 2026 GPT-6 Astra (ChatGPT Pro
mode) cut the lessons into single results, removed repetitions, put them in order and traced them to the literature; it also rewrote
4,461 of the 25,827 entries after comparing them with their sources. Claude Opus 5.5 at effort max built the reference and its site. In the
edition of 22 December 2026 Claude Opus 5.6 at effort max and Claude Sonnet 5.6 at effort medium repaired formulas, assumptions, titles and
layout throughout.

References to the literature stand with 4,851 of the 25,827 entries so far. AI systems have checked 23,713 of the 25,827 entries at least once and 6,427 of them at least twice; for 2,114 no check is on record. The checks
of each entry are listed on its page. **No mathematician has reviewed the text, so check a statement before you rely on it.** Where a check found a
printed statement to be wrong (19 entries), a note at its head says what fails and gives the correct form. If you find a mistake, please
[open an issue](https://github.com/KokunoYumeto/microlocal-analysis-reference/issues).

## What is in this repository

- `assembled/`: the LaTeX source of the book: `MA_REFERENCE.tex`, one file for each chapter, the figures;
- `tags/`: all tags with their entries, and the tags no longer in use;
- `rework/`, `review/`, `integration/`, `records/`: the working records behind the text: what was compared, corrected and checked;
- [`HISTORY.md`](HISTORY.md): how the reference came about, step by step, up to 18 December 2026.

The companion reference: [Operator Algebras](https://github.com/KokunoYumeto/operator-algebras-reference).

## Licence

Any rights we hold in the text and the figures are dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
The works cited belong to their authors. Labels in some figures use the DejaVu and STIX fonts, which have their own free licences.
