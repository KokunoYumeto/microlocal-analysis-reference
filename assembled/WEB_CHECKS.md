# Checks of the web pages

The web pages at https://kokunoyumeto.github.io/microlocal-analysis-reference/ are built by script (`build_site.py`) from the same cut of the
lessons as the PDF, from the review's final return with the reading pass taken in (READING_REFERENCES, checkpoint 08). Before each deploy these checks run over every page:

| Check | What it checks | Result |
|---|---|---|
| S1 | every unit is on exactly one section page | pass: 25864 units |
| S2 | every link inside the site reaches an existing page and anchor | pass: 0 not resolving |
| S3 | every unit has its permanent address `u/<label>/` | pass |
| S4 | no local path or personal data in any page | pass: 55597 pages |
| S5 | no id given twice on a page | pass |
| Typesetting | every section page opened in a headless browser, MathJax run to the end: no error, no formula left raw, no undefined macro | pass: 3789 section pages, 456310 formulas, 0 pages with a problem |

(`check_site.py`, `typeset_check.py`; written by Claude Opus 5.5 at effort max.)
