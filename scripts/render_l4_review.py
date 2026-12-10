"""Render private camera/BEV review sheets and LiDAR QA for an L4 snapshot.

Uses Day 14's calibrated projection and read-only point-cloud checks. It never
changes CVAT or the input snapshot; image outputs are intended to stay local.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
import sys


def read_boxes(path: Path) -> dict[str, list[dict]]:
    grouped: dict[str, list[dict]] = {}
    with path.open(newline="", encoding="utf-8-sig") as handle:
        for row in csv.DictReader(handle):
            box = {
                "idx": int(row["id"]),
                "label": row["class"],
                "x": float(row["x"]), "y": float(row["y"]), "z": float(row["z"]),
                "length": float(row["l"]), "width": float(row["w"]),
                "height": float(row["h"]), "yaw": float(row["yaw"]),
                "occluded": bool(int(row["occluded"])),
            }
            grouped.setdefault(row["frame"], []).append(box)
    return grouped


def render_flag_crops(frame: dict, boxes: list[dict], flags: list[dict], calib: dict,
                      out: Path, vf_qa) -> list[dict]:
    """Save one best-view camera crop for each box with a LiDAR heuristic flag."""
    from PIL import Image, ImageDraw, ImageFont

    by_id = {box["idx"]: box for box in boxes}
    crops = []
    for row in flags:
        if not row["flags"]:
            continue
        box = by_id[row["idx"]]
        best = None
        for camera, path in frame["cameras"]:
            if camera not in calib:
                continue
            pieces = vf_qa.project_box(box, calib[camera])
            pts = [p for piece in pieces for p in piece]
            if len(pts) < 2:
                continue
            left, top = min(p[0] for p in pts), min(p[1] for p in pts)
            right, bottom = max(p[0] for p in pts), max(p[1] for p in pts)
            area = max(1, right-left) * max(1, bottom-top)
            if best is None or area > best[0]:
                best = (area, camera, path, pieces, (left, top, right, bottom))
        if best is None:
            continue
        _, camera, path, pieces, bounds = best
        with Image.open(path) as source:
            source = source.convert("RGB")
            draw = ImageDraw.Draw(source)
            for piece in pieces:
                draw.line(piece, fill=(255, 50, 50), width=4)
            left, top, right, bottom = bounds
            pad_x = max(100, int((right-left) * 0.9))
            pad_y = max(80, int((bottom-top) * 0.9))
            crop = source.crop((max(0, int(left-pad_x)), max(0, int(top-pad_y)),
                                min(source.width, int(right+pad_x)),
                                min(source.height, int(bottom+pad_y))))
            crop.thumbnail((640, 340), Image.Resampling.LANCZOS)
            tile = Image.new("RGB", (640, 390), (18, 18, 22))
            tile.paste(crop, ((640-crop.width)//2, 42+(340-crop.height)//2))
            title = (f"{frame['name']}  id={row['idx']} {row['label']}  {camera}  "
                     f"d={row['dist_m']}m  ground={row['ground_gap_m']}m")
            ImageDraw.Draw(tile).text((8, 6), title, fill=(255, 255, 255))
            ImageDraw.Draw(tile).text((8, 24), row["flags"][:92], fill=(255, 200, 120))
            crops.append((row, tile, camera))
    return crops


def save_crop_sheets(crops: list[tuple[dict, object, str]], out: Path) -> list[dict]:
    from PIL import Image, ImageDraw

    pages = []
    for page_index, start in enumerate(range(0, len(crops), 12), 1):
        group = crops[start:start+12]
        sheet = Image.new("RGB", (1920, 1560), (0, 0, 0))
        for offset, (_, tile, _) in enumerate(group):
            sheet.paste(tile, ((offset % 3) * 640, (offset // 3) * 390))
        filename = f"flagged_camera_crops_{page_index:02d}.jpg"
        sheet.save(out / filename, quality=90)
        pages.append({"page": page_index, "image": filename,
                      "box_ids": [c[0]["idx"] for c in group]})
    return pages


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--frames", required=True, type=Path)
    parser.add_argument("--data-vf", required=True, type=Path)
    parser.add_argument("--day14", type=Path,
                        default=Path(r"D:\lab14\K5-L23-Day14-PointPillars-Prelabel"))
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    if args.out.exists():
        parser.error(f"Refusing to overwrite review output directory: {args.out}")
    if not args.snapshot.is_file() or not args.frames.is_file():
        parser.error("Snapshot or frame list does not exist")

    sys.path.insert(0, str(args.day14.resolve()))
    try:
        from scripts import vf_common as vf
        from scripts import vf_qa
    except ImportError as exc:
        parser.error(f"Cannot import Day 14 calibrated QA modules: {exc}")

    frames = [line.split()[0] for line in args.frames.read_text(encoding="utf-8-sig").splitlines()
              if line.strip() and not line.lstrip().startswith("#")]
    if len(frames) != 6 or len(set(frames)) != 6:
        parser.error("L4 frame list must contain exactly six unique frame IDs")
    boxes = read_boxes(args.snapshot)
    if set(boxes) != set(frames):
        parser.error("Snapshot frame IDs do not exactly match the six assigned L4 frames")

    sequence_map = vf.list_sequences(args.data_vf)
    args.out.mkdir(parents=True, exist_ok=False)
    manifests = []
    qa_rows = []
    flagged_crops = []
    for frame_name in frames:
        seq, index = vf.parse_frame_name(frame_name)
        stamp = sequence_map[seq][index]
        folder = args.data_vf / f"sequence_{seq:02d}"
        frame = {
            "name": frame_name, "seq": seq, "index": index, "stamp": stamp,
            "lidar": folder / "lidar" / f"{stamp}.bin",
            "cameras": [(cam, folder / "cameras" / cam / f"{stamp}.jpg")
                        for cam in vf.CAMERAS
                        if (folder / "cameras" / cam / f"{stamp}.jpg").is_file()],
        }
        if len(frame["cameras"]) != 7 or not frame["lidar"].is_file():
            parser.error(f"{frame_name}: missing LiDAR or one of the seven camera images")
        calib = vf_qa.load_calib(folder)
        sheet, seen = vf_qa.render_frame(frame, boxes[frame_name], calib)
        image_path = args.out / f"{frame_name}_camera_bev.jpg"
        sheet.save(image_path, quality=92)
        checks = vf_qa.check_frame(boxes[frame_name], vf_qa.points_xyz(frame["lidar"]))
        for row in checks:
            qa_rows.append({"frame": frame_name, **row})
        flagged_crops.extend((row, tile, camera) for row, tile, camera in
                             render_flag_crops(frame, boxes[frame_name], checks, calib, args.out, vf_qa))
        flagged = sum(bool(row["flags"]) for row in checks)
        manifests.append({
            "frame": frame_name,
            "timestamp": stamp,
            "cuboids": len(boxes[frame_name]),
            "camera_count": len(frame["cameras"]),
            "boxes_projected_to_any_camera": len(seen),
            "boxes_with_lidar_heuristic_flags": flagged,
            "image": image_path.name,
        })
        print(f"{frame_name}: {len(boxes[frame_name])} cuboids; "
              f"{len(seen)} project to a camera; {flagged} heuristic flags; {image_path}")

    with (args.out / "lidar_qa.csv").open("x", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=("frame", "idx", "label", "dist_m",
                                                    "points_in", "ground_gap_m", "flags"),
                                lineterminator="\n")
        writer.writeheader()
        writer.writerows(qa_rows)
    (args.out / "manifest.json").write_text(
        json.dumps(manifests, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    crop_pages = save_crop_sheets(flagged_crops, args.out)
    (args.out / "flagged_camera_crops.json").write_text(
        json.dumps(crop_pages, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Rendered {len(flagged_crops)} flagged-object crops in {len(crop_pages)} contact sheets.")
    print(f"Rendered {len(manifests)} local review sheets; no annotation was changed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
