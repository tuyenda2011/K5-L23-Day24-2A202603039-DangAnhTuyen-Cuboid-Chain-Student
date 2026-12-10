"""Compare task annotation payloads between two CVAT backup directories."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
import zipfile


def annotation_payloads(directory: Path) -> dict[int, str]:
    manifest_path = directory / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    payloads = {}
    for task in manifest["tasks"]:
        task_id = int(task["id"])
        archive_path = directory / task["backup"]
        digest = hashlib.sha256()
        with archive_path.open("rb") as stream:
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(block)
        if digest.hexdigest() != task["sha256"]:
            raise ValueError(f"Backup hash mismatch for task ID {task_id} in {directory}")
        with zipfile.ZipFile(archive_path) as archive:
            candidates = [name for name in archive.namelist() if name.rstrip("/").endswith("annotations.json")]
            if len(candidates) != 1:
                raise ValueError(f"Expected one annotations.json in task ID {task_id}; found {len(candidates)}")
            raw = archive.read(candidates[0])
        payload = json.loads(raw.decode("utf-8-sig"))
        canonical = json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        payloads[task_id] = hashlib.sha256(canonical).hexdigest()
    return payloads


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        before = annotation_payloads(args.before)
        after = annotation_payloads(args.after)
        missing = sorted(set(before) - set(after))
        added = sorted(set(after) - set(before))
        changed = sorted(task_id for task_id in set(before) & set(after) if before[task_id] != after[task_id])
    except (OSError, KeyError, ValueError, json.JSONDecodeError, zipfile.BadZipFile) as exc:
        parser.exit(2, f"Cannot compare backups: {exc}\n")
    print(json.dumps({"before_tasks": len(before), "after_tasks": len(after), "missing": missing,
                      "added": added, "changed_annotations": changed,
                      "unchanged": not (missing or added or changed)}, indent=2))
    return 1 if missing or added or changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
