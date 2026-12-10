"""Read-only local plane and cuboid-boundary diagnostics for a Day 24 L4 snapshot.

The output is evidence for a human review. It never changes the snapshot or CVAT.
LiDAR-only center/yaw estimates are deliberately not promoted to corrections because
the return cloud may show only one or two faces of an object.
"""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path
import sys

import numpy as np

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts import checks_starter as qc


def local_ground_samples(points: np.ndarray, box: dict) -> np.ndarray:
    """Return per-cell low returns around, but outside, the object footprint."""
    dx = points[:, 0] - box["x"]
    dy = points[:, 1] - box["y"]
    radius = np.hypot(dx, dy)
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    u, v = c * dx + s * dy, -s * dx + c * dy
    outside = ((np.abs(u) > box["l"] / 2 + 0.35)
               | (np.abs(v) > box["w"] / 2 + 0.35))
    mask = ((radius >= 1.25) & (radius <= 5.5) & outside
            & (points[:, 2] >= -3.5) & (points[:, 2] <= 0.5))
    near = points[mask, :3]
    if not len(near):
        return np.empty((0, 3), dtype=float)

    # Collapse dense scan lines into 0.5 m cells so one surface/azimuth cannot
    # dominate RANSAC merely because it has more returns.
    cells: dict[tuple[int, int], list[float]] = {}
    for x, y, z in near:
        key = (math.floor((x - box["x"]) / 0.5),
               math.floor((y - box["y"]) / 0.5))
        cells.setdefault(key, []).append(float(z))
    return np.asarray([
        (box["x"] + (key[0] + 0.5) * 0.5,
         box["y"] + (key[1] + 0.5) * 0.5,
         float(np.percentile(zs, 15)))
        for key, zs in cells.items() if len(zs) >= 2
    ], dtype=float).reshape((-1, 3))


def fit_ground_plane(samples: np.ndarray, target_xy: tuple[float, float],
                     seed: int = 24) -> tuple[float | None, int, float | None, float | None]:
    """Fit z=ax+by+c with deterministic RANSAC and a local slope limit."""
    if len(samples) < 8:
        return None, 0, None, None
    rng = np.random.default_rng(seed)
    design = np.column_stack((samples[:, 0], samples[:, 1], np.ones(len(samples))))
    best = np.zeros(len(samples), dtype=bool)
    for _ in range(300):
        ids = rng.choice(len(samples), 3, replace=False)
        try:
            coeff = np.linalg.solve(design[ids], samples[ids, 2])
        except np.linalg.LinAlgError:
            continue
        if math.hypot(coeff[0], coeff[1]) > math.tan(math.radians(18)):
            continue
        residual = np.abs(design @ coeff - samples[:, 2])
        inliers = residual <= 0.16
        if inliers.sum() > best.sum():
            best = inliers
    if best.sum() < 8:
        return None, int(best.sum()), None, None
    coeff, *_ = np.linalg.lstsq(design[best], samples[best, 2], rcond=None)
    residual = design[best] @ coeff - samples[best, 2]
    x, y = target_xy
    z = float(coeff @ np.array([x, y, 1.0]))
    return z, int(best.sum()), float(math.hypot(coeff[0], coeff[1])), float(np.sqrt(np.mean(residual**2)))


def diagnose(frame: str, box: dict, points: np.ndarray) -> dict:
    ctx = qc.Context(points, [box])
    inside = ctx.points_in_box(box)
    dx = inside[:, 0] - box["x"] if len(inside) else np.array([])
    dy = inside[:, 1] - box["y"] if len(inside) else np.array([])
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    lx, ly = c * dx + s * dy, -s * dx + c * dy
    # Support close to each cuboid side is a coverage indicator, not a center fit.
    margin = 0.22
    sides = {
        "x_minus": int(np.sum(lx <= -box["l"] / 2 + margin)),
        "x_plus": int(np.sum(lx >= box["l"] / 2 - margin)),
        "y_minus": int(np.sum(ly <= -box["w"] / 2 + margin)),
        "y_plus": int(np.sum(ly >= box["w"] / 2 - margin)),
    }
    if len(inside) >= 12:
        bounds = np.percentile(np.column_stack((lx, ly, inside[:, 2])), [5, 50, 95], axis=0)
        robust_box_center_local_x = float((bounds[0, 0] + bounds[2, 0]) / 2)
        robust_box_center_local_y = float((bounds[0, 1] + bounds[2, 1]) / 2)
        cov = np.cov(np.column_stack((lx, ly)), rowvar=False)
        vals, vecs = np.linalg.eigh(cov)
        pca_ratio = float(vals[-1] / max(vals[0], 1e-8))
        pca_axis_yaw = float(math.atan2(vecs[1, -1], vecs[0, -1]) % math.pi)
        lo = bounds[0].tolist()
        hi = bounds[2].tolist()
    else:
        robust_box_center_local_x = robust_box_center_local_y = None
        pca_ratio = pca_axis_yaw = None
        lo = hi = [None, None, None]

    ground_samples = local_ground_samples(points, box)
    ground, inliers, slope, rmse = fit_ground_plane(
        ground_samples, (box["x"], box["y"]), seed=(int(box["id"]) if str(box["id"]).isdigit() else 24))
    bottom = box["z"] - box["h"] / 2
    return {
        "frame": frame, "box_id": box["id"], "class": box["cls"],
        "lidar_points_in_box": len(inside),
        "local_p05_x": lo[0], "local_p95_x": hi[0],
        "local_p05_y": lo[1], "local_p95_y": hi[1],
        "local_p05_z": lo[2], "local_p95_z": hi[2],
        "lidar_midpoint_offset_x": robust_box_center_local_x,
        "lidar_midpoint_offset_y": robust_box_center_local_y,
        **{f"support_{name}": count for name, count in sides.items()},
        "pca_axis_ratio": pca_ratio, "pca_axis_yaw_rad_mod_pi": pca_axis_yaw,
        "ground_sample_cells": len(ground_samples), "ground_ransac_inliers": inliers,
        "ground_plane_slope": slope, "ground_plane_rmse_m": rmse,
        "ground_z_at_center": ground, "box_bottom_z": bottom,
        "bottom_minus_ground_m": None if ground is None else bottom - ground,
        "center_yaw_decision": "HUMAN_REVIEW_REQUIRED",
        "ground_decision": "HUMAN_REVIEW_REQUIRED" if ground is None or inliers < 12 or rmse is None or rmse > 0.12 else "COMPARE_CAMERA_AND_FEET",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists():
        parser.error(f"Refusing to overwrite {args.out}")
    boxes = qc.load_snapshot(args.snapshot)
    rows = []
    for frame, frame_boxes in boxes.items():
        points = qc.load_points(args.data_vf, frame)
        rows.extend(diagnose(frame, box, points) for box in frame_boxes)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Read-only robust diagnostics: {len(rows)} cuboids -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
