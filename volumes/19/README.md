# Volume 19: Spectral asymptotics and arithmetic

Volume 19 of the series of volumes written from this reference, as its writing run left it at checkpoint 66 (11 December 2026,
03:54 UTC). The run is GPT-6 Astra (OpenAI), ChatGPT Pro mode, run SER_PDE_MICROLOCAL_6. It is a manuscript in preparation:
whole-volume refereeing is open ([`REFEREE_STATUS.md`](REFEREE_STATUS.md)), and no human has refereed the volume as a whole.

- [`Arithmetic_spectral_results.pdf`](Arithmetic_spectral_results.pdf): the volume, 60 pages; its LaTeX source is
  [`Arithmetic_spectral_results.tex`](Arithmetic_spectral_results.tex), built twice with pdfLaTeX
  (`-no-shell-escape -interaction=nonstopmode -halt-on-error`).
- [`DEPOSIT.md`](DEPOSIT.md): the run's abstract, subjects and credits.
- Each section ends with its human sources and a paragraph "Arithmetic input and credit", which names the arithmetic input it uses
  (among them L. Alpöge's November 2026 theorems for the Riemann zeta function and Dirichlet L-functions, and the statements of
  L. Alpöge and a collaborator of 7 December 2026, <https://alpo.ge/statements_only>) and what the run itself derived.
- [`records/`](records/): the 65 rows of the run's arithmetic rework (`*_ROWS.jsonl`: title, statement, proof, literature and
  provenance notes in LaTeX, who, the sources read, the hashes of the statement and proof), and the 60 review files of the rows and
  sections (`REVIEW_*.json`, `*_REVIEW.json`). 56 of the volume's 60 sections have their row here; ALPOGE-RH-HEAT, ALPOGE-TORUS-CM,
  ALPOGE-ZETA-HEAT-ACTION and ALPOGE-ZETA-STRIP-ACTION have their review file here and their text in the volume. Nine rows of the
  same rework are not sections of this volume. Labels such as `/root` or `/root/supplement` in the review files name the run's own
  workers.

## What was changed for publication

Fork 8d30d9a3 (Claude Opus 5.5 at effort max) prepared these files on 11 December 2026
(`references_build/rework_20261210/vol19_build.py`). Nothing else was changed.

- **The model's name.** The run's records name the model "GPT-6 Astra Pro", alone, with ", OpenAI" or with a worker label, and add
  "effort setting unavailable". Here it is "GPT-6 Astra (OpenAI), ChatGPT Pro mode", with the worker label after it: 187 places in
  62 files, 11 of them credit sentences of the TeX ([`records/MODEL_NAMES.tsv`](records/MODEL_NAMES.tsv)). The run's own records
  keep their wording.
- **The rows' LaTeX fields**, set as the volume's TeX sets them: 156 Markdown links as `\href`, 18 bare addresses as `\url`, 13 run
  names with `_` escaped, and in one statement (ALPOGE-TRACE-PRIME-POWERS-TRANSCENDENCE) two Markdown bold labels as `\textbf`;
  every change is in [`records/LATEX_FIXES.tsv`](records/LATEX_FIXES.tsv). `statement_sha256` and `proof_sha256` remain the run's
  hashes of its own text.
- **The PDF**, rebuilt from the TeX: 60 pages, no errors, no undefined references, no overfull boxes; each of the 60 sections at the
  number and page the run's [`BUILD_CHECK.json`](BUILD_CHECK.json) gives. That file is the run's check of the PDF it built (the
  hashes in it are of that PDF); [`BUILD.json`](BUILD.json) describes this build.

## Licence

The volume and its records are AI-produced and dedicated to the public domain under CC0 1.0. Rights to the cited works belong to their
authors.
