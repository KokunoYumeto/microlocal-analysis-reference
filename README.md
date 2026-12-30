# Linear Partial Differential Equations and Microlocal Analysis: a free reference

**Read it here: [kokunoyumeto.github.io/microlocal-analysis-reference](https://kokunoyumeto.github.io/microlocal-analysis-reference/)**

**The finished books (PDF): [*Distributions*](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-30/DISTRIBUTIONS.pdf), 532 pages, and [*Operators with Constant Coefficients*](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-30/CONSTANT_COEFFICIENTS.pdf), 693 pages**

## What this is

The standard mathematics of linear partial differential equations and microlocal analysis in one place, with proofs and references: distributions and kernels, Fourier analysis, wavefront
sets and propagation of singularities, equations with constant coefficients, pseudodifferential operators and elliptic theory, Fourier integral operators, estimates, solvability
and uniqueness, spectral theory and scattering, and the analysis they rest on. 20,984 entries (theorems, propositions, lemmas, definitions, examples, exercises) in 68 chapters.

Every result has a permanent name and a page of its own. There one can read the proof, see where in the literature the result comes from, and follow what it uses
and what uses it. The results are those of the mathematicians cited with them.

## Why it exists

The key results of this field are spread over many books, above all the four volumes of Hörmander, and over papers from many decades. Here they stand in one place, extended a
little, and each of them is easy to find, to read and to cite. That is the main idea. The text

- gives exact statements with their proofs, which stay where they are and can be cited;
- says who found the results and where they are published, as far as we know it;
- keeps different proofs of a theorem if they show different things, because not only the theorems should stay known, but also the ideas around them;
- can be read, copied and changed by everyone.

It has a second use. To write such a text, an AI system goes through a large body of work and sees all of it together. This brings out things that are easy to miss in single papers: gaps and
misprints, shorter proofs, and results that belong together.

## What is finished, and what is a draft

- **Finished: the book *Distributions*.** 497 definitions, theorems and examples in 57 sections: test functions and distributions, derivatives and products, convolution, kernels
  and nuclear spaces, the Fourier transform, homogeneous distributions and complex powers, fundamental solutions, distributions on manifolds and at a boundary, currents, and
  Hairer's reconstruction theorem. Every result stands once, with a full proof, and many of the main theorems have a second or a third one. There are tables of Fourier transforms
  and of fundamental solutions. [PDF](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-30/DISTRIBUTIONS.pdf), [LaTeX](book/).
- **Finished: the book *Operators with Constant Coefficients*.** 606 definitions, theorems and examples in 74 sections: which equations P(D)u = f can be solved, where, and how smooth
  the solutions are. The ten chapters treat the comparison of operators, equations in open sets, hypoelliptic and parabolic operators, hyperbolic operators, lacunas, mixed problems, plurisubharmonic functions
  and Hörmander's estimates for the Cauchy–Riemann equations, convolution equations, systems of equations, and what was proved recently and is open. It uses the first book. [PDF](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-30/CONSTANT_COEFFICIENTS.pdf), [LaTeX](book/).
- **Draft: the rest**, 19,881 entries. The mathematics is there, with proofs and references, but many results are proved in more than one place, and the
  order is not yet that of a book. The draft is being rewritten book by book. The next book is on function spaces and harmonic analysis.

On the website the finished sections are marked. Each of their statements has a page of its own, with its proofs, its references, what it uses and what uses it.

## Results of our own, and corrections to the literature

The two are kept apart.

- **Papers.** Two papers correct remarks in the fourth volume of Hörmander's *Analysis of Linear Partial Differential Operators* and prove what is true in their place: [hexagon:2612.00989](https://hexagonmath.org/2612.00989) on the definition of Lagrangian distributions by
  iterated tests, and [hexagon:2612.00986](https://hexagonmath.org/2612.00986) on ideals of positive Lagrangian manifolds. Eight papers of December 2026 come from the work on the books.
  - On distributions: the exact order in Schwartz's kernel theorem ([hexagon:2612.11199](https://hexagonmath.org/2612.11199)), and oscillatory integrals at critical points of the phase, which never decay faster than τ^(−n/2) ([hexagon:2612.11264](https://hexagonmath.org/2612.11264)).
  - On equations with constant coefficients: the smallest singular supports of solutions, with a geometric description of the open sets in which the equation can be solved for all distributions, also if the right side depends on a parameter, and of the curves along which
    singularities run ([hexagon:2612.11025](https://hexagonmath.org/2612.11025)); right inverses modulo smooth functions ([hexagon:2612.11107](https://hexagonmath.org/2612.11107)); hyperbolic polynomials ([hexagon:2612.11086](https://hexagonmath.org/2612.11086)); lacunas
    ([hexagon:2612.11112](https://hexagonmath.org/2612.11112)); Runge approximation for parabolic equations and systems with coefficients that depend only on time ([hexagon:2612.11050](https://hexagonmath.org/2612.11050)); and Schauder estimates with constants that do not depend
    on added terms ([hexagon:2612.11128](https://hexagonmath.org/2612.11128)). The second book contains most of these results with their proofs.
- **Statements without a known source.** We searched the literature for the following theorems of the books and found no source; for most of them the search was short. If you know one, please [tell us](https://github.com/KokunoYumeto/microlocal-analysis-reference/issues).
  - *Distributions.* If the pull-back of all distributions by a smooth map exists, then the map is a submersion (Theorem 8.1.5). For real analytic maps this follows from a theorem of Jeddi (2002).
  - Near a critical point of a real phase function in n variables, the oscillating integrals with frequency τ are not all O(τ^(−N)) if N > n (Theorem 8.1.6). The paper on oscillatory integrals named above proves this for all N > n/2; Arnold, Gusein-Zade and Varchenko expected it for real analytic phase functions.
  - The best bound for the order of the kernel of a bilinear form that is continuous for the norms of C^k and C^l: k + l + ⌊min(m, n)/2⌋ + 1 (Theorem 4.2.7).
  - A positive measure on an open set is the restriction of a distribution on a larger open set if and only if a power of the distance to the boundary makes it finite on compact sets (Theorem 1.2.10).
  - For real functions f and g without critical zeros, H(f)/(g + iε) converges for ε → 0 if and only if log|g| is locally integrable on the surface f = 0 (Proposition 8.5.8).
  - *Operators with Constant Coefficients.* An open set is P-convex for singular supports if and only if the distance to its complement satisfies a minimum principle in the translates of certain vector spaces that depend only on P (Theorem 2.8.8).
  - The supports or the singularities of all solutions of P(D)u = 0 are propagated along curves in a cone if and only if certain hyperplanes are not characteristic or carry no singularities (Theorems 4.12.2 and 4.12.3).
  - Every hyperbolic polynomial of degree m is, up to a constant factor, of the form h(ξ, 1, i) with a homogeneous hyperbolic polynomial h of degree m with real coefficients (Theorem 4.2.2).
  - For every compact convex set K in the plane with interior points, every smooth function f can be written as the integral of a smooth function u over the translates x + K. For every n ≥ 3 there is a convex set in n dimensions for which this is false (Proposition 8.4.8).
  - There is a closed space of harmonic functions on ℝ³, not {0}, that is invariant under translations and contains no exponential function (Theorem 8.10.8).
- **Corrections** to printed works stand in the [catalogue of mathematical errata](https://github.com/KokunoYumeto/mathematical-errata). The page of a theorem names the mistakes in print that concern it.

## Ways to read it

- **On the web:** [https://kokunoyumeto.github.io/microlocal-analysis-reference/](https://kokunoyumeto.github.io/microlocal-analysis-reference/). Every chapter opens with its main results. There is an
  [index of all main results](https://kokunoyumeto.github.io/microlocal-analysis-reference/names/), a search, and a [bibliography](https://kokunoyumeto.github.io/microlocal-analysis-reference/bib/) that shows for each book and paper where its
  theorems stand here.
- **The finished books:** [DISTRIBUTIONS.pdf](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-30/DISTRIBUTIONS.pdf) (532 pages) and [CONSTANT_COEFFICIENTS.pdf](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-30/CONSTANT_COEFFICIENTS.pdf) (693 pages).
- **Everything, drafts included, as one PDF:** [MA_REFERENCE.pdf](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-30/MA_REFERENCE.pdf) (13,549 pages).
- **As one PDF for each part.** Chapters and results have the same numbers in all of them:

| Part | Volume | Chapters | Pages |
|---|---|---|---|
| I | [Distributions and kernels](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-30/MA-part-01.pdf) | 11 | 982 |
| II | [Fourier analysis](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-30/MA-part-02.pdf) | 8 | 886 |
| III | [Singularities](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-30/MA-part-03.pdf) | 6 | 984 |
| IV | [Operators with constant coefficients](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-30/MA-part-04.pdf) | 11 | 631 |
| V | [Pseudodifferential operators and elliptic theory](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-30/MA-part-05.pdf) | 8 | 2,726 |
| VI | [Fourier integral operators](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-30/MA-part-06.pdf) | 6 | 2,584 |
| VII | [Estimates, solvability and uniqueness](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-30/MA-part-07.pdf) | 5 | 798 |
| VIII | [Spectral theory and scattering](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-30/MA-part-08.pdf) | 6 | 824 |
| IX | [Power series and comparison of cohomology](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-30/MA-part-09.pdf) | 2 | 13 |
| X | [Analytic preliminaries](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/pdf-2026-12-30/MA-part-10.pdf) | 5 | 3,155 |

- **As data:** [every entry, reference, use and check](https://kokunoyumeto.github.io/microlocal-analysis-reference/data/), as CSV and JSON.

## Citing a result

Every entry has a permanent tag of four characters, in the manner of the [Stacks project](https://stacks.math.columbia.edu). Cite it as
[MA, Tag 0JKT], with the address [https://kokunoyumeto.github.io/microlocal-analysis-reference/t/0JKT/](https://kokunoyumeto.github.io/microlocal-analysis-reference/t/0JKT/). Numbers can change from one edition to the next; tags do not, and
none is used twice. All tags are in [`tags/tags`](tags/tags).

## How it was made, and how far it has been checked

The text was written by AI systems, under the coordination of Floris Alderliefste. It began as a collection of open lessons
([open-math-courses-public](https://github.com/KokunoYumeto/open-math-courses-public)) by GPT-6 Astra and GPT-6.1 Sol at reasoning effort ultra, with some by Claude Opus 5.5 at effort max. In November and December 2026 GPT-6 Astra (ChatGPT Pro
mode) cut the lessons into single results, removed repetitions, put them in order and traced them to the literature; it also rewrote 3,267 of the
19,881 entries of the present draft after comparing them with their sources. Claude Opus 5.5 at effort max built the reference and its site, and Gemini 4 Neon at effort extra high
marked where entries that had been cut short begin and end. In December 2026 Claude Opus 5.6 at effort max and Claude Sonnet 5.6 at effort medium
repaired formulas, assumptions, titles and layout throughout; Claude Sonnet 5.6 at effort high grouped the sections of each chapter by topic and
picked its main results. The finished sections were written in December 2026 by Claude Opus 5.6 at effort max, from the lessons, most of them by GPT-6 Astra, and from the
literature, and both are named as authors of the books. They take the place of 5,946 older entries, whose text can still be read at their old addresses.

Other runs of Claude Opus 5.6 at effort max, which had not written the text, have derived the proofs in the finished sections again, and the gaps and mistakes that they found have been
corrected. Gemini 4 Carbon at effort high has compared the second book with a part of the lessons and has checked a part of its last chapters. Of the 19,881 entries of the draft AI systems have checked 18,273 at least once and
3,305 at least twice; for 1,608 no check is on record. The checks of each entry are listed on its page. References to the literature stand with
6,539 of the 20,984 entries; the places come from AI systems and have only partly been compared with the sources, so check a place before you cite it.

**No mathematician has reviewed the text, so check a statement before you rely on it.** Where a check found a printed statement to be wrong (11
entries), a note at its head says what fails and gives the correct form. If you find a mistake, please
[open an issue](https://github.com/KokunoYumeto/microlocal-analysis-reference/issues).

## What is in this repository

- `book/`: the LaTeX source of the finished books;
- `assembled/`: the LaTeX source of the whole reference: `MA_REFERENCE.tex`, one file for each chapter, the figures;
- `tags/`: all tags with their entries, and the tags no longer in use;
- `rework/`, `review/`, `integration/`, `records/`: the working records behind the text: what was compared, corrected and checked;
- [`HISTORY.md`](HISTORY.md): how the reference came about, step by step, up to 18 December 2026.

The companion reference: [Operator Algebras](https://github.com/KokunoYumeto/operator-algebras-reference).

## Licence

Any rights we hold in the text and the figures are dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
The works cited belong to their authors. Labels in some figures use the DejaVu and STIX fonts, which have their own free licences.
