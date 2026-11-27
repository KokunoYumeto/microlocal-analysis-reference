# MA first sweep, Phase B: the full sweep

This is Claude Opus 5.5 at effort max (sub-agent a3622785c653cdcd8). I ran the sweep on 19 Nov 2026 under
`briefs/BRIEF_SWEEP_MA.md`, `scheme/SCHEME.md` version 0.3, and the decisions of Claude Opus 5.5 at effort high
(a523b8002b542fe83) on the sample.

The repository is the local clone of `open-math-courses` at main `75b426e3`, read only. Nothing in any course was
changed.

**Every course in scope is finished:** AN-01, AN-02, AN-03 with its four selected editions, AN-04, AN-05 and AN-06.
`ma/validate_output.txt` shows 0 errors.

## Outputs and tools

- **Outputs**, in `ma/`:
  - `statements.jsonl`, `edges.jsonl`, `lesson_placement.jsonl`, `unresolved.jsonl`;
  - `statement_placement.jsonl` (72 individual placements);
  - `edges_trace.jsonl` (each edge with its raw text and line);
  - `skipped_files.jsonl`;
  - `extract_stats.json`.
- **Tools**, in `ma/tools/`:
  - `extract_ma.py`;
  - `place_ma.py`;
  - `validate.py`;
  - `FROZEN.sha256`: `extract_ma.py` is frozen at `5b39a946…f260d1`. The statement rules, and therefore the keys,
    are fixed from here.
- **Skeleton.** `scheme/skeleton_MA.json` is now version 0.2, with a `changes` key; v0.1 is backed up as
  `ma/skeleton_MA_v0.1_backup.json`. It adds:
  - MA.1.10 (distributions on manifolds);
  - MA.2.07 (plurisubharmonic weights and L² extension);
  - MA.2.08 (maximal functions, Carleson measures, paraproducts and commutators);
  - Part 10, "Analytic preliminaries", with chapters MA.10.01 to MA.10.05.

  No code was renumbered.
- **The sample folder.** `ma/sample/` was regenerated with the frozen extractor. The 319 keys did not change;
  `local_ids` now carry display tags, and the edges carry the new evidence values. 0 errors.

## 1. Statements: 13,640 records from 1,013 swept files

The files are 540 lessons and 473 supports.

| Course | Lessons | Supports | Total |
|---|---|---|---|
| AN-01 | 2,286 | 145 | 2,431 |
| AN-02 (constant-coefficient-equations-and-solvability) | 3,076 | 793 | 3,869 |
| AN-03 (elliptic-operators-and-boundary-problems) | 1,289 | 139 | 1,428 |
| elliptic-boundary-reduction | 84 | 0 | 84 |
| bott-and-weyl-traces | 0 | 35 | 35 |
| matrix-extension | 7 | 83 | 90 |
| index-theory-of-elliptic-operators | 12 | 37 | 49 |
| AN-04 | 92 | 3,544 | 3,636 |
| AN-05 | 840 | 191 | 1,031 |
| AN-06 | 702 | 285 | 987 |

- **Kinds:** other 5,380, exercise 4,452, theorem 1,501, lemma 1,016, example 547, proposition 369, corollary 333,
  definition 32, remark 10.
- **Granularity:** 9,986 block records and 3,654 section records.
- **Proofs** (`has_proof_basis`): label 7,360, prose 3,830, none 2,450.
- **`also_in`:** 903 records.

**Chapters.** Every statement inherits its lesson's main chapter, except the 72 placed individually.

| Part | Counts per chapter |
|---|---|
| 1 | 1.01 396, 1.02 119, 1.03 183, 1.04 598, 1.05 510, 1.06 100, 1.07 54, 1.08 291, 1.09 68, 1.10 245 |
| 2 | 2.01 155, 2.02 153, 2.03 126, 2.04 307, 2.05 160, 2.06 431, 2.07 158, 2.08 183 |
| 3 | 3.01 329, 3.02 19, 3.03 103, 3.04 414, 3.05 95, 3.06 90 |
| 4 | 4.01 305, 4.02 128, 4.03 39, 4.04 343, 4.05 5, 4.06 57, 4.07 839, 4.08 64 |
| 5 | 5.01 808, 5.02 19, 5.03 1,134, 5.04 136, 5.05 441, 5.06 172, 5.07 94, 5.08 302 |
| 6 | 6.01 335, 6.03 38, 6.04 485, 6.05 69, 6.06 22 |
| 7 | 7.01 17, 7.02 302, 7.03 29, 7.05 288 |
| 8 | 8.01 221, 8.02 67, 8.03 56, 8.04 77, 8.05 123, 8.06 47 |
| 9 | 9.03 24 |
| 10 | 10.01 350, 10.02 165, 10.03 304, 10.04 259, 10.05 189 |

