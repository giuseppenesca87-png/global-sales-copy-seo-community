#!/usr/bin/env python3
"""Install the Community skill for Codex and Claude Code without overwriting user files."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path


NAME = "global-sales-copy-seo-community"
MARKER = ".global-sales-copy-seo-community-install.json"
IGNORED = {MARKER, ".DS_Store", "__pycache__"}


@dataclass(frozen=True)
class Destination:
    runtime: str
    path: Path
    status: str


def tree_digest(root: Path) -> str:
    digest = hashlib.sha256()
    symlinks = [path for path in root.rglob("*") if path.is_symlink()]
    if symlinks:
        relative = symlinks[0].relative_to(root)
        raise ValueError(f"Source or installation contains a symlink: {relative}")
    files = sorted(
        (
            path
            for path in root.rglob("*")
            if path.is_file()
            and path.name not in IGNORED
            and not any(part in IGNORED for part in path.relative_to(root).parts)
        ),
        key=lambda path: path.relative_to(root).as_posix(),
    )
    for path in files:
        relative = path.relative_to(root).as_posix()
        digest.update(relative.encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()


def read_marker(destination: Path) -> dict | None:
    path = destination / MARKER
    if not path.is_file():
        return None
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError):
        return None
    return payload if isinstance(payload, dict) else None


def inspect(runtime: str, destination: Path, source_digest: str) -> Destination:
    if destination.is_symlink():
        return Destination(runtime, destination, "conflict_symlink")
    if not destination.exists():
        return Destination(runtime, destination, "missing")
    if not destination.is_dir():
        return Destination(runtime, destination, "conflict_existing_path")
    marker = read_marker(destination)
    if marker is None or marker.get("managed_by") != f"{NAME}/scripts/install.py":
        return Destination(runtime, destination, "conflict_unmanaged")
    installed_digest = marker.get("installed_digest")
    try:
        current_digest = tree_digest(destination)
    except (OSError, ValueError):
        return Destination(runtime, destination, "conflict_modified")
    if current_digest != installed_digest:
        return Destination(runtime, destination, "conflict_modified")
    if current_digest == source_digest:
        return Destination(runtime, destination, "installed")
    return Destination(runtime, destination, "outdated")


def install_copy(source: Path, destination: Path, source_digest: str) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    staging_root = Path(tempfile.mkdtemp(prefix=f".{NAME}-stage-", dir=destination.parent))
    staged = staging_root / NAME
    backup = destination.with_name(f".{NAME}-backup")
    try:
        shutil.copytree(source, staged)
        marker = {
            "managed_by": f"{NAME}/scripts/install.py",
            "installed_digest": source_digest,
            "source_name": NAME,
        }
        (staged / MARKER).write_text(
            json.dumps(marker, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        if destination.exists():
            if backup.exists():
                raise RuntimeError(f"Backup path already exists: {backup}")
            destination.rename(backup)
            try:
                staged.rename(destination)
            except Exception:
                backup.rename(destination)
                raise
            shutil.rmtree(backup)
        else:
            staged.rename(destination)
    finally:
        if staging_root.exists():
            shutil.rmtree(staging_root)


def parse_args() -> argparse.Namespace:
    project = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description="Install the Community Agent Skill.")
    parser.add_argument("--source", type=Path, default=project / "skill" / NAME)
    parser.add_argument("--home", type=Path, default=Path.home())
    parser.add_argument("--runtime", choices=("both", "codex", "claude"), default="both")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--check", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    source = args.source.expanduser().resolve()
    home = args.home.expanduser().resolve()
    skill_file = source / "SKILL.md"
    if source.name != NAME or not skill_file.is_file():
        print(f"ERROR: invalid source directory: {source}", file=sys.stderr)
        return 1

    try:
        source_digest = tree_digest(source)
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    destinations: list[tuple[str, Path]] = []
    if args.runtime in {"both", "codex"}:
        destinations.append(("Codex", home / ".agents" / "skills" / NAME))
    if args.runtime in {"both", "claude"}:
        destinations.append(("Claude Code", home / ".claude" / "skills" / NAME))

    inspected = [inspect(runtime, path, source_digest) for runtime, path in destinations]
    for item in inspected:
        print(f"{item.runtime}: {item.status} — {item.path}")

    conflicts = [item for item in inspected if item.status.startswith("conflict_")]
    if conflicts:
        print("ERROR: no existing path was overwritten.", file=sys.stderr)
        return 1

    if args.check:
        return 0 if all(item.status == "installed" for item in inspected) else 1
    if args.dry_run:
        return 0

    for item in inspected:
        if item.status in {"missing", "outdated"}:
            install_copy(source, item.path, source_digest)

    final = [inspect(runtime, path, source_digest) for runtime, path in destinations]
    for item in final:
        print(f"{item.runtime}: {item.status} — {item.path}")
    return 0 if all(item.status == "installed" for item in final) else 1


if __name__ == "__main__":
    sys.exit(main())
