# MA reference — work in progress

Generated 2026-11-28T09:16:37.327563+01:00. Run MA-20261128-02; continued from MA-20261127-01. Every reviewed item remains proposed.

## Scope and meaning of the counts

The current editorial pass is Part 1. Later-part units were encountered as necessary inputs or alternate proofs and do not mean that those parts have been completed. A reviewed unit means its statement and displayed proof were read and the recorded local decisions made. It does not mean the user’s full derive-before-reading proof check, recursive dependency verification, global duplicate search or original-priority research has been completed.

UNITS contains only reviewed decisions. RECORD_STATUS accounts for every one of the 12,227 swept records and exposes every unreviewed record. This interim choice avoids making unsupported decisions; it does not satisfy the final all-records-in-UNITS acceptance condition. GAPS has only confirmed absence findings; an empty table does not certify coverage.

| Measure | Count |
|---|---:|
| OA_provider_pointers | 37 |
| chapters_gap_certified | 0 |
| check_events | 6957 |
| confirmed_gap_rows | 0 |
| duplicate_pointers_internal | 748 |
| full_check_standard_satisfied | 0 |
| input_edges_adjudicated | 5535 |
| input_edges_pending | 20273 |
| newly_identified_units | 3535 |
| references_pending | 1945 |
| references_resolved | 305 |
| reviewed_edges | 25759 |
| reviewed_original_records | 3242 |
| reviewed_units | 6777 |
| structural_errors | 0 |
| unreviewed_original_records | 8985 |
| validation_warnings | 0 |

## Units by kind

| Kind | Count |
|---|---:|
| construction | 83 |
| corollary | 248 |
| definition | 110 |
| example | 267 |
| exercise | 1341 |
| lemma | 3473 |
| other | 313 |
| proposition | 186 |
| remark | 29 |
| theorem | 727 |

## Units by chapter

| Chapter | Reviewed units |
|---|---:|
| MA.1.01 | 156 |
| MA.1.02 | 177 |
| MA.1.03 | 347 |
| MA.1.04 | 320 |
| MA.1.05 | 170 |
| MA.1.06 | 82 |
| MA.1.07 | 204 |
| MA.1.08 | 312 |
| MA.1.09 | 171 |
| MA.1.10 | 47 |
| MA.10.01 | 117 |
| MA.10.02 | 129 |
| MA.10.03 | 126 |
| MA.10.04 | 835 |
| MA.10.05 | 287 |
| MA.2.01 | 103 |
| MA.2.02 | 443 |
| MA.2.03 | 227 |
| MA.2.04 | 185 |
| MA.2.05 | 73 |
| MA.2.06 | 85 |
| MA.2.07 | 106 |
| MA.2.08 | 7 |
| MA.3.01 | 236 |
| MA.3.02 | 376 |
| MA.3.03 | 98 |
| MA.3.04 | 178 |
| MA.3.05 | 205 |
| MA.3.06 | 66 |
| MA.4.01 | 45 |
| MA.4.02 | 14 |
| MA.4.03 | 36 |
| MA.4.04 | 91 |
| MA.4.05 | 0 |
| MA.4.06 | 106 |
| MA.4.07 | 138 |
| MA.4.08 | 36 |
| MA.5.01 | 12 |
| MA.5.02 | 0 |
| MA.5.03 | 19 |
| MA.5.04 | 0 |
| MA.5.05 | 0 |
| MA.5.06 | 0 |
| MA.5.07 | 0 |
| MA.5.08 | 2 |
| MA.6.01 | 219 |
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
| display-tag | 91 |
| explicit-id | 48 |
| link-anchor | 5 |
| link-label | 75 |
| model | 24377 |
| relative-label | 18 |
| same-file-label | 856 |
| title-label | 1 |

## Original-credit fields by basis

| Basis | Count |
|---|---:|
| lesson | 26 |
| literature | 151 |
| original credit unresolved | 6600 |

A nonempty credit field may still have a restricted historical scope. Read its role and the unit’s credit_status or review flags. Exposition authors and comparison sources are separated under expository_credit or expository_source and do not count as original attribution. Exact original attribution remains an open gate wherever the supplied evidence does not settle it.


## Printed-proof states

| State | Count |
|---|---:|
| complete | 6572 |
| conditional | 3 |
| later-in-text | 18 |
| not-applicable | 141 |
| provider-elsewhere | 38 |
| statement-only | 5 |

Here complete describes the argument printed in the source relative to its named inputs. It is not a certificate that the requested full independent dependency audit has occurred. Refutations and refinements are retained in the unit correction fields and check events.


## Check events by actual type

| Type | Events |
|---|---:|
| carried as background without fault found | 244 |
| computation or formal certificate | 13 |
| refuted, with the refined statement's id | 6 |
| targeted proof check | 6564 |
| used and rechecked in this run | 130 |

## References still unresolved, by original resolver reason

| Original reason | Pending records |
|---|---:|
| anchor-is-a-section-without-record | 38 |
| anchor-not-found | 9 |
| label-not-found-in-target | 38 |
| result-id-not-found | 88 |
| same-file-label-not-found-in-target | 882 |
| same-file-section-not-found | 523 |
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

## Checkpoint11 continuation context

6,777 proposed units = 3,242 original swept rows + 3,535 recovered results; 8,985 original rows still pending. Edges: 25,759; input bindings adjudicated: 5,535; pending: 20,273. Original unresolved references resolved: 305; pending: 1,945. Internal duplicate pointers: 748; OA pointers: 37; events: 6,957. Source-reading states: {"not-reported-read": 552, "full-source-read": 211, "partial-or-comparison-read": 71}.

Last formal review3 at2026-11-28T07:22:48.184170+00:00: 376 existing-row transitions, 599 new rows excluded, no-movement streak0. Next review is not before2026-11-28T08:22:48.184170+00:00.

All states remain proposed. Exact original-paper scope and incomplete provider chains remain open in the issue and frontier tables. The support and point-continuation chains are now fully serialized with all solutions; selected foundations are not represented as complete source readings. See RESUME and the current source/status audits for exact scope.
