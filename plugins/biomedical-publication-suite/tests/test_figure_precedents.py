"""Offline tests for metadata-only figure discovery."""
import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import call, patch

SCRIPT = Path(__file__).resolve().parents[1] / "skills/biomedical-publication-suite/scripts/figure_precedents.py"
spec = importlib.util.spec_from_file_location("figure_precedents", SCRIPT)
gallery = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gallery)

INDEX = {"topics": [{"slug": "clinical", "label": "Clinical", "total": 72, "url": "https://example.org"}]}
FIGURE = {
    "sec": "hero", "fig": "Fig. 1", "j": "Example Journal", "y": 2025, "pat": "pipeline",
    "title": "Synthetic study", "doi": "10.1234/abc", "page": gallery.GALLERY + "#fig=test",
    "img": "https://example.org/image", "tags": ["cohort"], "pal": ["#13589b"],
}
TOPIC = {
    "topic": "clinical", "total_matches": 72, "hero_matches": 30, "result_matches": 42,
    "items": [
        FIGURE,
        {**FIGURE, "doi": "10.1234/ABC", "sec": "results", "fig": "Fig. 2"},
        {"sec": "results", "title": "Second study", "cap": "Example marker", "page": "https://example.org"},
    ],
}


def stream(doc):
    return io.BytesIO(json.dumps(doc).encode())


class GalleryTests(unittest.TestCase):
    def setUp(self):
        patcher = patch.object(gallery.urllib.request, "build_opener")
        self.build = patcher.start()
        self.addCleanup(patcher.stop)
        self.request = self.build.return_value.open

    def output(self, *args):
        with contextlib.redirect_stdout(io.StringIO()) as output:
            gallery.main(args)
        return json.loads(output.getvalue())

    def rejected(self, *args):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as exit:
            gallery.main(args)
        self.assertEqual(exit.exception.code, 2)

    def test_offline_diversity_and_capped_coverage(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "topic.json"
            path.write_text(json.dumps(TOPIC))
            data = self.output("--input", str(path), "--limit", "2")
        self.build.assert_not_called()
        self.assertIn("No images inspected", data["scope"])
        self.assertEqual(data["coverage"], {
            "topic_matches": 72, "section_matches": 72, "sample_size": 3,
            "sample_capped": True, "sample_matches": 3, "shown": 2,
        })
        first, second = data["items"]
        self.assertEqual(first["gallery"], FIGURE["page"])
        self.assertNotIn("img", first)
        self.assertEqual(first["gallery_palette"], ["#13589b"])
        self.assertIsNone(second["gallery_palette"])
        self.assertEqual(second["paper"], "Second study")
        for field in ("doi", "year", "journal", "figure", "gallery", "tags"):
            self.assertIsNone(second[field])

    def test_local_filter_sends_only_public_paths(self):
        self.request.side_effect = [stream(INDEX), stream(TOPIC)]
        data = self.output("--topic", "clinical", "--section", "results", "--contains", "MARKER")
        self.assertEqual(self.request.call_args_list, [
            call(gallery.SEARCH + "topics.json", timeout=12),
            call(gallery.SEARCH + "topics/clinical.json", timeout=12),
        ])
        self.assertEqual(data["coverage"]["section_matches"], 42)
        self.assertEqual([row["paper"] for row in data["items"]], ["Second study"])

    def test_missing_counts_and_empty_filter_match_remain_distinct(self):
        self.request.side_effect = [stream(INDEX), stream({"topic": "clinical", "items": [FIGURE]})]
        data = self.output("--topic", "clinical", "--contains", "gallery")
        self.assertEqual(data["items"], [])
        self.assertIsNone(data["coverage"]["topic_matches"])
        self.assertIsNone(data["coverage"]["sample_capped"])
        self.assertEqual(data["coverage"]["sample_matches"], 0)

    def test_repeated_papers_follow_distinct_papers_and_section_filter(self):
        self.request.side_effect = [stream(INDEX), stream(TOPIC), stream(INDEX), stream(TOPIC)]
        data = self.output("--topic", "clinical")
        self.assertEqual([item["figure"] for item in data["items"]], ["Fig. 1", None, "Fig. 2"])
        data = self.output("--topic", "clinical", "--section", "hero")
        self.assertEqual([item["figure"] for item in data["items"]], ["Fig. 1"])

    def test_list_topics_and_unknown_slug_stop_at_public_index(self):
        self.request.side_effect = [stream(INDEX), stream(INDEX)]
        rows = self.output("--list-topics", "--contains", "Clin")
        self.assertEqual(rows[0]["slug"], "clinical")
        self.assertNotIn("url", rows[0])
        self.rejected("--topic", "unlisted")
        self.assertEqual(self.request.call_args_list, [call(gallery.SEARCH + "topics.json", timeout=12)] * 2)

    def test_invalid_arguments_never_connect(self):
        for slug in ("", "../secret", "x?y", "https://example.org", "two words"):
            self.rejected("--topic", slug)
        self.rejected("--topic", "clinical", "--limit", "0")
        self.rejected("--topic", "clinical", "--input", "saved.json")
        self.rejected("--topic", "clinical", "--section", "unknown")
        self.build.assert_not_called()

    def test_bad_offline_files_never_fall_back_to_network(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "topic.json"
            self.rejected("--input", str(path))
            for doc in (INDEX, [], {**TOPIC, "returned": 19}, {**TOPIC, "items": [{"sec": "hero", "doi": 42}]}):
                path.write_text(json.dumps(doc))
                self.rejected("--input", str(path))
        self.build.assert_not_called()

    def test_network_error_redirect_and_wrong_response(self):
        self.request.side_effect = [TimeoutError(), io.BytesIO(b"<html>"), stream(INDEX),
                                    stream({**TOPIC, "topic": "other"})]
        for _ in range(3):
            self.rejected("--topic", "clinical")
        handler = self.build.call_args.args[0]
        with self.assertRaisesRegex(ValueError, "redirect"):
            handler.redirect_request(None, None, 302, "", {}, "https://example.org")


if __name__ == "__main__":
    unittest.main()
