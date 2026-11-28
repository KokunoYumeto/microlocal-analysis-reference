# MA reference — work in progress

Generated 2026-11-28T07:48:02.347878+01:00. Run MA-20261128-02; continued from MA-20261127-01. Every reviewed item remains proposed.

## Scope and meaning of the counts

The current editorial pass is Part 1. Later-part units were encountered as necessary inputs or alternate proofs and do not mean that those parts have been completed. A reviewed unit means its statement and displayed proof were read and the recorded local decisions made. It does not mean the user’s full derive-before-reading proof check, recursive dependency verification, global duplicate search or original-priority research has been completed.

UNITS contains only reviewed decisions. RECORD_STATUS accounts for every one of the 12,227 swept records and exposes every unreviewed record. This interim choice avoids making unsupported decisions; it does not satisfy the final all-records-in-UNITS acceptance condition. GAPS has only confirmed absence findings; an empty table does not certify coverage.

| Measure | Count |
|---|---:|
| OA_provider_pointers | 34 |
| chapters_gap_certified | 0 |
| check_events | 5608 |
| confirmed_gap_rows | 0 |
| duplicate_pointers_internal | 643 |
| full_check_standard_satisfied | 0 |
| input_edges_adjudicated | 4921 |
| input_edges_pending | 20887 |
| newly_identified_units | 2744 |
| references_pending | 1979 |
| references_resolved | 271 |
| reviewed_edges | 21504 |
| reviewed_original_records | 2690 |
| reviewed_units | 5434 |
| structural_errors | 0 |
| unreviewed_original_records | 9537 |
| validation_warnings | 0 |

## Units by kind

| Kind | Count |
|---|---:|
| construction | 64 |
| corollary | 222 |
| definition | 94 |
| example | 188 |
| exercise | 1136 |
| lemma | 2664 |
| other | 277 |
| proposition | 160 |
| remark | 28 |
| theorem | 601 |

## Units by chapter

| Chapter | Reviewed units |
|---|---:|
| MA.1.01 | 143 |
| MA.1.02 | 175 |
| MA.1.03 | 329 |
| MA.1.04 | 261 |
| MA.1.05 | 167 |
| MA.1.06 | 82 |
| MA.1.07 | 204 |
| MA.1.08 | 266 |
| MA.1.09 | 160 |
| MA.1.10 | 46 |
| MA.10.01 | 105 |
| MA.10.02 | 72 |
| MA.10.03 | 99 |
| MA.10.04 | 721 |
| MA.10.05 | 222 |
| MA.2.01 | 101 |
| MA.2.02 | 414 |
| MA.2.03 | 42 |
| MA.2.04 | 185 |
| MA.2.05 | 43 |
| MA.2.06 | 85 |
| MA.2.07 | 31 |
| MA.2.08 | 7 |
| MA.3.01 | 236 |
| MA.3.02 | 343 |
| MA.3.03 | 98 |
| MA.3.04 | 178 |
| MA.3.05 | 205 |
| MA.3.06 | 42 |
| MA.4.01 | 45 |
| MA.4.02 | 13 |
| MA.4.03 | 36 |
| MA.4.04 | 39 |
| MA.4.05 | 0 |
| MA.4.06 | 7 |
| MA.4.07 | 99 |
| MA.4.08 | 11 |
| MA.5.01 | 12 |
| MA.5.02 | 0 |
| MA.5.03 | 7 |
| MA.5.04 | 0 |
| MA.5.05 | 0 |
| MA.5.06 | 0 |
| MA.5.07 | 0 |
| MA.5.08 | 2 |
| MA.6.01 | 31 |
| MA.6.02 | 17 |
| MA.6.03 | 0 |
| MA.6.04 | 0 |
| MA.6.05 | 3 |
| MA.6.06 | 48 |
| MA.7.01 | 0 |
| MA.7.02 | 0 |
| MA.7.03 | 0 |
| MA.7.04 | 0 |
| MA.7.05 | 0 |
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
| display-tag | 90 |
| explicit-id | 46 |
| link-anchor | 5 |
| link-label | 64 |
| model | 20225 |
| relative-label | 18 |
| same-file-label | 767 |
| title-label | 1 |

## Original-credit fields by basis

| Basis | Count |
|---|---:|
| lesson | 26 |
| literature | 115 |
| original credit unresolved | 5293 |

A nonempty credit field may still have a restricted historical scope. Read its role and the unit’s credit_status or review flags. Exposition authors and comparison sources are separated under expository_credit or expository_source and do not count as original attribution. Exact original attribution remains an open gate wherever the supplied evidence does not settle it.


## Printed-proof states

| State | Count |
|---|---:|
| complete | 5253 |
| conditional | 3 |
| later-in-text | 17 |
| not-applicable | 120 |
| provider-elsewhere | 36 |
| statement-only | 5 |

Here complete describes the argument printed in the source relative to its named inputs. It is not a certificate that the requested full independent dependency audit has occurred. Refutations and refinements are retained in the unit correction fields and check events.


## Check events by actual type

| Type | Events |
|---|---:|
| carried as background without fault found | 225 |
| computation or formal certificate | 9 |
| refuted, with the refined statement's id | 6 |
| targeted proof check | 5241 |
| used and rechecked in this run | 127 |

## References still unresolved, by original resolver reason

| Original reason | Pending records |
|---|---:|
| anchor-is-a-section-without-record | 41 |
| anchor-not-found | 10 |
| label-not-found-in-target | 38 |
| result-id-not-found | 88 |
| same-file-label-not-found-in-target | 908 |
| same-file-section-not-found | 527 |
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

## Checkpoint09 continuation context

5,434 proposed editorial units = 2,690 swept records + 2,744 recovered results. The original-statement queue retains 9,537 pending rows. There are 21,504 reviewed edges, 4,921 adjudicated input bindings and 20,887 pending bindings; 271 original unresolved references now have decisions, with 1,979 pending. There are 643 internal duplicate pointers, 34 OA pointers, and 5,608 check events. Source states: {"not-reported-read": 608, "full-source-read": 176, "partial-or-comparison-read": 50}.

Formal review 2, 2026-11-28T06:20:15.003406+00:00, recorded 295 status transitions of existing open rows; 514 newly discovered rows were excluded. Consecutive no-movement reviews: 0. Decision: continue-substantive-work. Next review not before 2026-11-28T07:20:15.003406+00:00.

Structural validation has zero errors and zero warnings. Every unit remains proposed. See RESUME and the dated/pending tables for exact proof, credit, duplicate and coverage gates. No whole recursive certificate or chapter-wide completion is claimed.
