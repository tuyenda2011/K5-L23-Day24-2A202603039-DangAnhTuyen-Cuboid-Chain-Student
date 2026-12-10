# L4 T author review, round 1 — Nguyễn Thanh Quang

**Status: NOT READY_FOR_HANDOFF.** This is an evidence-backed partial author review. The quality gate is not met because per-object occlusion and geometry/yaw cues remain unresolved; unit tests do not certify annotation accuracy.

## Live CVAT state

- Server/API: CVAT 2.85.0; SDK 2.85.0.
- Task 1 `Day24-L4-2A202603083`; Job 1; job state `new`, no assignee. Task has six frames in order: `s04f00`–`s04f05`, cuboid Shape labels `Car`, `Truck`, `Bus`, `Cyclist`, `Pedestrian`; no tracks or tags.
- Before review: 151 shapes (130 Car, 14 Cyclist, 7 Pedestrian), all `occluded=0`.
- After author edits: 149 shapes (129 Car, 14 Cyclist, 6 Pedestrian), all `occluded=0`. No Truck/Bus labels.
- UI browser could not be opened in this session (`iab` unavailable); API/SDK readback was used for the live state.

## Evidence and changes

- Created a verified CVAT Task 1 backup ZIP at `local/quang-day24/backups/cvat-task1-pre-review-20261210/task-1-current.zip` before edits. SHA-256: `03eeb222504eea47bf136e14a43669cdd6677fc863d26ab2ddf598d4d6dcbbbe`.
- `r0_L4.csv` preserved, SHA-256 `d6420e02a95a7c78a06a1f5a17c435fa381fc9ebb6c606bd2883f35f8073786b`. The pre-review r1 was copied to the backup folder before replacement; it was identical to r0.
- Re-exported r1 from the live CVAT API after editing. `ket-qua/snapshots/r1_L4_T.csv` exactly matches the API export, SHA-256 `c39902ad76f9052d93df70913ffcdcec7af94c0f3b4a5946d068d5f711ed9cd8`. Only the two named shapes differ from the pre-review r1.
- Deleted two verified false positives (E6): s04f01 ID 43 `Car` (2.2055×1.5461×1.487 m) projected onto a roadside gas-station sign/planter, with no vehicle at the box; s04f05 ID 147 `Pedestrian` (1.0357×0.8086×1.8915 m) projected onto a traffic sign/post, with pedestrians outside the box. LiDAR returns in the cuboids were 47 and 37; distributions were thin/planar rather than a vehicle/person body. Camera zooms and Top/Side/Front plots are in the local backup review folder.
- No boxes added or dimension/yaw/class/occlusion edits applied. No Truck/Bus changes were supported by evidence. No confirmed missed object was added; the two unmatched PointPillars candidates after review are exactly the deleted sign false positives.

## Checks and rule cues

`checks_starter.py` ran against the pre-review API snapshot and the final r1 with `D:\Data-VF`. Before deletion it returned 50 cues; after deletion it returns 48 ground cues (E2). `review_cuboids.py` after deletion returns 170 review cues: 103 center cues, 48 ground cues, 17 yaw cues, and 2 unmatched model candidates (the deleted false positives). Cues are not confirmed errors.

| Error code | Confirmed in this author pass | Remaining evidence / status |
| --- | ---: | --- |
| E1 | 0 | 17 yaw-review cuboids unresolved; see `ambiguous_L4_T_round1.csv` |
| E2 | 0 | 48 ground-plane cues unresolved; inspect local ground and feet |
| E3 | 0 | Both size-warning shapes were removed as false objects; no remaining size alert |
| E4 | 0 | No class change made; class-by-class full adjudication remains open |
| E5 | 0 | Six 50 m BEV/camera frame scans rendered; no new object confirmed; scan still needs K1 adjudication |
| E6 | 2 | IDs 43 and 147 removed as sign/post false positives |
| E7 | 0 | 103 center cues unresolved; sparse/occluded point distributions can bias median offsets |
| E8 | 0 | All 149 currently have `occluded=0`; per-object partial occlusion has not been fully adjudicated |

All seven guideline rules were used as review criteria: R-LOP-01, R-CHE-01, R-DIEM-01, R-HUONG-01, R-DAY-01, R-HINH-01, R-PHAMVI-01. Six final camera/BEV sheets and 35 flagged-object crops are in the ignored local folder `local/quang-day24/backups/cvat-task1-pre-review-20261210/final-review/`. The specific candidate zooms and yaw-cue sheets are in sibling local folders. The CSV lists every remaining heuristic-flagged object and concrete K1 questions; the cues must not be reported as confirmed errors.

