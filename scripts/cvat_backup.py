"""Inventory and back up every visible CVAT task without importing or editing annotations.

Dry-run by default. Use --execute to download task ZIP backups. Passwords are read
from the repository .env file and are never printed or written to the manifest.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def load_env(path: Path) -> dict[str, str]:
    values = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip("\"'")
    return values


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--execute", action="store_true", help="download backups; default only inventories")
    parser.add_argument("--out", type=Path, help="backup directory (default: ignored local/quang-day24/backups/<UTC>)")
    parser.add_argument("--expected-tasks", type=int, default=35, help="warn if visible task count differs")
    parser.add_argument("--expected-jobs", type=int, default=39, help="warn if visible job count differs")
    parser.add_argument("--limit", type=int, help="cap backup count for a connectivity check")
    args = parser.parse_args()

    try:
        env = load_env(ROOT / ".env")
        host = env.get("CVAT_URL", "http://localhost:8080").rstrip("/")
        username = env.get("CVAT_USERNAME") or env.get("CVAT_USER")
        password = env.get("CVAT_PASSWORD")
        if not username or not password:
            raise ValueError(".env must define CVAT_USERNAME and CVAT_PASSWORD")

        from cvat_sdk import make_client

        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        output = (args.out or ROOT / "local" / "quang-day24" / "backups" / f"cvat-{stamp}").resolve()
        with make_client(host, credentials=(username, password)) as client:
            tasks = list(client.tasks.list())
            jobs = list(client.jobs.list())
            print(f"CVAT task count: {len(tasks)}; job count: {len(jobs)}")
            if len(tasks) != args.expected_tasks:
                print(f"WARNING: expected {args.expected_tasks} tasks", file=sys.stderr)
            if len(jobs) != args.expected_jobs:
                print(f"WARNING: expected {args.expected_jobs} jobs", file=sys.stderr)
            if not args.execute:
                print("Dry-run only. No backup request was sent.")
                return 0
            if args.limit is not None:
                if args.limit < 1:
                    raise ValueError("--limit must be >= 1")
                tasks = tasks[:args.limit]

            output.mkdir(parents=True, exist_ok=False)
            manifest = {
                "created_utc": datetime.now(timezone.utc).isoformat(),
                "server_url": host,
                "task_count": len(tasks),
                "job_count": len(jobs),
                "tasks": [],
            }
            for task in tasks:
                safe_name = re.sub(r"[^A-Za-z0-9._-]+", "_", task.name).strip("._")[:60] or "task"
                filename = output / f"task-{task.id}-{safe_name}.zip"
                task.download_backup(filename, location="local")
                if not filename.is_file() or not zipfile.is_zipfile(filename):
                    raise RuntimeError(f"Backup output missing or invalid ZIP for task ID {task.id}")
                with zipfile.ZipFile(filename) as archive:
                    bad_member = archive.testzip()
                    if bad_member:
                        raise RuntimeError(f"Corrupt ZIP member in task ID {task.id}: {bad_member}")
                manifest["tasks"].append({
                    "id": task.id,
                    "name": task.name,
                    "backup": filename.name,
                    "bytes": filename.stat().st_size,
                    "sha256": sha256(filename),
                    "zip_integrity": "ok",
                })
                print(f"Backed up task ID {task.id} ({len(manifest['tasks'])}/{len(tasks)})")
            manifest["backup_count"] = len(manifest["tasks"])
            (output / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                                                   encoding="utf-8")
            print(f"Verified {len(tasks)} task ZIP backups in {output}")
            print("The manifest contains task metadata and hashes only; credentials were not recorded.")
    except Exception as exc:
        # SDK exception text may include request details; keep errors terse and redact credentials.
        message = str(exc)
        for secret in (locals().get("password", ""), locals().get("username", "")):
            if secret:
                message = message.replace(secret, "[redacted]")
        print(f"Backup failed: {type(exc).__name__}: {message}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
