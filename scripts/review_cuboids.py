"""Read-only cuboid QA and possible missed-object review for a CVAT snapshot.

Flags are review cues, not automatic annotation edits or ground-truth decisions.
Optional PointPillars predictions can supply candidates that are not in the snapshot.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
import sys

import numpy as np

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts import checks_starter as qc


def prediction_boxes(path: Path) -> dict[str, list[dict]]:
    doc = json.loads(path.read_text(encoding="utf-8-sig"))
    result = {}
    for frame, boxes in doc.get("frames", {}).items():
        result[frame] = [{
            "frame": frame, "id": f"pred-{i}", "cls": box.get("label", box.get("class", "?")),
            "x": float(box["x"]), "y": float(box["y"]), "z": float(box["z"]),
            "l": float(box.get("length", box.get("l"))),
            "w": float(box.get("width", box.get("w"))),
            "h": float(box.get("height", box.get("h"))), "yaw": float(box["yaw"]),
            "score": float(box.get("score", 1.0)),
        } for i, box in enumerate(boxes)]
    return result


def box_iou(a: dict, b: dict) -> float:
    from scripts.prelabel import bev_iou
    return bev_iou(a, b)


def inspect_frame(frame: str, boxes: list[dict], points: np.ndarray) -> list[dict]:
    findings = []
    context = qc.Context(points, boxes)
    for box in boxes:
        for code in qc.rule_day(box, context) + qc.rule_size(box, context) + qc.rule_pts(box, context):
            findings.append({"kind": "flag", "frame": frame, "box_id": box["id"], "code": code,
                             "detail": "Existing Day 24 point-cloud heuristic; inspect in CVAT."})
        if not 0 <= box["yaw"] < math.tau:
            findings.append({"kind": "flag", "frame": frame, "box_id": box["id"], "code": "YAW_RANGE",
                             "detail": f"Yaw {box['yaw']:.4f} rad is outside the normalized [0, 2π) range."})
        inside = context.points_in_box(box)
        if len(inside) >= 12:
            offset = np.median(inside[:, :2], axis=0) - np.array([box["x"], box["y"]])
            if float(np.linalg.norm(offset)) > 0.75:
                findings.append({"kind": "flag", "frame": frame, "box_id": box["id"], "code": "CENTER_REVIEW",
                                 "detail": f"Median in-box point offset {np.linalg.norm(offset):.2f} m; occlusion can bias it."})
            xy = inside[:, :2] - np.array([box["x"], box["y"]])
            c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
            local = np.column_stack((c * xy[:, 0] + s * xy[:, 1], -s * xy[:, 0] + c * xy[:, 1]))
            cov = np.cov(local, rowvar=False)
            vals = np.linalg.eigvalsh(cov)
            if vals[0] > 1e-5 and vals[1] / vals[0] > 1.8:
                major = np.linalg.eigh(cov)[1][:, -1]
                major_angle = abs((math.atan2(major[1], major[0]) + math.pi / 2) % math.pi - math.pi / 2)
                # The point-cloud major axis is only a weak orientation cue, not a heading label.
                if major_angle > math.radians(35):
                    findings.append({"kind": "flag", "frame": frame, "box_id": box["id"], "code": "YAW_REVIEW",
                                     "detail": "Major point-cloud axis is not aligned to the cuboid long axis; "
                                               "check orientation and vehicle front in camera."})

    for i, left in enumerate(boxes):
        for right in boxes[i + 1:]:
            iou = box_iou(left, right)
            if iou >= 0.75:
                findings.append({"kind": "flag", "frame": frame, "box_id": left["id"], "code": "DUPLICATE_REVIEW",
                                 "detail": f"Overlaps {right['id']} at BEV IoU {iou:.2f}."})
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", required=True, type=Path)
    parser.add_argument("--predictions", type=Path, help="matching Day 14 PointPillars JSON; candidate-only")
    parser.add_argument("--out", type=Path, required=True, help="new CSV report path")
    args = parser.parse_args()
    if args.out.exists():
        parser.error(f"Refusing to overwrite {args.out}")
    try:
        boxes_by_frame = qc.load_snapshot(args.snapshot)
        predictions = prediction_boxes(args.predictions) if args.predictions else {}
        all_frames = sorted(set(boxes_by_frame) | set(predictions))
        findings = []
        for frame in all_frames:
            boxes = boxes_by_frame.get(frame, [])
            findings.extend(inspect_frame(frame, boxes, qc.load_points(args.data_vf, frame)))
            if frame in predictions:
                used = set()
                for prediction in predictions[frame]:
                    scored = sorted(((box_iou(prediction, box), i, box) for i, box in enumerate(boxes)), reverse=True)
                    best = scored[0] if scored else (0.0, -1, None)
                    if best[0] < 0.3 or best[1] in used:
                        findings.append({"kind": "candidate", "frame": frame, "box_id": prediction["id"],
                                         "code": "PREDICTION_NOT_MATCHED",
                                         "detail": f"{prediction['cls']} at ({prediction['x']:.2f},{prediction['y']:.2f}), "
                                                   f"score={prediction['score']:.3f}; camera/LiDAR review required."})
                    else:
                        used.add(best[1])
                        if best[2]["cls"] != prediction["cls"]:
                            findings.append({"kind": "flag", "frame": frame, "box_id": best[2]["id"],
                                             "code": "CLASS_REVIEW",
                                             "detail": f"Snapshot class {best[2]['cls']} vs model candidate {prediction['cls']}."})
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open("x", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=("kind", "frame", "box_id", "code", "detail"),
                                    lineterminator="\n")
            writer.writeheader()
            writer.writerows(findings)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        parser.exit(2, f"Review failed: {exc}\n")
    print(f"Read-only review: {len(findings)} flags/candidates -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
