"""Create an L4 3D CVAT task, import Day 14 prelabels, and export r0.

Requires an official six-frame manifest and a matching PointPillars JSON file.
Dry-run is the default; --execute is the only mode that creates/annotates a task.
The script refuses a non-empty target task and never replaces existing snapshots.
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import sys
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]
CLASSES = ("Car", "Truck", "Bus", "Cyclist", "Pedestrian")
CAMERAS = ("cam01", "cam03", "cam05", "cam06", "cam07", "cam08", "cam09")
TASK_NAME = "Day24-L4-2A202603083"


def env_file() -> dict[str, str]:
    values = {}
    for line in (ROOT / ".env").read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip("\"'")
    return values


def frame_index(data: Path) -> dict[str, tuple[Path, Path, list[tuple[str, Path]]]]:
    result = {}
    for sequence in sorted(data.glob("sequence_*")):
        match = re.fullmatch(r"sequence_(\d{2})", sequence.name)
        if not match:
            continue
        stamps = sorted(p.stem for p in (sequence / "lidar").glob("*.bin"))
        for index, stamp in enumerate(stamps):
            name = f"s{int(match.group(1)):02d}f{index:02d}"
            cams = [(cam, sequence / "cameras" / cam / f"{stamp}.jpg") for cam in CAMERAS]
            result[name] = (sequence / "lidar" / f"{stamp}.bin", sequence / "calib.json", cams)
    return result


def read_frames(path: Path) -> list[str]:
    frames = [line.split()[0] for line in path.read_text(encoding="utf-8-sig").splitlines()
              if line.strip() and not line.lstrip().startswith("#")]
    if len(frames) != 6 or len(set(frames)) != 6 or any(not re.fullmatch(r"s\d{2}f\d{2}", f) for f in frames):
        raise ValueError("The official L4 frame file must contain exactly six unique sSSfII names")
    return frames


def read_prelabels(path: Path, frames: list[str]) -> dict[str, list[dict]]:
    doc = json.loads(path.read_text(encoding="utf-8-sig"))
    rows = doc.get("frames")
    if not isinstance(rows, dict) or set(rows) != set(frames):
        raise ValueError("Prelabel JSON frame set must exactly match the official six-frame assignment")
    for frame, boxes in rows.items():
        if not isinstance(boxes, list):
            raise ValueError(f"Prelabel {frame} must contain a list of cuboids")
        for box in boxes:
            if box.get("label") not in CLASSES:
                raise ValueError(f"Unsupported class in prelabel {frame}: {box.get('label')!r}")
            if any(key not in box for key in ("x", "y", "z", "length", "width", "height", "yaw")):
                raise ValueError(f"Prelabel cuboid in {frame} is missing geometric fields")
    return rows


def pcd_bytes(path: Path) -> bytes:
    import math
    import struct

    raw = path.read_bytes()
    if not raw or len(raw) % 16:
        raise ValueError(f"Invalid BIN float32 x,y,z,intensity size: {path}")
    points = len(raw) // 16
    values = struct.iter_unpack("<ffff", raw)
    body = bytearray(points * 16)
    for i, (x, y, z, intensity) in enumerate(values):
        if not all(map(math.isfinite, (x, y, z, intensity))):
            raise ValueError(f"Non-finite point in {path}")
        gray = 40 if intensity <= 0 else min(255, int(40 + 215 * min(1, math.log1p(intensity) / math.log1p(50))))
        struct.pack_into("<fffI", body, i * 16, x, y, z, (gray << 16) | (gray << 8) | gray)
    header = ("# .PCD v0.7 - Point Cloud Data file format\nVERSION 0.7\n"
              "FIELDS x y z rgb\nSIZE 4 4 4 4\nTYPE F F F U\nCOUNT 1 1 1 1\n"
              f"WIDTH {points}\nHEIGHT 1\nVIEWPOINT 0 0 0 1 0 0 0\nPOINTS {points}\nDATA binary\n")
    return header.encode("ascii") + body


def build_bundle(frames: list[str], sources: dict, output: Path) -> None:
    with zipfile.ZipFile(output, "x", compression=zipfile.ZIP_STORED) as archive:
        for frame in frames:
            lidar, calib_path, cameras = sources[frame]
            archive.writestr(f"pointcloud/{frame}.pcd", pcd_bytes(lidar))
            calib = json.loads(calib_path.read_text(encoding="utf-8-sig"))["calib"]
            for camera, image in cameras:
                if image.is_file():
                    image_name = f"related_images/{frame}_pcd/{camera}.jpg"
                    archive.write(image, image_name)
                    cam = calib[camera]
                    # CVAT needs LiDAR -> camera extrinsics; source calib.json stores camera -> LiDAR.
                    t = cam["cam_to_velo"]
                    rotation_t = [[t[j][i] for j in range(3)] for i in range(3)]
                    translation = [-sum(rotation_t[i][j] * t[j][3] for j in range(3))
                                   for i in range(3)]
                    extrinsic = [rotation_t[i] + [translation[i]] for i in range(3)]
                    sidecar = {"format": "cvat-image-meta", "version": 1,
                               "camera": {"intrinsic_matrix": cam["cam_intrinsic"]},
                               "extrinsic_matrix": extrinsic}
                    archive.writestr(image_name + ".json",
                                     json.dumps(sidecar, ensure_ascii=False, separators=(",", ":")))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frames", required=True, type=Path, help="official L4 six-frame list")
    parser.add_argument("--prelabels", required=True, type=Path, help="Day 14 PointPillars JSON for those frames")
    parser.add_argument("--data-vf", type=Path, default=Path(r"D:\Data-VF"))
    parser.add_argument("--host", help="defaults to CVAT_URL in .env")
    parser.add_argument("--user", help="defaults to CVAT_USERNAME in .env")
    parser.add_argument("--execute", action="store_true", help="create/import/export; dry-run is the default")
    parser.add_argument("--snapshot", type=Path, help="new output path, never overwritten")
    args = parser.parse_args()

    try:
        frames = read_frames(args.frames)
        prelabels = read_prelabels(args.prelabels, frames)
        sources = frame_index(args.data_vf)
        missing = [f for f in frames if f not in sources]
        if missing:
            raise ValueError(f"Missing assigned VF frames: {', '.join(missing)}")
        for frame in frames:
            lidar, calib, cameras = sources[frame]
            if not calib.is_file() or not lidar.is_file():
                raise ValueError(f"Missing LiDAR or calibration for {frame}")
            absent = [name for name, path in cameras if not path.is_file()]
            if absent:
                raise ValueError(f"{frame} missing camera images: {', '.join(absent)}")
        snapshot = args.snapshot or ROOT / "local" / "quang-day24" / "snapshots" / "r0_L4.csv"
        if snapshot.exists():
            raise ValueError(f"Snapshot already exists; choose a new output path: {snapshot}")

        env = env_file()
        host = (args.host or env.get("CVAT_URL") or "http://localhost:8080").rstrip("/")
        user = args.user or env.get("CVAT_USERNAME")
        password = env.get("CVAT_PASSWORD")
        print(f"L4 assignment: {', '.join(frames)}; {sum(map(len, prelabels.values()))} prelabel cuboids")
        print(f"Data-VF files/calibration: verified for six assigned frames; target task: {TASK_NAME}")
        print(f"Snapshot target: {snapshot}")
        if not args.execute:
            print("Dry-run only. No task or annotation was created.")
            return 0
        if not user or not password:
            raise ValueError(".env must define CVAT_USERNAME and CVAT_PASSWORD")

        about = json.load(urllib.request.urlopen(host + "/api/server/about", timeout=10))
        from importlib.metadata import version
        server_branch = ".".join(about["version"].split(".")[:2])
        sdk_version = version("cvat-sdk")
        if server_branch != ".".join(sdk_version.split(".")[:2]) or tuple(map(int, server_branch.split("."))) < (2, 83):
            raise ValueError(f"CVAT/SDK mismatch or unsupported server: {about['version']} / {sdk_version}")

        from cvat_sdk import make_client
        from cvat_sdk.core.proxies.tasks import ResourceType

        bundle = ROOT / "local" / "quang-day24" / "assets" / "L4-DataVF.zip"
        bundle.parent.mkdir(parents=True, exist_ok=True)
        if bundle.exists():
            raise ValueError(f"Bundle already exists; inspect it before choosing another path: {bundle}")
        build_bundle(frames, sources, bundle)
        with make_client(host, credentials=(user, password)) as client:
            existing = [task for task in client.tasks.list() if task.name == TASK_NAME]
            if existing:
                raise ValueError(f"Task named {TASK_NAME} already exists; no changes made")
            task = client.tasks.create_from_data(
                spec={"name": TASK_NAME,
                      "labels": [{"name": name, "type": "cuboid"} for name in CLASSES],
                      "segment_size": 10},
                resource_type=ResourceType.LOCAL,
                resources=[str(bundle)],
                data_params={"image_quality": 70, "sorting_method": "lexicographical"},
            )
            meta = task.get_meta()
            task_frame_index = {Path(frame.name).stem.removesuffix("_pcd"): i for i, frame in enumerate(meta.frames)}
            if set(task_frame_index) != set(frames):
                raise ValueError("Created CVAT task frame mapping does not match the L4 assignment")
            labels = {label.name: label.id for label in task.get_labels()}
            from cvat_sdk import models
            shapes = []
            for frame, boxes in prelabels.items():
                for box in boxes:
                    points = [float(box[k]) for k in ("x", "y", "z")] + [0.0, 0.0,
                              float(box["yaw"])] + [float(box[k]) for k in ("length", "width", "height")] + [0.0] * 7
                    shapes.append(models.LabeledShapeRequest(type="cuboid", frame=task_frame_index[frame],
                                  label_id=labels[box["label"]], points=points))
            task.update_annotations(models.PatchedLabeledDataRequest(shapes=shapes))
        snapshot.parent.mkdir(parents=True, exist_ok=True)
        import subprocess
        child_env = os.environ.copy()
        child_env["CVAT_PASSWORD"] = password
        subprocess.run([sys.executable, str(ROOT / "scripts" / "export_snapshot.py"), "--host", host,
                        "--user", user, "--task", str(task.id), "--out", str(snapshot)],
                       check=True, env=child_env)
        print(f"Created {TASK_NAME}, imported {len(shapes)} shapes, exported {snapshot}")
    except Exception as exc:
        print(f"Pipeline stopped: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
