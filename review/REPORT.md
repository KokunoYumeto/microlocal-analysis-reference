# MA reference — work in progress

Generated 2026-11-29T05:17:13.220558+01:00. Run MA-20261129-03; continued from MA-20261127-01. Every reviewed item remains proposed.

## Scope and meaning of the counts

The current editorial pass is Part 1. Later-part units were encountered as necessary inputs or alternate proofs and do not mean that those parts have been completed. A reviewed unit means its statement and displayed proof were read and the recorded local decisions made. It does not mean the user’s full derive-before-reading proof check, recursive dependency verification, global duplicate search or original-priority research has been completed.

UNITS contains only reviewed decisions. RECORD_STATUS accounts for every one of the 12,227 swept records and exposes every unreviewed record. This interim choice avoids making unsupported decisions; it does not satisfy the final all-records-in-UNITS acceptance condition. GAPS has only confirmed absence findings; an empty table does not certify coverage.

| Measure | Count |
|---|---:|
| OA_provider_pointers | 37 |
| chapters_gap_certified | 0 |
| check_events | 8383 |
| confirmed_gap_rows | 0 |
| duplicate_pointers_internal | 823 |
| full_check_standard_satisfied | 0 |
| input_edges_adjudicated | 6097 |
| input_edges_pending | 19711 |
| newly_identified_units | 4464 |
| references_pending | 1766 |
| references_resolved | 484 |
| reviewed_edges | 29864 |
| reviewed_original_records | 3644 |
| reviewed_units | 8108 |
| structural_errors | 0 |
| unreviewed_original_records | 8583 |
| validation_warnings | 0 |

## Units by kind

| Kind | Count |
|---|---:|
| construction | 86 |
| corollary | 263 |
| definition | 123 |
| example | 347 |
| exercise | 1439 |
| lemma | 4413 |
| other | 355 |
| proposition | 195 |
| remark | 49 |
| theorem | 838 |

## Units by chapter

| Chapter | Reviewed units |
|---|---:|
| MA.1.01 | 176 |
| MA.1.02 | 187 |
| MA.1.03 | 381 |
| MA.1.04 | 396 |
| MA.1.05 | 190 |
| MA.1.06 | 86 |
| MA.1.07 | 204 |
| MA.1.08 | 327 |
| MA.1.09 | 202 |
| MA.1.10 | 67 |
| MA.10.01 | 183 |
| MA.10.02 | 149 |
| MA.10.03 | 280 |
| MA.10.04 | 1057 |
| MA.10.05 | 390 |
| MA.2.01 | 139 |
| MA.2.02 | 481 |
| MA.2.03 | 249 |
| MA.2.04 | 185 |
| MA.2.05 | 120 |
| MA.2.06 | 85 |
| MA.2.07 | 278 |
| MA.2.08 | 16 |
| MA.3.01 | 238 |
| MA.3.02 | 376 |
| MA.3.03 | 98 |
| MA.3.04 | 225 |
| MA.3.05 | 205 |
| MA.3.06 | 66 |
| MA.4.01 | 56 |
| MA.4.02 | 47 |
| MA.4.03 | 36 |
| MA.4.04 | 91 |
| MA.4.05 | 0 |
| MA.4.06 | 106 |
| MA.4.07 | 148 |
| MA.4.08 | 83 |
| MA.5.01 | 12 |
| MA.5.02 | 14 |
| MA.5.03 | 44 |
| MA.5.04 | 0 |
| MA.5.05 | 0 |
| MA.5.06 | 0 |
| MA.5.07 | 0 |
| MA.5.08 | 2 |
| MA.6.01 | 242 |
| MA.6.02 | 26 |
| MA.6.03 | 0 |
| MA.6.04 | 38 |
| MA.6.05 | 3 |
| MA.6.06 | 48 |
| MA.7.01 | 0 |
| MA.7.02 | 0 |
| MA.7.03 | 0 |
| MA.7.04 | 0 |
| MA.7.05 | 74 |
| MA.8.01 | 2 |
| MA.8.02 | 0 |
| MA.8.03 | 0 |
| MA.8.04 | 0 |
| MA.8.05 | 0 |
| MA.8.06 | 0 |
| MA.9.01 | 0 |
| MA.9.02 | 0 |
| MA.9.03 | 0 |

## Edges by evidence

| Evidence | Count |
|---|---:|
| actual-complete-proof-and-standing-assumptions | 288 |
| display-tag | 104 |
| explicit-id | 48 |
| link-anchor | 6 |
| link-label | 83 |
| model | 28415 |
| relative-label | 18 |
| same-file-label | 901 |
| title-label | 1 |

## Original-credit fields by basis

