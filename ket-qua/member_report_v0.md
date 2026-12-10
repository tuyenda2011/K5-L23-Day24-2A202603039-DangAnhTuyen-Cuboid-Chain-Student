# Member report v0 — draft from available round-one evidence

**Status:** Evidence-indexed v0 for the pre-round-two baseline (2026-12-10). Missing member measurements and unconfirmed personal targets are called out explicitly; do not treat them as adjudicated quality scores or member-approved targets.

## Measurement rules

- `Cuboids` means data rows in the named snapshot, excluding the CSV header. It measures snapshot size, not accuracy.
- Counts from different roles or stages are not directly comparable. An author snapshot and a K1 snapshot describe different review states.
- `Correction cost` for Quang is the recorded edit-cost metric from the L4 author pass; do not compare it to another round unless its definition and scope match.
- No Gold score or quality rate is inferred from heuristic flags, snapshots, or unit tests.

## Round-one evidence by member

### Nguyễn Cao Ngọc Đức — L1 author; L4 K1; L3 K2

- **Work evidenced:** L1 author snapshot `r1_L1_T.csv` (123 cuboids, six frames) and L1 K1 snapshot `r1_L1_K1.csv` (121 cuboids, six frames) are on `origin/main`. The remote history includes L1 author handoff PR #3 and a later K1 commit. The latest available official snapshot set has no `r1_L4_K1.csv` or `r1_L3_K2.csv`.
- **Round-one figures:** L1 author output 123; L1 K1 output 121. These counts are separate outputs, not a paired error metric. Audit rows and confirmed error counts were not present in the inspected main snapshot set.
- **Evidence-based weakness:** L4 K1 and L3 K2 outputs/audits are not available in the current repository snapshot. This is a handoff-evidence gap; it does not establish that no review occurred.
- **Improvement action:** attach the missing official K1/K2 exports and per-error audit evidence before round 2; record one comparable error rate from an agreed audit denominator.
- **Proposed round-two target (unconfirmed):** no numeric quality target can be calculated until the round-one audit counts and denominator are supplied.
- **Sources:** `ket-qua/snapshots/r1_L1_T.csv`, `ket-qua/snapshots/r1_L1_K1.csv`; origin/main commits `11acfd7`, `2c7c3a4`; PR #3.

### Trần Thọ Lâm — L2 author; L1 K1; L4 K2; evidence/snapshot coordinator

- **Work evidenced:** `r1_L2_T.csv` is on `origin/main` (27 cuboids, six frames). No L2 K1/K2 or L4 K2 export is present in the latest main snapshot set. L1 K1 is present, but its author is not established by the snapshot itself.
- **Round-one figures:** L2 author output 27 cuboids. No comparable error count or audit denominator was available.
- **Evidence-based weakness:** the official snapshot/audit package is incomplete in the current repository view, so the cross-review chain and coordination completion cannot be scored from the available files.
- **Improvement action:** publish the assigned cross-review exports and audits, then reconcile schedule, session, and audit records against the actual frame/job handoffs.
- **Proposed round-two target (unconfirmed):** set a numeric target after the round-one audit is supplied; do not infer error rate from cuboid count.
- **Sources:** `ket-qua/snapshots/r1_L2_T.csv` and the current `origin/main` tree at `f989a1c`.

### Lê Trung Tá — L3 author; L2 K1; L1 K2; script evaluation

