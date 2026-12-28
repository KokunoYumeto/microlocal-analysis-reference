# Linear Partial Differential Equations and Microlocal Analysis: a free reference

**Read it here: [kokunoyumeto.github.io/microlocal-analysis-reference](https://kokunoyumeto.github.io/microlocal-analysis-reference/)**

**The first finished book (PDF): [*Distributions*](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-28c/DISTRIBUTIONS.pdf), 532 pages**

## What this is

The standard mathematics of linear partial differential equations and microlocal analysis in one place, with proofs and references: distributions and kernels, Fourier analysis, wavefront
sets and propagation of singularities, equations with constant coefficients, pseudodifferential operators and elliptic theory, Fourier integral operators, estimates, solvability
and uniqueness, spectral theory and scattering, and the analysis they rest on. 23,150 entries (theorems, propositions, lemmas, definitions, examples, exercises) in 65 chapters.

Every result has a permanent name and a page of its own. There one can read the proof, see where in the literature the result comes from, and follow what it uses
and what uses it. The results are those of the mathematicians cited with them.

## Why it exists

Most of this mathematics is in expensive books, above all in the four volumes of Hörmander, and in papers from many decades, often behind a paywall. One can ask an AI
system for the proof of a standard theorem. This costs money too, the answer is different every time, and nobody can cite it. So we make a text that

- is free for everyone, without an account, and may be copied and changed;
- gives exact statements with their proofs, which stay where they are and can be cited;
- says who found the results and where they are published, as far as we know it;
- keeps different proofs of a theorem if they show different things, because not only the theorems should stay known, but also the ideas around them.

## What is finished, and what is a draft

- **Finished: the book *Distributions*.** 497 definitions, theorems and examples in 57 sections: test functions and distributions, derivatives and products, convolution, kernels
  and nuclear spaces, the Fourier transform, homogeneous distributions and complex powers, fundamental solutions, distributions on manifolds and at a boundary, currents, and
  Hairer's reconstruction theorem. Every result stands once, with a full proof, and many of the main theorems have a second or a third one. There are tables of Fourier transforms
  and of fundamental solutions. [PDF](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-28c/DISTRIBUTIONS.pdf), [LaTeX](book/).
- **Draft: the rest**, 22,653 entries. The mathematics is there, with proofs and references, but many results are proved in more than one place, and the
  order is not yet that of a book. The draft is being rewritten book by book. The next one is *Operators with constant coefficients*.

On the website the finished sections are marked. Each of their statements has a page of its own, with its proofs, its references, what it uses and what uses it.

## Results of our own, and corrections to the literature

The two are kept apart.

- **Results.** Two papers correct remarks in the fourth volume of Hörmander's *Analysis of Linear Partial Differential Operators* and prove what is true in their place: [hexagon:2612.00989](https://hexagonmath.org/2612.00989) on the definition of Lagrangian distributions by
  iterated tests, and [hexagon:2612.00986](https://hexagonmath.org/2612.00986) on ideals of positive Lagrangian manifolds.
- **Statements without a known source.** We searched the literature for the following theorems of the book and found no source. If you know one, please [tell us](https://github.com/KokunoYumeto/microlocal-analysis-reference/issues).
  - If the pull-back of all distributions by a smooth map exists, then the map is a submersion (Theorem 8.1.5).
  - Near a critical point of a real phase function in n variables, the oscillating integrals with frequency τ are not all O(τ^(−N)) if N > n (Theorem 8.1.6). If the phase function is real analytic, this is true for all N > n/2 (Proposition 9.2.4); Arnold, Gusein-Zade and Varchenko expected it. For smooth phase functions we prove it in many cases (Proposition 8.1.7).
  - The best bound for the order of the kernel of a bilinear form that is continuous for the norms of C^k and C^l: k + l + ⌊min(m, n)/2⌋ + 1 (Theorem 4.2.7).
  - A positive measure on an open set is the restriction of a distribution on a larger open set if and only if a power of the distance to the boundary makes it finite on compact sets (Theorem 1.2.10).
  - For real functions f and g without critical zeros, H(f)/(g + iε) converges for ε → 0 if and only if log|g| is locally integrable on the surface f = 0 (Proposition 8.5.8).
- **Corrections** to printed works stand in the [catalogue of mathematical errata](https://github.com/KokunoYumeto/mathematical-errata). The page of a theorem names the mistakes in print that concern it.

## Ways to read it

- **On the web:** [https://kokunoyumeto.github.io/microlocal-analysis-reference/](https://kokunoyumeto.github.io/microlocal-analysis-reference/). Every chapter opens with its main results. There is an
  [index of all main results](https://kokunoyumeto.github.io/microlocal-analysis-reference/names/), a search, and a [bibliography](https://kokunoyumeto.github.io/microlocal-analysis-reference/bib/) that shows for each book and paper where its
  theorems stand here.
- **The finished book:** [DISTRIBUTIONS.pdf](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-28c/DISTRIBUTIONS.pdf) (532 pages).
- **Everything, drafts included, as one PDF:** [MA_REFERENCE.pdf](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-28c/MA_REFERENCE.pdf) (14,619 pages).
- **As one PDF for each part.** Chapters and results have the same numbers in all of them:

| Part | Volume | Chapters | Pages |
|---|---|---|---|
| I | [Distributions and kernels](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-28c/MA-part-01.pdf) | 11 | 1,092 |
| II | [Fourier analysis](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-28c/MA-part-02.pdf) | 8 | 1,306 |
| III | [Singularities](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-28c/MA-part-03.pdf) | 6 | 992 |
| IV | [Operators with constant coefficients](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-28c/MA-part-04.pdf) | 8 | 1,162 |
| V | [Pseudodifferential operators and elliptic theory](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-28c/MA-part-05.pdf) | 8 | 2,726 |
| VI | [Fourier integral operators](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-28c/MA-part-06.pdf) | 6 | 2,584 |
| VII | [Estimates, solvability and uniqueness](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-28c/MA-part-07.pdf) | 5 | 798 |
| VIII | [Spectral theory and scattering](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-28c/MA-part-08.pdf) | 6 | 824 |
| IX | [Power series and comparison of cohomology](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-28c/MA-part-09.pdf) | 2 | 13 |
| X | [Analytic preliminaries](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-28c/MA-part-10.pdf) | 5 | 3,155 |

- **As data:** [every entry, reference, use and check](https://kokunoyumeto.github.io/microlocal-analysis-reference/data/), as CSV and JSON.

## Citing a result

Every entry has a permanent tag of four characters, in the manner of the [Stacks project](https://stacks.math.columbia.edu). Cite it as
[MA, Tag 0JKT], with the address [https://kokunoyumeto.github.io/microlocal-analysis-reference/t/0JKT/](https://kokunoyumeto.github.io/microlocal-analysis-reference/t/0JKT/). Numbers can change from one edition to the next; tags do not, and
none is used twice. All tags are in [`tags/tags`](tags/tags).

## How it was made, and how far it has been checked

The text was written by AI systems, under the coordination of Floris Alderliefste. It began as a collection of open lessons
([open-math-courses-public](https://github.com/KokunoYumeto/open-math-courses-public)) by GPT-6 Astra and GPT-6.1 Sol at reasoning effort ultra, with some by Claude Opus 5.5 at effort max. In November and December 2026 GPT-6 Astra (ChatGPT Pro
mode) cut the lessons into single results, removed repetitions, put them in order and traced them to the literature; it also rewrote 3,377 of the
22,653 entries of the present draft after comparing them with their sources. Claude Opus 5.5 at effort max built the reference and its site, and Gemini 4 Neon at effort extra high
marked where entries that had been cut short begin and end. In December 2026 Claude Opus 5.6 at effort max and Claude Sonnet 5.6 at effort medium
repaired formulas, assumptions, titles and layout throughout; Claude Sonnet 5.6 at effort high grouped the sections of each chapter by topic and
picked its main results. The finished sections were written in December 2026 by Claude Opus 5.6 at effort max, from the lessons, most of them by GPT-6 Astra, and from the
literature, and both are named as authors of the book. They take the place of 3,174 older entries, whose text can still be read at their old addresses.

A second run of Claude Opus 5.6 at effort max has derived the proofs in the finished sections again, and the gaps and mistakes that it found have been
corrected. Of the 22,653 entries of the draft AI systems have checked 20,576 at least once and
3,531 at least twice; for 2,077 no check is on record. The checks of each entry are listed on its page. References to the literature stand with
7,559 of the 23,150 entries; the places come from AI systems and have only partly been compared with the sources, so check a place before you cite it.

**No mathematician has reviewed the text, so check a statement before you rely on it.** Where a check found a printed statement to be wrong (15
entries), a note at its head says what fails and gives the correct form. If you find a mistake, please
[open an issue](https://github.com/KokunoYumeto/microlocal-analysis-reference/issues).

## What is in this repository

- `book/`: the LaTeX source of the finished book;
- `assembled/`: the LaTeX source of the whole reference: `MA_REFERENCE.tex`, one file for each chapter, the figures;
- `tags/`: all tags with their entries, and the tags no longer in use;
- `rework/`, `review/`, `integration/`, `records/`: the working records behind the text: what was compared, corrected and checked;
- [`HISTORY.md`](HISTORY.md): how the reference came about, step by step, up to 18 December 2026.

The companion reference: [Operator Algebras](https://github.com/KokunoYumeto/operator-algebras-reference).

## Licence

Any rights we hold in the text and the figures are dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
The works cited belong to their authors. Labels in some figures use the DejaVu and STIX fonts, which have their own free licences.
