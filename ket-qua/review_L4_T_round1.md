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

**Status remains NOT READY_FOR_HANDOFF.** This follow-up refreshed the live evidence and frame-wide visualizations. It did not find a geometry or class correction that was safe to apply from the current evidence alone.

- Reconnected to CVAT Task 1 `Day24-L4-2A202603083` / Job 1. At the time of this audit the job was still `new` with no assignee, task status `annotation`, and 149 cuboid Shapes across `s04f00` to `s04f05`. No K1 work was present, so there was no concurrent edit to preserve.
- Downloaded and verified a fresh Task 1 backup before review. It is in the ignored local folder `local/quang-day24/backups/cvat-task1-final-refinement-20261210/`; ZIP integrity passed and SHA-256 is `a775fba7af06922ae4264d3ef0698ac58b6980629e192ae7ebf975cab4ef6a12`.
- Exported a new read-only live snapshot to `local/quang-day24/final-review-20261210/r1_L4_live.csv`. Its 149 rows match the tracked `ket-qua/snapshots/r1_L4_T.csv` row-for-row; the file hashes differ only because the live export uses LF and the tracked file uses CRLF. The tracked r0 snapshot was not changed.
- Re-rendered all six frames from the live snapshot using all seven cameras and the 50 m LiDAR BEV. Every cuboid projects into at least one camera. The private outputs, LiDAR QA, crop sheets, and machine-readable coverage files are under `local/quang-day24/final-review-20261210/` and are ignored by Git.
- The frame-wide views were visually inspected. This is a partial scene scan, not a completed object-by-object missing-object or false-positive adjudication. The scan log says so for all six frames. In `review_coverage_matrix.csv`, 35 objects with individual LiDAR-flagged crops remain `AMBIGUOUS`; the other 114 remain `NOT_REVIEWED`. All 149 still have occlusion unchecked. `ambiguous_L4_T_round1.csv` retains every one of its 125 cue rows and now records the latest review status and local evidence path.
- A blue bus is visible in `s04f05` camera 01/03. Camera-projected LiDAR returns include a coherent surface near approximately `(x=19, y=-50) m`, around 53 m from the sensor. It appears outside the 50 m labeling radius on this evidence, so no Bus cuboid was added; verify the bus center before final class/missing-object adjudication.
- Re-ran the requested code checks: unit tests 17/17 PASS; starter QC on the live snapshot reports 149 cuboids and 48 ground cues; correction cost remains 0.6 (151 prelabels, 149 kept, two deleted, none edited or added). Heuristic cues remain review prompts, not confirmed errors.

This follow-up does not meet the final quality gate: all 125 review-cue rows remain unresolved, the 149 occlusion states are unverified, and the six scene scans are partial. Do not mark READY_FOR_HANDOFF or claim 100% accuracy.
