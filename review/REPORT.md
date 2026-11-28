# MA reference — work in progress

Generated 2026-11-28T06:18:15.387838+01:00. Run MA-20261128-02; continued from MA-20261127-01. Every reviewed item remains proposed.

## Scope and meaning of the counts

The current editorial pass is Part 1. Later-part units were encountered as necessary inputs or alternate proofs and do not mean that those parts have been completed. A reviewed unit means its statement and displayed proof were read and the recorded local decisions made. It does not mean the user’s full derive-before-reading proof check, recursive dependency verification, global duplicate search or original-priority research has been completed.

UNITS contains only reviewed decisions. RECORD_STATUS accounts for every one of the 12,227 swept records and exposes every unreviewed record. This interim choice avoids making unsupported decisions; it does not satisfy the final all-records-in-UNITS acceptance condition. GAPS has only confirmed absence findings; an empty table does not certify coverage.

| Measure | Count |
|---|---:|
| OA_provider_pointers | 36 |
| chapters_gap_certified | 0 |
| check_events | 4367 |
| confirmed_gap_rows | 0 |
| duplicate_pointers_internal | 545 |
| full_check_standard_satisfied | 0 |
| input_edges_adjudicated | 4106 |
| input_edges_pending | 21702 |
| newly_identified_units | 2005 |
| references_pending | 2108 |
| references_resolved | 142 |
| reviewed_edges | 17475 |
| reviewed_original_records | 2253 |
| reviewed_units | 4258 |
| structural_errors | 0 |
| unreviewed_original_records | 9974 |
| validation_warnings | 0 |

## Units by kind

| Kind | Count |
|---|---:|
| construction | 48 |
| corollary | 177 |
| definition | 72 |
| example | 133 |
| exercise | 993 |
| lemma | 1962 |
| other | 204 |
| proposition | 135 |
| remark | 27 |
| theorem | 507 |

## Units by chapter

| Chapter | Reviewed units |
|---|---:|
| MA.1.01 | 101 |
| MA.1.02 | 162 |
| MA.1.03 | 264 |
| MA.1.04 | 242 |
| MA.1.05 | 166 |
| MA.1.06 | 78 |
| MA.1.07 | 197 |
| MA.1.08 | 212 |
| MA.1.09 | 160 |
| MA.1.10 | 26 |
| MA.10.01 | 100 |
| MA.10.02 | 70 |
| MA.10.03 | 90 |
| MA.10.04 | 546 |
| MA.10.05 | 164 |
| MA.2.01 | 99 |
| MA.2.02 | 396 |
| MA.2.03 | 42 |
| MA.2.04 | 132 |
| MA.2.05 | 33 |
| MA.2.06 | 76 |
| MA.2.07 | 31 |
| MA.2.08 | 7 |
| MA.3.01 | 40 |
| MA.3.02 | 207 |
| MA.3.03 | 87 |
| MA.3.04 | 178 |
| MA.3.05 | 71 |
| MA.3.06 | 42 |
| MA.4.01 | 1 |
| MA.4.02 | 0 |
| MA.4.03 | 9 |
| MA.4.04 | 39 |
| MA.4.05 | 0 |
| MA.4.06 | 7 |
| MA.4.07 | 55 |
| MA.4.08 | 11 |
| MA.5.01 | 12 |
| MA.5.02 | 0 |
| MA.5.03 | 7 |
| MA.5.04 | 0 |
| MA.5.05 | 0 |
| MA.5.06 | 0 |
| MA.5.07 | 0 |
| MA.5.08 | 2 |
| MA.6.01 | 27 |
| MA.6.02 | 16 |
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
| display-tag | 83 |
| explicit-id | 45 |
| link-anchor | 5 |
| link-label | 64 |
| model | 16576 |
| relative-label | 17 |
| same-file-label | 684 |
| title-label | 1 |

## Original-credit fields by basis

| Basis | Count |
|---|---:|
| lesson | 26 |
| literature | 112 |
| original credit unresolved | 4120 |

A nonempty credit field may still have a restricted historical scope. Read its role and the unit’s credit_status or review flags. Exposition authors and comparison sources are separated under expository_credit or expository_source and do not count as original attribution. Exact original attribution remains an open gate wherever the supplied evidence does not settle it.


## Printed-proof states

| State | Count |
|---|---:|
| complete | 4108 |
| conditional | 3 |
| later-in-text | 17 |
| not-applicable | 95 |
| provider-elsewhere | 31 |
| statement-only | 4 |

Here complete describes the argument printed in the source relative to its named inputs. It is not a certificate that the requested full independent dependency audit has occurred. Refutations and refinements are retained in the unit correction fields and check events.


## Check events by actual type

| Type | Events |
|---|---:|
| carried as background without fault found | 142 |
| computation or formal certificate | 8 |
| refuted, with the refined statement's id | 5 |
| targeted proof check | 4090 |
| used and rechecked in this run | 122 |

## References still unresolved, by original resolver reason

| Original reason | Pending records |
|---|---:|
| anchor-is-a-section-without-record | 44 |
| anchor-not-found | 10 |
| label-not-found-in-target | 40 |
| result-id-not-found | 88 |
| same-file-label-not-found-in-target | 930 |
| same-file-section-not-found | 546 |
| section-not-found | 17 |
| section-without-record | 21 |
| tag-outside-records | 329 |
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

## Checkpoint07 continuation context

4,258 reviewed records = 2,253 original swept records + 2,005 recovered records; 9,974 original statements remain pending. The aggregate has 17,475 edges, 4,106 original bindings adjudicated and 21,702 pending; 142 references resolved and 2,108 pending. There are 545 internal duplicate pointers,36 OA pointers and 4,367 check events. Source states: {"not-reported-read": 648, "full-source-read": 146, "partial-or-comparison-read": 40}.

Formal review1 ran at2026-11-28T05:20:08.028029+00:00: 970 actual status transitions of already-known open rows, 1376 newly discovered rows excluded from movement, 0 consecutive no-movement reviews. Decision: continue-substantive-work. The next review is no earlier than 2026-11-28T06:20:08.028029+00:00.

All4258current units are proposed editorial records; no whole recursive proof certificate, completed chapter or certified chapter-wide gap audit is claimed. Detailed source/proof distinctions and the complete pending queues are retained in the associated tables and RESUME.md.