- **Work evidenced:** `r1_L3_T.csv` is on `origin/main` (43 cuboids across `s03f00`–`s03f05`). The assigned L2 K1, L1 K2, and script-evaluation outputs were not present in the inspected main snapshot set. Quang's private offline screen recorded 18 E3/R_SIZE heuristic cues across the 43 boxes; they are review prompts, not confirmed errors and not a Tá audit result.
- **Round-one figures:** L3 author output 43 cuboids; offline heuristic count 18/43 (41.9%), explicitly not an error rate. No precision/recall result with numerator and denominator was available in the official repo files inspected.
- **Evidence-based weakness:** the current GitHub snapshot set lacks the assigned K1/K2 and script-evaluation artifacts needed to establish the full review chain.
- **Improvement action:** publish the assigned exports/audits and script evaluation with verified true-positive/false-positive counts and denominators; do not tune rules from unadjudicated flags.
- **Proposed round-two target (unconfirmed):** choose a comparable audited error measure after the missing baseline is provided.
- **Sources:** `ket-qua/snapshots/r1_L3_T.csv`; local offline review `local/quang-day24/L3_K1_offline_review.md` (private, not submitted).

### Nguyễn Thanh Quang — L4 author; L3 K1; L2 K2; report lead

- **Work evidenced:** L4 prelabels `r0_L4.csv` contain 151 cuboids. Current author snapshot `r1_L4_T.csv` contains 138 across six frames; 13 evidence-backed false positives were deleted. Recorded correction cost is 3.9. No retained-box geometry edit or addition is recorded. L3 K1 offline screening covered all 43 boxes and six frame overviews; no error was confirmed and no official K1 snapshot/audit was fabricated because Tá's CVAT task/job access was unavailable.
- **Round-one figures:** 151 prelabels → 138 current author cuboids; 13 confirmed false positives removed; correction cost 3.9. The correction cost is not used as a cross-round improvement measure because a matching baseline is not established.
- **Review limits:** L4 coverage matrix has 28 `AMBIGUOUS` and 110 `NOT_REVIEWED` rows out of 138; occlusion remains unverified for all 138. The six frame scan records coverage as partial and requires human adjudication. Inconsistency to resolve: PR #2 prose says “117 cue rows” while its parenthetical `28 + 110` sums to 138 and the matrix has 138 rows. L4 is not ready for handoff; CVAT Job 1 was recorded `new` and unassigned in its latest live readback.
- **Improvement action:** finish per-object and scene-level review on the official task, verify all occlusion values, record evidence for each correction/acceptance, then hand off the exported snapshot and audit.
- **Proposed round-two target (unconfirmed):** reduce `NOT_REVIEWED` boxes from 110/138 to 0/138 before handoff, and review occlusion for all 138/138. This is a proposed process-completion target, not a claim about round-two accuracy.
- **Sources:** `r0_L4.csv`, `r1_L4_T.csv`; merged PR #2 and its handoff notes; private `local/quang-day24/final-review-20261210/review_coverage_matrix.csv`, `frame_scan_coverage.csv`, and `TASK_STATUS.md`.

### Đặng Anh Tuyền — QC5 and QC report

- **Work evidenced:** team assignment is QC5 and QC reporting. PR #4 is open and is cleanup of unused support artifacts; its description records 20/20 unit tests and `git diff --check` passing. No QC5 sample ledger, frame-scan result, decision, Gold comparison, or confirmed QC defect count was present in the inspected latest main tree.
- **Round-one figures:** QC5 counts and defect rates are unavailable. Test pass count (20/20) is a software check, not an annotation-quality measure.
- **Evidence-based weakness:** no QC evidence was available to assess sample coverage or annotation quality.
- **Improvement action:** publish the assigned QC5 sampling/scan records and evidence-based decisions against the locked round-two snapshots.
- **Proposed round-two target (unconfirmed):** agree the QC5 sample quota and reporting denominator from the team's plan, then report completion and confirmed defects with counts.
- **Sources:** `TEAM.md`, open PR #4; current `origin/main` tree at `f989a1c`.

## Readiness

This v0 records the available pre-round-two baseline and names the missing evidence; it does not certify all assigned work as complete. It is not a complete measurement baseline. The missing handoff snapshots/audits, member-confirmed targets, round-two guideline/change approvals, and QC plan must be resolved before locking targets or claiming rubric progress. No Gold result, round-two result, precision/recall value, or member quality score is invented here.
