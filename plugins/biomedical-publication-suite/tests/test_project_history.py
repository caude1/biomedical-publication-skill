"""Exercise local discovery only against isolated synthetic history."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / 'skills/biomedical-publication-suite/scripts'
sys.path.insert(0, str(SCRIPTS))
import find_project_history as history


@unittest.skipUnless(shutil.which("rg"), "local discovery requires ripgrep")
class ProjectHistory(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def record(self, name, label="Harbor Mobility"):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"text": label + " sensitive fixture text"}) + "\n")
        return path

    def test_local_sources_match_aliases_without_outputting_text(self):
        names = {
            "Codex": ".codex/sessions/2026/01/01/rollout.jsonl",
            "Codex archive": ".codex/archived_sessions/rollout.jsonl",
            "Claude Code": ".claude/projects/portfolio/session/subagents/agent.jsonl",
            "Gemini": ".gemini/tmp/portfolio/chats/session-a.json",
            "antigravity-cli": ".gemini/antigravity-cli/brain/session/.system_generated/logs/transcript_full.jsonl",
            "antigravity": ".gemini/antigravity/brain/session/.system_generated/logs/chunks/transcript/0000.jsonl",
            "antigravity-ide": ".gemini/antigravity-ide/brain/session/logs/transcript.jsonl",
        }
        for source, name in names.items():
            label = "OLD.ID" if source == "Claude Code" else "Harbor Mobility"
            self.record(name, label)
        self.record(".claude/projects/portfolio/unrelated.jsonl", "oldXid")
        self.record(".gemini/antigravity/brain/session/private.log")
        self.record(".gemini/tmp/portfolio/other.json")
        result = subprocess.run(
            [sys.executable, history.__file__, "--local", "harbor mobility", "old.id"],
            capture_output=True, text=True, env=dict(os.environ, HOME=str(self.root)),
        )
        self.assertNotIn("sensitive fixture text", result.stdout + result.stderr)
        report = json.loads(result.stdout)
        for source, name in names.items():
            self.assertEqual(report[source]["matches"], [str(self.root / name)])

    def test_exports_and_missing_directory(self):
        file = self.record("folder with spaces/chat.md")
        missing = self.root / "inaccessible"
        result = subprocess.run(
            [sys.executable, history.__file__, "--root", str(self.root), "--root", str(missing), "Harbor"],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 1)
        report = json.loads(result.stdout)
        self.assertEqual(report[str(self.root)]["matches"], [str(file)])
        self.assertEqual(report[str(missing)]["status"], "unavailable")

    @unittest.skipUnless(shutil.which("zstd"), "compressed transcripts require zstd")
    def test_compressed_and_missing_decompressor(self):
        original = self.record("thread.jsonl")
        compressed = self.root / "thread.jsonl.zst"
        subprocess.run(["zstd", "-q", str(original), "-o", str(compressed)], check=True)
        patterns = ["*.jsonl", "*.jsonl.zst"]
        result = history.search(self.root, patterns, ["Harbor"])
        self.assertEqual(result["matches"], [str(original), str(compressed)])
        self.assertEqual(result["status"], "searched")
        with patch.object(history.shutil, "which", return_value=None):
            partial = history.search(self.root, patterns, ["Harbor"])
        self.assertEqual(partial["matches"], [str(original)])
        self.assertEqual(partial["status"], "partial")