## Correction cost and tests

- Prelabel comparison: 151 prelabels, 149 final; 149 kept, 0 edited, 2 deleted, 0 added. Correction cost `0.6` (`0.3 × 2`), from `scripts/prelabel.py cost`.
- Unit tests: 17/17 pass via `python -m unittest discover -s tests -v`. A Windows console encoding issue in `prelabel.py push` was fixed by using ASCII CLI output.
- These test results are code checks only; they do not imply 100% annotation accuracy.

## Handoff to Đức (K1)

Continue per-object review of the 149 retained cuboids. Resolve all rows in `ambiguous_L4_T_round1.csv`, inspect occlusion on every object, finish camera-confirmed heading checks (especially possible 180° flips), and document missed-object scan decisions in all six frames. Do not treat the above heuristic cues as errors unless camera/LiDAR confirms them. Re-export from CVAT after K1 edits and run the full QC again.


## Day 24 follow-up audit (2026-12-10)

**Status remains NOT READY_FOR_HANDOFF.** The first frame-wide pass refreshed live evidence but did not support geometry or class edits. Later high-resolution, multi-camera crop review confirmed ten false Cyclist shapes and those were removed in two version-checked API batches.

- Reconnected to CVAT Task 1 `Day24-L4-2A202603083` / Job 1. At the time of this audit the job was still `new` with no assignee, task status `annotation`, and 149 cuboid Shapes across `s04f00` to `s04f05`. No K1 work was present, so there was no concurrent edit to preserve.
- Downloaded and verified a fresh Task 1 backup before review. It is in the ignored local folder `local/quang-day24/backups/cvat-task1-final-refinement-20261210/`; ZIP integrity passed and SHA-256 is `a775fba7af06922ae4264d3ef0698ac58b6980629e192ae7ebf975cab4ef6a12`.
- Exported a new read-only live snapshot to `local/quang-day24/final-review-20261210/r1_L4_live.csv`. Its 149 rows match the tracked `ket-qua/snapshots/r1_L4_T.csv` row-for-row; the file hashes differ only because the live export uses LF and the tracked file uses CRLF. The tracked r0 snapshot was not changed.
- Re-rendered all six frames from the live snapshot using all seven cameras and the 50 m LiDAR BEV. Every cuboid projects into at least one camera. The private outputs, LiDAR QA, crop sheets, and machine-readable coverage files are under `local/quang-day24/final-review-20261210/` and are ignored by Git.
- The frame-wide views were visually inspected. This is a partial scene scan, not a completed object-by-object missing-object or false-positive adjudication. The scan log says so for all six frames. At that initial 149-box stage, `review_coverage_matrix.csv` recorded 35 objects with individual LiDAR-flagged crops as `AMBIGUOUS` and 114 as `NOT_REVIEWED`. All 149 then had occlusion unchecked. The later correction addendum below records the updated counts.
- A blue bus is visible in `s04f05` camera 01/03. Camera-projected LiDAR returns include a coherent surface near approximately `(x=19, y=-50) m`, around 53 m from the sensor. It appears outside the 50 m labeling radius on this evidence, so no Bus cuboid was added; verify the bus center before final class/missing-object adjudication.
- At the initial pre-correction 149-box stage, unit tests passed 17/17, starter QC reported 48 ground cues, and correction cost was 0.6 (151 prelabels, 149 kept, two deleted, none edited or added). Heuristic cues remain review prompts, not confirmed errors.

The initial follow-up did not meet the final quality gate. The updated handoff state is below.


## Targeted correction batches: same author review session

