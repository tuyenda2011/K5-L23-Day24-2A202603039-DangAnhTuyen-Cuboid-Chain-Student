"""Render private, read-only visual review material for a Day 24 snapshot.

The renderer accepts any six-frame Day 24 snapshot and never writes to CVAT or
changes the input annotations. Images and review matrices are private outputs.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
import sys

from PIL import Image, ImageDraw


def read_boxes(path: Path) -> dict[str, list[dict]]:
    grouped: dict[str, list[dict]] = {}
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        required = {"frame", "id", "class", "x", "y", "z", "l", "w", "h", "yaw", "occluded"}
        if not required.issubset(reader.fieldnames or ()):
            raise ValueError(f"Snapshot missing fields: {sorted(required - set(reader.fieldnames or ())) }")
        for row in reader:
            box = {"idx": int(row["id"]), "label": row["class"],
                   "x": float(row["x"]), "y": float(row["y"]), "z": float(row["z"]),
                   "length": float(row["l"]), "width": float(row["w"]),
                   "height": float(row["h"]), "yaw": float(row["yaw"]),
                   "occluded": bool(int(row["occluded"]))}
            grouped.setdefault(row["frame"], []).append(box)
    return grouped


def view_tile(points, boxes: list[dict], view: str, size=(800, 520), radius=50.0):
    """Render orthographic top/side/front point projections and cuboid edges."""
    img = Image.new("RGB", size, (12, 12, 16))
    draw = ImageDraw.Draw(img)
    w, h = size
    if view == "top":
        a, b, labels = 0, 1, ("X (m)", "Y (m)")
    elif view == "side":
        a, b, labels = 0, 2, ("X (m)", "Z (m)")
    else:
        a, b, labels = 1, 2, ("Y (m)", "Z (m)")
    vals_a = points[:, a]
    vals_b = points[:, b]
    if view == "top":
        mask = (points[:, 0] ** 2 + points[:, 1] ** 2) <= radius ** 2
        lo_a, hi_a, lo_b, hi_b = -radius, radius, -radius, radius
    else:
        mask = (points[:, 0] ** 2 + points[:, 1] ** 2) <= radius ** 2
        lo_a, hi_a = -radius, radius
        lo_b, hi_b = float(min(-4, vals_b[mask].min(initial=-4))), float(max(4, vals_b[mask].max(initial=4)))
    pad = 36
    sx = (w - 2 * pad) / max(hi_a - lo_a, 1e-6)
    sy = (h - 2 * pad) / max(hi_b - lo_b, 1e-6)

    def xy(a0, b0):
        return (pad + (a0 - lo_a) * sx, h - pad - (b0 - lo_b) * sy)

    for aa, bb in zip(vals_a[mask][::3], vals_b[mask][::3]):
        x, y = xy(float(aa), float(bb))
        if 0 <= x < w and 0 <= y < h:
            draw.point((x, y), fill=(100, 105, 112))
    # Reference cross and labels.
    for value in range(-int(radius), int(radius) + 1, 10):
        if lo_a <= value <= hi_a:
            x0, y0 = xy(value, lo_b)
            x1, y1 = xy(value, hi_b)
            draw.line((x0, y0, x1, y1), fill=(32, 34, 40), width=1)
        if view == "top" and lo_b <= value <= hi_b:
            x0, y0 = xy(lo_a, value)
            x1, y1 = xy(hi_a, value)
            draw.line((x0, y0, x1, y1), fill=(32, 34, 40), width=1)
    for box in boxes:
        corners = [tuple(c) for c in vf_box_corners(box)]
        for i, j in EDGE_PAIRS:
            p0, p1 = corners[i], corners[j]
            x0, y0 = xy(p0[a], p0[b]); x1, y1 = xy(p1[a], p1[b])
            draw.line((x0, y0, x1, y1), fill=(255, 190, 50), width=2)
        center = xy(box["x"], box["z"] if view != "top" else box["y"])
        draw.text((center[0] + 3, center[1] + 3), str(box["idx"]), fill=(255, 255, 255))
    draw.rectangle((pad, pad, w - pad, h - pad), outline=(130, 130, 140))
    draw.text((8, 8), f"{view.upper()} | 50 m | {labels[0]} / {labels[1]}", fill=(240, 240, 240))
    return img


def vf_box_corners(box: dict):
    import math
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    ring = []
    for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        ring.append((box["x"] + c * u * box["length"] / 2 - s * v * box["width"] / 2,
                     box["y"] + s * u * box["length"] / 2 + c * v * box["width"] / 2))
    bottom, top = box["z"] - box["height"] / 2, box["z"] + box["height"] / 2
    return [(x, y, bottom) for x, y in ring] + [(x, y, top) for x, y in ring]


EDGE_PAIRS = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4),
              (0, 4), (1, 5), (2, 6), (3, 7)]


def crop_object(frame: dict, box: dict, calib: dict, cameras: list, vfqa, out: Path):
    best = None
    for camera, path in cameras:
        pieces = vfqa.project_box(box, calib[camera]) if camera in calib else []
        pts = [p for piece in pieces for p in piece]
        if len(pts) < 2:
            continue
        bounds = (min(p[0] for p in pts), min(p[1] for p in pts),
                  max(p[0] for p in pts), max(p[1] for p in pts))
        area = max(1, bounds[2] - bounds[0]) * max(1, bounds[3] - bounds[1])
        if best is None or area > best[0]:
            best = (area, camera, path, pieces, bounds)
    if best is None:
        return None
    _, camera, path, pieces, bounds = best
    with Image.open(path) as src:
        src = src.convert("RGB")
        ImageDraw.Draw(src).line  # keep the draw type available for linters
        draw = ImageDraw.Draw(src)
        for piece in pieces:
            draw.line(piece, fill=(255, 48, 48), width=4)
        left, top, right, bottom = bounds
        px, py = max(70, int((right-left)*0.8)), max(60, int((bottom-top)*0.8))
        crop = src.crop((max(0, int(left-px)), max(0, int(top-py)),
                         min(src.width, int(right+px)), min(src.height, int(bottom+py))))
    crop.thumbnail((600, 330), Image.Resampling.LANCZOS)
    tile = Image.new("RGB", (640, 380), (18, 18, 22))
    tile.paste(crop, ((640-crop.width)//2, 42+(330-crop.height)//2))
    ImageDraw.Draw(tile).text((8, 6), f"{frame} | ID {box['idx']} {box['label']} | {camera}", fill="white")
    name = f"{frame}_id{box['idx']}_crop.jpg"
    tile.save(out / name, quality=92)
    return camera, name, bounds


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--frames", required=True, type=Path)
    parser.add_argument("--data-vf", required=True, type=Path)
    parser.add_argument("--day14", type=Path, default=Path(r"D:\lab14\K5-L23-Day14-PointPillars-Prelabel"))
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    if args.out.exists():
        parser.error(f"Refusing to overwrite review output directory: {args.out}")
    sys.path.insert(0, str(args.day14.resolve()))
    from scripts import vf_common as vf
    from scripts import vf_qa as vfqa

    frames = [line.split()[0] for line in args.frames.read_text(encoding="utf-8-sig").splitlines()
              if line.strip() and not line.lstrip().startswith("#")]
    boxes_by_frame = read_boxes(args.snapshot)
    if len(frames) != 6 or len(set(frames)) != 6 or set(boxes_by_frame) != set(frames):
        parser.error("Expected exactly six unique assigned frames matching snapshot")
    mapping = vf.list_sequences(args.data_vf)
    args.out.mkdir(parents=True, exist_ok=False)
    coverage = []
    frame_manifest = []
    for frame in frames:
        seq, index = vf.parse_frame_name(frame)
        stamp = mapping[seq][index]
        folder = args.data_vf / f"sequence_{seq:02d}"
        lidar = folder / "lidar" / f"{stamp}.bin"
        cameras = [(cam, folder / "cameras" / cam / f"{stamp}.jpg") for cam in vf.CAMERAS]
        missing = [str(p) for _, p in cameras if not p.is_file()]
        if not lidar.is_file() or missing:
            parser.error(f"{frame}: missing LiDAR/camera assets: {missing}")
        calib = vfqa.load_calib(folder)
        boxes = boxes_by_frame[frame]
        vf_boxes = [{"idx": b["idx"], "label": b["label"], "x": b["x"], "y": b["y"], "z": b["z"],
                     "length": b["length"], "width": b["width"], "height": b["height"],
                     "yaw": b["yaw"], "occluded": b["occluded"]} for b in boxes]
        context = {"name": frame, "seq": seq, "index": index, "stamp": stamp,
                   "lidar": lidar, "cameras": cameras}
        overview, seen = vfqa.render_frame(context, vf_boxes, calib)
        overview.save(args.out / f"{frame}_camera_overview_bev50.jpg", quality=92)
        points = vfqa.points_xyz(lidar)
        import numpy as np
        points = np.asarray(points, dtype=float)
        views = {}
        for view in ("top", "side", "front"):
            img = view_tile(points, boxes, view)
            img.save(args.out / f"{frame}_{view}.jpg", quality=92)
            views[view] = f"{frame}_{view}.jpg"
        individual = 0
        for box in boxes:
            chosen = crop_object(frame, box, calib, cameras, vfqa, args.out)
            coverage.append({"frame": frame, "box_id": box["idx"], "class": box["label"],
                             "distance_m": round((box["x"]**2 + box["y"]**2)**0.5, 2),
                             "occluded_input": int(box["occluded"]),
                             "camera_projection_seen": int(box["idx"] in seen),
                             "best_camera": chosen[0] if chosen else "",
                             "individual_crop": chosen[1] if chosen else "",
                             "view_top": views["top"], "view_side": views["side"], "view_front": views["front"],
                             "review_status": "PENDING_VISUAL_REVIEW", "confirmed_error_codes": "",
                             "evidence_notes": ""})
            individual += int(chosen is not None)
        frame_manifest.append({"frame": frame, "timestamp": stamp, "cuboids": len(boxes),
                               "camera_count": len(cameras), "projected_to_camera": len(seen),
                               "individual_crops": individual,
                               "overview": f"{frame}_camera_overview_bev50.jpg", **views})
        print(f"{frame}: boxes={len(boxes)}, camera_visible={len(seen)}, crops={individual}")

    with (args.out / "review_coverage_matrix.csv").open("x", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(coverage[0]), lineterminator="\n")
        writer.writeheader(); writer.writerows(coverage)
    for page, start in enumerate(range(0, len(coverage), 12), 1):
        sheet = Image.new("RGB", (1920, 1520), (0, 0, 0))
        rows = coverage[start:start + 12]
        for offset, row in enumerate(rows):
            if row["individual_crop"]:
                tile = Image.open(args.out / row["individual_crop"]).convert("RGB")
                sheet.paste(tile, ((offset % 3) * 640, (offset // 3) * 380))
        sheet.save(args.out / f"object_crop_contact_{page:02d}.jpg", quality=92)
    (args.out / "manifest.json").write_text(json.dumps(frame_manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Rendered {len(coverage)} object rows. Review statuses remain pending until human inspection.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
