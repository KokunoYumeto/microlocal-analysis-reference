# MA reference — work in progress

Generated 2026-11-30T01:39:32.775770+01:00. Run MA-20261129-03; continued from MA-20261127-01. Every reviewed item remains proposed.

## Scope and meaning of the counts

The current editorial pass is Part 1. Later-part units were encountered as necessary inputs or alternate proofs and do not mean that those parts have been completed. A reviewed unit means its statement and displayed proof were read and the recorded local decisions made. It does not mean the user’s full derive-before-reading proof check, recursive dependency verification, global duplicate search or original-priority research has been completed.

UNITS contains only reviewed decisions. RECORD_STATUS accounts for every one of the 12,227 swept records and exposes every unreviewed record. This interim choice avoids making unsupported decisions; it does not satisfy the final all-records-in-UNITS acceptance condition. GAPS has only confirmed absence findings; an empty table does not certify coverage.

| Measure | Count |
|---|---:|
| OA_provider_pointers | 50 |
| chapters_gap_certified | 0 |
| check_events | 20286 |
| confirmed_gap_rows | 0 |
| duplicate_pointers_internal | 1462 |
| full_check_standard_satisfied | 0 |
| input_edges_adjudicated | 8767 |
| input_edges_pending | 17041 |
| newly_identified_units | 12111 |
| references_pending | 1551 |
| references_resolved | 699 |
| reviewed_edges | 61932 |
| reviewed_original_records | 5807 |
| reviewed_units | 17918 |
| structural_errors | 0 |
| unreviewed_original_records | 6420 |
| validation_warnings | 0 |

## Units by kind

| Kind | Count |
|---|---:|
| calculation | 2 |
| construction | 166 |
| corollary | 360 |
| counterexample | 17 |
| definition | 367 |
| example | 733 |
| exercise | 1936 |
| lemma | 10790 |
| other | 702 |
| problem | 6 |
| proposition | 321 |
| remark | 165 |
| solution | 9 |
| theorem | 2344 |

## Units by chapter

| Chapter | Reviewed units |
|---|---:|
| MA.1.01 | 227 |
| MA.1.02 | 223 |
| MA.1.03 | 446 |
| MA.1.04 | 673 |
| MA.1.05 | 354 |
| MA.1.06 | 114 |
| MA.1.07 | 236 |
| MA.1.08 | 492 |
| MA.1.09 | 295 |
| MA.1.10 | 443 |
| MA.10.01 | 462 |
| MA.10.02 | 284 |
| MA.10.03 | 528 |
| MA.10.04 | 1701 |
| MA.10.05 | 616 |
| MA.2.01 | 199 |
| MA.2.02 | 556 |
| MA.2.03 | 409 |
| MA.2.04 | 247 |
| MA.2.05 | 576 |
| MA.2.06 | 121 |
| MA.2.07 | 367 |
| MA.2.08 | 17 |
| MA.3.01 | 326 |
| MA.3.02 | 377 |
| MA.3.03 | 98 |
| MA.3.04 | 259 |
| MA.3.05 | 205 |
| MA.3.06 | 74 |
| MA.4.01 | 66 |
| MA.4.02 | 233 |
| MA.4.03 | 78 |
| MA.4.04 | 152 |
| MA.4.05 | 0 |
| MA.4.06 | 111 |
| MA.4.07 | 219 |
| MA.4.08 | 83 |
| MA.5.01 | 796 |
| MA.5.02 | 219 |
| MA.5.03 | 163 |
| MA.5.04 | 1263 |
| MA.5.05 | 311 |
| MA.5.06 | 0 |
| MA.5.07 | 0 |
| MA.5.08 | 65 |
| MA.6.01 | 607 |
| MA.6.02 | 410 |
| MA.6.03 | 61 |
| MA.6.04 | 170 |
| MA.6.05 | 21 |
| MA.6.06 | 1549 |
| MA.7.01 | 0 |
| MA.7.02 | 11 |
| MA.7.03 | 0 |
| MA.7.04 | 20 |
| MA.7.05 | 201 |
| MA.8.01 | 174 |
| MA.8.02 | 6 |
| MA.8.03 | 0 |
| MA.8.04 | 0 |
| MA.8.05 | 0 |
| MA.8.06 | 0 |
| MA.9.01 | 0 |
| MA.9.02 | 4 |
| MA.9.03 | 0 |

## Edges by evidence

| Evidence | Count |
|---|---:|
| actual-complete-proof-and-standing-assumptions | 288 |
| display-tag | 163 |
| explicit-id | 61 |
| link-anchor | 9 |
| link-label | 119 |
| model | 60009 |
| relative-label | 18 |
| same-file-label | 1264 |
| title-label | 1 |

## Original-credit fields by basis

| Basis | Count |
|---|---:|
| lesson | 55 |
| literature | 185 |
| original credit unresolved | 17678 |

A nonempty credit field may still have a restricted historical scope. Read its role and the unit’s credit_status or review flags. Exposition authors and comparison sources are separated under expository_credit or expository_source and do not count as original attribution. Exact original attribution remains an open gate wherever the supplied evidence does not settle it.


## Printed-proof states

| State | Count |
|---|---:|
| complete | 16875 |
| conditional | 258 |
| later-in-text | 18 |
| not applicable | 2 |
| not-applicable | 505 |
| partial | 1 |
| provider-elsewhere | 250 |
| statement-only | 9 |

Here complete describes the argument printed in the source relative to its named inputs. It is not a certificate that the requested full independent dependency audit has occurred. Refutations and refinements are retained in the unit correction fields and check events.


## Check events by actual type

| Type | Events |
|---|---:|
| carried as background without fault found | 626 |
| computation or formal certificate | 566 |
| independent re-proof | 128 |
| refuted, with the refined statement's id | 12 |
| targeted proof check | 18065 |
| used and rechecked in this run | 889 |

## References still unresolved, by original resolver reason

| Original reason | Pending records |
|---|---:|
| anchor-is-a-section-without-record | 38 |
| anchor-not-found | 5 |
| label-not-found-in-target | 22 |
| result-id-not-found | 88 |
| same-file-label-not-found-in-target | 614 |
| same-file-section-not-found | 433 |
| section-not-found | 13 |
| section-without-record | 19 |
| tag-outside-records | 236 |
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

Use the immutable source tree restored from the top level of the attached continuation ZIP; SESSION and RESUME identify the current attachment and continuation boundary. Programs are under programs/ and agents/. logs/COMMANDS.jsonl records exact argument vectors, working directories, exit codes and captured output paths for logged runs. Earlier agent commands and outputs also appear in their notes and build-output files. SOURCE_MANIFEST and SOURCES contain hashes and source locators; source files and paper extracts are excluded from the deliverable ZIP.

Next: continue the Part 1 source queue; finish chapter coverage and original-credit decisions; reconcile cross-file duplicate candidates; then conduct the prescribed proof pass with the completed dependency graph. VALIDATION lists structural defects separately from open mathematical gates. No part is yet declared finished.