- Multi-camera review of every remaining Cyclist cuboid found ten false positives. CVAT API batches deleted s04f05 IDs 133, 139, 144, 149, 150 (boxes on roadside railings); s04f00 ID 19 and s04f01 ID 48 (boxes on foliage while the visible bicycle was parked outside the cuboids, with no rider); and s04f04 IDs 112, 118, 120 (boxes on roadside foliage/railings). The individual before/after records are in the ignored local `corrections_batch1.csv`; the supporting camera crops and LiDAR summaries are also local.
- Kept s04f05 ID 134 and the three other Cyclist shapes after review because their camera projections overlap a car or person and the evidence does not support a safe delete or relabel.
- Live CVAT readback now has 139 Shapes: 129 Car, 4 Cyclist, 6 Pedestrian. Job 1 remains `new`, unassigned. No geometry edits, additions, or occlusion changes were made. The original two verified deletions remain deleted.
- The new API export is `local/quang-day24/final-review-20261210/r1_L4_after-batch2.csv` (SHA-256 `d576b368e9491dcba325f39f98f78a43f83e8b4dc89b1f76e32b3b9ca78733d8`). `r0_L4.csv` remains unchanged (SHA-256 `d6420e02a95a7c78a06a1f5a17c435fa381fc9ebb6c606bd2883f35f8073786b`). A fresh pre-edit CVAT backup is in `local/quang-day24/backups/cvat-task1-final-refinement-20261210/`.
- Updated correction cost: 151 prelabels, 139 kept, 12 deleted, 0 edited, 0 added; cost 3.6. The ten newly confirmed errors are E6 false positives.
- Post-batch checks: starter QC finds 41 ground cues; the read-only cue analyzer reports 173 flags/candidates, which include model predictions unmatched after the verified false-positive deletions. These candidates are not automatic relabel instructions. The robust local plane/boundary diagnostic ran for all 139 current cuboids; its outputs are review aids, not automatic corrections.
- The unresolved CSV now contains 118 rows. Current coverage marks 29 cuboids `AMBIGUOUS` and 110 `NOT_REVIEWED`; all 139 occlusion flags remain unverified. The six frame scans still need object-by-object missing-object and false-positive adjudication. A blue bus is visible in s04f05, but the available LiDAR surface is around 53 m from the sensor, outside the 50 m scope on current evidence.
- Unit tests: 17/17 pass. `scripts/l4_robust_review.py` is read-only; it uses per-cell lower LiDAR returns, slope-limited RANSAC planes, robust local percentiles, opposite-side point support, and PCA as an unsigned yaw cue. It never pushes a proposed fit into CVAT.

**Final status remains NOT READY_FOR_HANDOFF.** Do not claim complete frame coverage or 100% accuracy. Preserve the remaining 118 cue rows for K1 review.

## Final refinement update (2026-12-10, batch 3)

- A targeted review of s04f04 ID 113 confirmed the `Car` cuboid covered roadside vegetation, with sparse in-box LiDAR returns and no visible vehicle body. After taking a fresh pre-edit backup, checking the current annotation state and shape ID, and deleting through a version-checked API request, CVAT readback confirmed the deletion. The before/after details and evidence are in the ignored local `corrections_batch1.csv` and `visual-evidence-after-batch3/` / `robust-diagnostics-after-batch3.csv` files.
- Current live export: `local/quang-day24/final-review-20261210/r1_L4_after-batch3.csv`, SHA-256 `949c7d590007268ce44c670d19db368b376c7bc9d4af40beb0c692d87843581f`; 138 Shapes (128 Car, 4 Cyclist, 6 Pedestrian). Job 1 remains `new`, unassigned. All 138 still have `occluded=0`; no retained cuboid geometry was edited and no object was added.
- Cumulative author corrections: 13 verified false positives deleted (two from the initial review and eleven from this refinement), no edits or additions. Cost is 3.9: 151 prelabels, 138 kept, 13 deleted, 0 edited, 0 added.
- The unresolved cue file now has 117 rows. The per-object coverage matrix has 28 objects marked `AMBIGUOUS` and 110 `NOT_REVIEWED`; all 138 occlusion values remain unverified. The six frame scans remain partial, so missed-object adjudication is still open. Do not treat residual heuristic cues as confirmed errors.
- The latest starter QC reports 40 ground cues. The robust diagnostic ran for all 138 current cuboids and remains read-only. Unit tests pass 20/20.
- Refreshed local evidence hashes are in `local/quang-day24/final-review-20261210/SHA256SUMS.txt`. The tracked `r1_L4_T.csv` is intentionally still the earlier 149-box review snapshot; it has not been represented as the current live export. `r0_L4.csv` remains unchanged.

**Current status: NOT READY_FOR_HANDOFF.** Resolve the remaining 117 cues, adjudicate class/heading/center/ground and occlusion per retained cuboid, and finish scene-level missed-object scans before claiming a complete review.


## Author continuation and live re-export (2026-12-10)

**Status: NOT READY_FOR_HANDOFF.** This continuation reconnects to live CVAT and updates the tracked current author snapshot. No unsupported annotation edit was applied.