| Basis | Count |
|---|---:|
| lesson | 26 |
| literature | 164 |
| original credit unresolved | 7918 |

A nonempty credit field may still have a restricted historical scope. Read its role and the unit’s credit_status or review flags. Exposition authors and comparison sources are separated under expository_credit or expository_source and do not count as original attribution. Exact original attribution remains an open gate wherever the supplied evidence does not settle it.


## Printed-proof states

| State | Count |
|---|---:|
| complete | 7855 |
| conditional | 3 |
| later-in-text | 18 |
| not applicable | 2 |
| not-applicable | 187 |
| provider-elsewhere | 38 |
| statement-only | 5 |

Here complete describes the argument printed in the source relative to its named inputs. It is not a certificate that the requested full independent dependency audit has occurred. Refutations and refinements are retained in the unit correction fields and check events.


## Check events by actual type

| Type | Events |
|---|---:|
| carried as background without fault found | 300 |
| computation or formal certificate | 37 |
| refuted, with the refined statement's id | 6 |
| targeted proof check | 7886 |
| used and rechecked in this run | 154 |

## References still unresolved, by original resolver reason

| Original reason | Pending records |
|---|---:|
| anchor-is-a-section-without-record | 38 |
| anchor-not-found | 5 |
| label-not-found-in-target | 38 |
| result-id-not-found | 88 |
| same-file-label-not-found-in-target | 742 |
| same-file-section-not-found | 488 |
| section-not-found | 13 |
| section-without-record | 19 |
| tag-outside-records | 252 |
| target-file-skipped: bundled copy of the HA-LCA course (ha_lca_provider); outside | 1 |
| target-not-found | 29 |
| target-outside-MA-scope | 44 |
| unit-id-not-found | 9 |

REFERENCE_STATUS gives the current state, source line, reason and reviewed replacement for each of the 2,250 original unresolved references. A pending row means manual adjudication is still required, not that every resolution approach has already failed. EDGE_ACCOUNTING records a disposition for every sweep/resolver edge; unreviewed edges have not been silently accepted.


## Corrections and cross-source decisions

- All eleven missing public anchors were recovered by reading the public headings and mathematical text. Locator recovery is recorded separately from proof review.

- The older proper-convolution associativity statement is false when a support envelope is empty. Its zero-factor counterexample and the newer theorem’s nonempty-envelope refinement are recorded without treating the two statements as identical.

- The older Euclidean mollifier estimate omitted a square-root-of-dimension factor. A two-dimensional Dirac/affine-function counterexample refutes that estimate; the corrected coordinate-norm bound, and the newer Euclidean bound, are recorded. The convergence theorem survives this repair.

- Section-number resolutions in the kernel lesson were redirected to the actual Fourier reconstruction argument. Other reviewers record additional incorrect bindings, context-only citations and inapplicable-theorem mentions.

- The bounded-family criterion for test functions has its reviewed home in order-positivity-and-limits#22; the kernel occurrences point to it after both arguments were compared.

- The norm Hahn–Banach and complete-metric Baire statements point to verified OA providers. More general or differently scoped statements are linked by generalizes rather than silently merged.


## Coverage and gaps

Every one of the 65 chapter codes is retained. Chapter introductions describe the mathematical scope; editorial_state and coverage_certified prevent a planned outline from masquerading as completed coverage. GAP_REVIEW records an open coverage gate for every chapter. No global absence claim is made from keyword placement or an empty reviewed section.


## Reproducibility and resumption

Use the source tree at the top level of the attached MA_REFERENCE_continuation_from_cp03.zip. Programs are under programs/ and agents/. logs/COMMANDS.jsonl records exact argument vectors, working directories, exit codes and captured output paths for logged runs. Earlier agent commands and outputs also appear in their notes and build-output files. SOURCE_MANIFEST and SOURCES contain hashes and source locators; source files and paper extracts are excluded from the deliverable ZIP.

Next: continue the Part 1 source queue; finish chapter coverage and original-credit decisions; reconcile cross-file duplicate candidates; then conduct the prescribed proof pass with the completed dependency graph. VALIDATION lists structural defects separately from open mathematical gates. No part is yet declared finished.

## Checkpoint13 continuation context

8,108 proposed units, comprising3,644 original records and4,464 recovered units;8,583 original records remain pending. Reviewed edges29,864; adjudicated input bindings6,097, pending19,711. References resolved484, pending1,766. Internal duplicate pointers823; OA pointers37; check events8,383. Source-read states:{"not-reported-read": 535, "full-source-read": 234, "partial-or-comparison-read": 65}.

Every row remains proposed. Graph acyclicity, symbolic component computations and source reading are reported separately from the required recursive proof standard. RESUME.md preserves exact ownership, scope corrections, source hashes, remaining gates and timing.
