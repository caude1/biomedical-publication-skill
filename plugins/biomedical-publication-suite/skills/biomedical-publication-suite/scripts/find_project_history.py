#!/usr/bin/env python3
"""Locate possible project transcripts locally. Output paths and coverage only."""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys


LOCAL_SOURCES = {
    "Codex": (".codex/sessions", ["*.jsonl", "*.jsonl.zst"]),
    "Codex archive": (".codex/archived_sessions", ["*.jsonl", "*.jsonl.zst"]),
    "Claude Code": (".claude/projects", ["*.jsonl"]),
    "Gemini": (".gemini/tmp", ["**/chats/session-*.json", "**/chats/session-*.jsonl"]),
}
for folder in ("antigravity", "antigravity-cli", "antigravity-ide"):
    LOCAL_SOURCES[folder] = (
        f".gemini/{folder}/brain",
        ["transcript*.jsonl", "**/chunks/transcript*/*.jsonl"],
    )


def search(root, patterns, aliases):
    if not root.is_dir():
        return {"status": "unavailable", "matches": []}
    command = ["rg", "--no-config", "--files-with-matches", "--null", "--hidden",
               "--no-ignore", "--fixed-strings", "--ignore-case"]
    gaps = []
    if "*.jsonl.zst" in patterns:
        if shutil.which("zstd"):
            command.append("--search-zip")
        else:
            gaps.append("zstd unavailable, compressed transcripts skipped")
            patterns = [pattern for pattern in patterns if not pattern.endswith(".zst")]
    for pattern in patterns:
        command.extend(["--glob", pattern])
    for alias in aliases:
        command.extend(["-e", alias])
    command.extend(["--", str(root)])
    result = subprocess.run(command, capture_output=True)
    if result.returncode not in (0, 1) or result.stderr:
        gaps.append("search error, some files may be unreadable")
    matches = sorted(os.fsdecode(path) for path in result.stdout.split(b"\0") if path)
    return {"status": "partial" if gaps else "searched", "gaps": gaps, "matches": matches}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local", action="store_true", help="Search known agent transcript folders")
    parser.add_argument("--root", type=Path, action="append", default=[],
                        help="Additional directory containing text exports (repeatable)")
    parser.add_argument("aliases", nargs="+", help="Distinctive project names or paths")
    args = parser.parse_args()
    if not args.local and not args.root:
        parser.error("select --local or provide --root")
    if any(not alias.strip() or "\n" in alias or "\r" in alias for alias in args.aliases):
        parser.error("use nonempty single-line aliases")
    if not shutil.which("rg"):
        parser.error("ripgrep (rg) is required for local discovery")

    report = {}
    if args.local:
        for name, (folder, patterns) in LOCAL_SOURCES.items():
            report[name] = search(Path.home() / folder, patterns, args.aliases)
    for directory in args.root:
        root = directory.expanduser().absolute()
        report[str(root)] = search(root, ["*.txt", "*.md", "*.json", "*.jsonl", "*.jsonl.zst"], args.aliases)
    print(json.dumps(report, indent=2))
    return 0 if all(item["status"] == "searched" for item in report.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