- Live CVAT Task 1 `Day24-L4-2A202603083` / Job 1: task status `annotation`, job state `new`, assignee `None`; task/job update times are 2026-12-10 04:44:29 UTC. This readback shows no K1 assignment or later task edit. The current annotation has 138 Shapes: 128 Car, 4 Cyclist, 6 Pedestrian; six frames `s04f00`?`s04f05`; 0 tracks/tags; all 138 API `occluded=0` (still unverified, not evidence of visibility).
- Before this continuation's review, downloaded Task 1 backup ZIP to ignored `local/quang-day24/backups/cvat-task1-author-continuation-20261210/task-1-current.zip`; ZIP integrity is OK, 11,563,939 bytes, SHA-256 `151220f6fd0b31f832466fa008826993a967525c8eb0ced302e14278edf047eb`.
- Re-exported the live API to `local/quang-day24/final-review-20261210/r1_L4_api-recheck-20261210.csv`. It has 138 rows and byte-matches the updated tracked `ket-qua/snapshots/r1_L4_T.csv` (SHA-256 `652ac67d9721682b9903ac3187f0f68ef984a10ac163a2cdaec15f624d1cca21`). The previous 149-row tracked version is preserved at `ket-qua/snapshots/r1_L4_T_pre-continuation-149.csv` (SHA-256 `c39902ad76f9052d93df70913ffcdcec7af94c0f3b4a5946d068d5f711ed9cd8`). `r0_L4.csv` remains byte-identical (SHA-256 `d6420e02a95a7c78a06a1f5a17c435fa381fc9ebb6c606bd2883f35f8073786b`).
- Rebuilt a private review source from the existing `L4-DataVF.zip` PCDs and camera metadata: six LiDAR frames and 42 calibrated camera images. Reviewed six camera/BEV overview sheets for the 50 m labeling region. All 138 boxes are within 50 m and project into at least one camera. This is a scene overview pass, not an individually adjudicated completeness, class, heading, center, bottom, dimension, or occlusion result for every box.
- The fresh crop diagnostic made 25 cuboids worth of targeted follow-up: `s04f00` IDs 7,14; `s04f01` 37,38,39,47; `s04f02` 55,57,67,70,72; `s04f03` 78,89,90,93,95,96; `s04f04` 106,115; `s04f05` 123,134,137,143,146,151. Contact sheets: ignored `local/quang-day24/final-review-20261210/fresh-visual-review/flagged_camera_crops_01.jpg` through `_03.jpg`. In particular, s04f03 IDs 95/96 overlap in the view and need object-level adjudication before deciding whether either is duplicate; neither was deleted.
- Existing prediction comparison produced 13 unmatched model candidates (candidate-only; not annotation evidence). No candidate was confirmed as a missed object. Per-frame candidates are in ignored `fresh-cue-review.csv`; do not convert them into cuboids without direct camera/LiDAR confirmation. No newly confirmed error was strong enough to change CVAT in this pass.
- Latest heuristic counts: 103 center cues, 40 ground cues, 17 yaw cues, and 13 unmatched model candidates. These are review prompts, not confirmed errors. The unresolved cue CSV still has 117 rows: 28 previously marked `AMBIGUOUS` and 110 `NOT_REVIEWED` across the 138-box coverage matrix. Its new continuation columns distinguish frame-overview review from per-object adjudication. All 138 occlusion values remain unverified. No mass transfer to K1 was made.
- Correction cost remains 151 prelabels, 138 kept, 13 deleted, 0 edited, 0 added; cost `3.9` (`0.3 ? 13 deleted`). No task recreation or PointPillars rerun. Full tests were requested and are run for this continuation; passing tests validate code, not annotation accuracy.

**Handoff remains blocked on actual per-object adjudication.** K1 follow-up must inspect the 25 concrete cuboid IDs above, resolve all 117 cue rows using camera and LiDAR, assess occlusion on all 138 boxes, adjudicate the 13 candidate leads and complete a per-frame 50 m missing-object scan. Only record `READY_FOR_HANDOFF` after those decisions have evidence and unresolved cases have explicit reasons.


### Concrete manual follow-up list

The 117 cuboid cue rows remain itemized in `ambiguous_L4_T_round1.csv`. The 25 crop-priority IDs are listed above with their frame IDs and evidence image pages. The 13 unmatched, model-only missing-object leads (with exact frame, candidate ID, class, x/y, distance and score) are in `missed_object_candidates_L4_T_round1.csv`; inspect camera and LiDAR for each, and add only confirmed objects inside 50 m. These are not confirmed omissions.
