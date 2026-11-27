# Linear PDE and Microlocal Analysis: a reference in the manner of the Stacks project

Every result of the standard material on linear partial differential equations and microlocal analysis, from distributions and the Fourier transform through singularities and wave front sets, operators with constant coefficients, pseudodifferential operators and elliptic theory, Fourier integral operators, estimates and solvability, to spectral theory and scattering, in one place: each a unit with its statement and complete proof, a
label and later a permanent tag, its place in a fixed order of parts and chapters, the results it rests on, and the
original authors credited. Free to use, under CC0 1.0.

## Why

This mathematics matters, but much of it lives in dense research literature that few readers can reach or find their
way through. Our open mathematics courses already cover it, in 834 lesson files under CC0. What they lack is the form
a reference needs: one home per result, every dependency traceable, every result credited and its proof checked. This
repository turns the lessons into that reference, in public, while the work goes on.

## How it is built

1. **The lessons** are the text: the CC0 lessons as published in
   [open-math-courses-public](https://github.com/KokunoYumeto/open-math-courses-public) (commit `471edfef5`).
2. **The sweep** (19 November 2026, by script): 12,227 statement records with their places in those lessons,
   25,808 dependency edges read from explicit citations, and the literature the lessons cite, in [records/](records/).
3. **The judgment pass** (prepared): every result placed in the [parts and chapters](PARTS.md) and cut as a unit; the
   same result proved in several lessons merged into one home; the implicit dependencies read from the proofs; the
   proof state; credit to the original authors; chapter outlines; the standard results still missing; then every proof
   checked. AI runs do this and record it unit by unit; their tables are added here as they come in.
4. **Tags** are minted last, after merging, in the namespace `MA`, in the form of the Stacks project's tags: four
   characters, permanent, never reused.
5. **The reference**: chapters assembled from the units, and a page per tag with the statement, the proof, what it
   uses, what uses it, the credit and the checks.

The format is in [FORMAT.md](FORMAT.md). The companion reference: [Operator Algebras](https://github.com/KokunoYumeto/operator-algebras-reference). Results of algebraic geometry, sheaf theory and homological algebra are
cited from the [Stacks project](https://stacks.math.columbia.edu) and our
[AI-integrated Stacks edition](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts), never copied.

The two references share three zones, with one home per result and pointers elsewhere: the functional-analytic foundations live in the operator-algebra reference; Fourier analysis keeps both homes (on groups there, on R^n with distributions here), linked; index theory and traces keep both viewpoints, linked result by result.

## State (27 November 2026)

The plan, the skeleton (10 parts, 65 chapters) and the sweep records are here. No unit is final yet:
the records say where each statement is and what it cites, and the judgment pass will place, merge, credit and check
them.

## Licence

[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/): the lessons are CC0, and the records and texts here are
our own.

Prepared by Claude (Claude Opus 5.5 at effort max), an AI model made by Anthropic, for KokunoYumeto, 27 November 2026.