**Chapters with no statements:** MA.6.02 (Lagrangian distributions), MA.7.04 (local and semiglobal solvability),
MA.9.01 and MA.9.02. The two Part 9 chapters are pointers only, so they are expected to be empty. The other two are
most likely an effect of the keyword placement (section 3): their material sits under MA.6.04 and MA.4.07.

## 2. Edges: 24,825

24,825 edges remain after de-duplication, from 30,978 found.
- **By relation:** 20,520 uses and 4,305 uses-unit.
- **Where they start:** 10,330 start at lesson-level text (`from: unit:`).
- **Special targets:** 283 edges go to `ext:` and 28 to `stacks:`.
- **Across courses:** 559 statement-level edges cross a course boundary.

| Evidence | Resolved | Unresolved |
|---|---|---|
| same-file-label | 10,328 | — |
| link-label | 6,142 | 554 |
| link-only | 3,150 | 163 |
| display-tag | 1,674 | — |
| link-anchor | 1,094 | — |
| explicit-id | 973 | 139 |
| bib-cite (to `ext:`) | 283 | — |
| title-label | 116 | 30 |
| title-only (uses-unit) | 90 | — |
| relative-label | 48 | 3 |
| stacks-tag | 28 | — |
| bib-key-label | 10 | — |

**AN-04's old numbering (U001–U063).** The old numbers are bound through AN-04's own record:
`repair-status.json` maps `programme_ids` to `source` (185 ids, each naming exactly one existing file, none
ambiguous). The crosswalk files take those ids as their `lesson_id`. 218 references are resolved this way, and 0
remain with reason `old-numbering`.

**Dropped and skipped, as decided:**
- 227 credit links (notices, rights, title pages, history files) are dropped and counted.
- Literature in sources and provenance sections gives no edge: 2,250 lesson-level lines and 23 provenance sentences
  inside records were skipped.
- 140 absolute links into this repository (GitHub blob URLs and the published site) were mapped back to repository
  paths, not to `ext:`.

## 3. Placement

All 1,013 units are placed (`lesson_placement.jsonl`, status `proposed`).
- **The ten sample lessons** keep my manual placements, with two moves:
  - L145 to [MA.2.07, MA.2.03];
  - L061 to [MA.2.08, MA.5.02].
- **The rest** are placed by `place_ma.py`. Its keyword rules over titles and level-2/3 headings are my judgement
  written as a script, with three adjustments:
  - a prior for the course's home parts;
  - Part 10 for the bundled bridges and providers;
  - a course default where no rule fires (145 units).
- **Several chapters.** 273 units are placed under more than one chapter (152 of them lessons). The secondary
  chapters are those scoring at least half the main one.
- **Individual statement placements: 72.** These are the 45 from the sample, plus 27 for chapters that are new in
  v0.2:
  - AN-01 U037 Lemma 6.1 to Theorem 8.2 go to MA.1.10;
  - AN-03 U012 §16 goes to MA.1.10;
  - AN-03 U012 §17 goes to MA.10.04.
- **Quality.** A spot check of 14 lessons found about one in five keyword placements wrong. One example: "Gluing
  holomorphic sides" was first placed in MA.5.08; a later rule fix aims it at MA.3.03, and I did not recheck it.
  Placement is only proposed: a review by chapter, reading titles and headings, should come before minting.

## 4. Unresolved references

