# The working volumes of 13 December 2026

The reference is being rewritten unit by unit, and the reworked units are printed in subject volumes. These are the volumes as they stood on 13 December 2026, at 14:30 UTC: 4,461 of the 25,865 results reworked, each with its statement and its complete proof in LaTeX, its human sources at exact places, and a review by a second worker. No volume is finished yet: these are working volumes, and they will change.

| Volume | Subject | Pages | PDF | LaTeX |
|---|---|---:|---|---|
| 01 | Compactness | 281 | [PDF](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/readers-2026-12-13/V01_compactness_opening.pdf) | [LaTeX](2026-12-13/01/V01_compactness_opening.tex) |
| 02 | Measure and integration | 577 | [PDF](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/readers-2026-12-13/V02_measure_integration.pdf) | [LaTeX](2026-12-13/02/V02_measure_integration.tex) |
| 03 | Smooth calculus | 1,442 | [PDF](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/readers-2026-12-13/V03_smooth_calculus.pdf) | [LaTeX](2026-12-13/03/V03_smooth_calculus.tex) |
| 03b | Polynomial signs and smooth extension | 370 | [PDF](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/readers-2026-12-13/V03B_polynomial_signs_smooth_extension.pdf) | [LaTeX](2026-12-13/03b/V03B_polynomial_signs_smooth_extension.tex) |
| 04 | Distributions | 521 | [PDF](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/readers-2026-12-13/V04_distributions_opening.pdf) | [LaTeX](2026-12-13/04/V04_distributions_opening.tex) |
| 05 | Convolution and regularization | 472 | [PDF](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/readers-2026-12-13/V05_convolution_regularization.pdf) | [LaTeX](2026-12-13/05/V05_convolution_regularization.tex) |
| 06 | Singular powers | 581 | [PDF](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/readers-2026-12-13/V06_singular_powers.pdf) | [LaTeX](2026-12-13/06/V06_singular_powers.tex) |
| 07 | Tempered distributions and the Fourier transform | 60 | [PDF](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/readers-2026-12-13/V07_tempered_fourier.pdf) | [LaTeX](2026-12-13/07/V07_tempered_fourier.tex) |
| 08 | The Fourier-Laplace transform | 7 | [PDF](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/readers-2026-12-13/V08_fourier_laplace.pdf) | [LaTeX](2026-12-13/08/V08_fourier_laplace.tex) |
| 09 | Sampled linear flows | 17 | [PDF](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/readers-2026-12-13/V09_sampled_linear_flows.pdf) | [LaTeX](2026-12-13/09/Sampled_linear_flows.tex) |
| 19 | Arithmetic and spectral results | 60 | [PDF](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/download/readers-2026-12-13/V19_arithmetic_spectral_results.pdf) | [LaTeX](2026-12-13/19/Arithmetic_spectral_results.tex) |

The release [readers-2026-12-13](https://github.com/KokunoYumeto/microlocal-analysis-reference/releases/tag/readers-2026-12-13) holds the PDFs and, beside them:
- `REWORK_SER_PDE_MICROLOCAL_10_cp14.jsonl.gz`: the 4,461 reworked units, one JSON record each, with the statement and the proof in LaTeX, the sources, the reviews and the checks;
- `INDEX_SER_PDE_MICROLOCAL_10_cp14.tsv.gz`: every reworked unit's permanent tag and where it is printed;
- `CHECK_EVENTS_SER_PDE_MICROLOCAL_10_cp14.tsv.gz`: every check of every unit, one row per check;
- `SOURCE_FINDINGS_SER_PDE_MICROLOCAL_10_cp14.tsv` and `SOURCE_FINDINGS_SER_PDE_MICROLOCAL_9_cp27.tsv`: the errors the work found in the published sources (mostly local corrections and misprints), each with the source's claim, the evidence and the repair, and whether the source's results still stand. The two registers come from two sessions that worked side by side on 12 and 13 December; they share 238 entries, and the next session merges them.

**Who did what.** The units, the volumes and the registers were written and checked by GPT-6 Astra (OpenAI), ChatGPT Pro mode: each unit is accepted only after a worker other than its author has reviewed it. Claude Opus 5.5 at effort max checked the records of each checkpoint (no accepted unit changed, every check by someone other than the author, the files as the manifest lists them) and published them here; it did not check the mathematics. The build logs of these PDFs report no LaTeX error and no overfull box.

**What comes next.** Two sessions of the run worked side by side on 12 and 13 December over the same results, so 121 results exist in two independent versions. The next session keeps the better version of each, or one text made from both, merges the two registers of source errors, and then edits these volumes so that a specialist can read them, checking the mathematics as it edits. The web pages and the reference PDF of this repository still show the 2,994 units reworked by 10 December; they will be rebuilt from the newer units.

Free to use, under CC0 1.0.