`unresolved.jsonl` holds 5,133 entries. In the list below, an asterisk means a note without an edge: either a
lesson-level edge was written, or no edge at all.
- same-file label not found*: 1,720 (mostly references into a support named only in words, such as "the supplied
  finite algebra, §§10.1 and 10.5");
- same-file section not found*: 874;
- tag outside records*: 426 (a lesson-level edge is written);
- section not found: 421;
- section anchor without a record*: 390 (a lesson-level edge is written);
- same-file section without a record*: 309;
- same-file ambiguous label*: 234;
- anchor not found*: 188;
- label not found in target: 151;
- section without a record: 137 (candidates listed);
- AN-03 result id not found: 99;
- target outside MA scope: 83;
- target not found: 79 (broken links);
- target skipped, bundled HA-LCA: 12;
- unit id not found: 9;
- ambiguous label: 1.

## 5. The most-used statements by in-degree

All ten are AN-01 records, and seven of them are the supplied foundations (MA.10 and MA.2.01).
- 101: `AN-01/metric-foundation-bridges#1` (§12, real numbers and finite-dimensional topology);
- 76: `AN-01/banach-foundation-bridges#2` (§15.1, product integration);
- 74: `AN-01/banach-foundation-bridges#1` (§15.0, constructing the measure);
- 70: `AN-01/banach-foundation-bridges#7` (§16, general measurable functions);
- 66: `AN-01/schwartz-fourier-foundations-U017#3` (F3, Gaussian mass and its Fourier transform);
- 63: `AN-01/convolution-as-addition-of-supports#1` (B0, localization and extended pairings);
- 59: `AN-01/schwartz-fourier-foundations-U017#2` (F2);
- 58: `AN-01/schwartz-fourier-foundations-U017#4` (F4);
- 57: `AN-01/schwartz-fourier-foundations-U017#1` (F1);
- 54: `AN-01/schwartz-fourier-foundations-U017#5` (F5).

## 6. Implicit dependencies (left for the statement-level pass)

They show in phrases like "the supplied … prerequisite" or "the programme's … lesson" without a link. They are most
frequent in:
- AN-01 lessons (273 phrases);
- AN-04 reconstructions (283);
- AN-02 lessons (126);
- AN-06 (130).

They are less frequent in AN-03 (103) and AN-05 (55).

Lesson-level text is also where the explicit "Sources and exact proof dependencies" lists sit (42 % of edges start
at `unit:`). A later pass could bind those lists to the statements they serve.

## 7. Files skipped

- 267 administrative files;
- 73 identical copies, recorded once with `also_in`;
- 37 files of the bundled HA-LCA copy (`AN-01/prerequisites/HA-LCA-724d1a8/`; the OA sweep covers HA-LCA);
- 4 AN-05 reader-side copies that differ from the sources.

For those four, the sources under top-level `courses/AN-05/` are current. Hashes are given as copy, then source:

| File | `docs/courses/AN-05/references/` | `courses/AN-05/references/` |
|---|---|---|
| AN03-REFERENCE-LICENSE.md | f801c95a465eaa286af4d200cc7212ad2c2004c598e00629d8db9261b0b784e3 | 6b724f9ebeff9706032db63779316d0a79b7a58c07c5b0435afa3ad88e2ea6c5 |
| corank-geometry-and-sufficient-continuity.md | 12227111e087572689586edea8909c58a7bb5409163c12af627dd387da9ee91c | 56df76ccd50c2ab2d2ed7312b834933d5da7ce187f4afbde9402ca4876ad9a29 |
| graph-operators-continuity-and-egorov.md | fc361cd9b9acccf17b72d7a0094bba62c7bc9fce35f9781638de02f806b37ba3 | 1e6e2083cd8329c6e4f3c2b50077ef6cf04905dc545397c77712df8d0794dd87 |
| local-elliptic-coefficients.md | e35492004870ad19140c6b870126a661f6c10e734f2e85c18d527c8534119738 | 11ccd654c566e8d26fd755c69e758d6be4384e385dd4221e29f2d9d5d30b2d4d |

## 8. Open points for deduplication and minting

1. **The selected editions differ from AN-03** in most files. Their records are separate and are duplicates for
   step 4. `duplicate_of` stays null.
2. **Part 10 overlaps OA Part 1.** This is settled at deduplication, as decided.
3. **AN-04 roles.** `repair-status.json` calls 67 reconstruction files lessons. They are kept as supports, as the
   brief says.
4. **Short unit ids are read in the host course.** Copies of AN-03 bridges inside AN-01 and AN-02 can misread such
   ids. 99 AN-03 result ids and 9 unit ids remain unresolved.
