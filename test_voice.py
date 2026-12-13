import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts import analyze_corpus as corpus


class VoiceTests(unittest.TestCase):
    def test_separator_precedence(self):
        self.assertEqual(corpus.split_samples(" A\n\nB\n---\n C\n===\n "), ["A\n\nB", "C"])

    def test_fallbacks(self):
        self.assertEqual(corpus.split_samples(" A\nB\n\n C "), ["A\nB", "C"])
        self.assertEqual(corpus.split_samples(" A\n B \n "), ["A", "B"])
        self.assertEqual(corpus.split_samples("  \n---\n\t"), [])

    def test_openers(self):
        self.assertEqual(corpus.sentence_openers(["... Cat runs! Cat sleeps.", "??", "Bird"]),
                         ([("cat", 2)], 3))

    def test_report(self):
        result = subprocess.run(
            [sys.executable, "scripts/analyze_corpus.py", "-"],
            input="The Blue bird flies! " * 3, text=True, capture_output=True, check=True,
        )
        self.assertIn("blue×3, bird×3, flies×3", result.stdout)
        self.assertNotIn("the×3", result.stdout)
        self.assertIn("«blue bird flies» — 3", result.stdout)
        self.assertNotIn("«bird flies» —", result.stdout)

    def test_export_to_samples(self):
        messages = [
            {"type": "message", "from": "A", "text": ["a", {"text": "bc"}]},
            {"type": "message", "from": "A", "text": "abc", "forwarded_from": "B"},
            {"type": "message", "from": "A", "text": "https://example.org"},
            {"type": "message", "from": "A", "text": "def"},
        ]
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "input.json"
            path.write_text(json.dumps({"messages": messages}), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "scripts/extract_telegram.py", str(path),
                 "--from", "A", "--min-len", "3"],
                text=True, capture_output=True, check=True,
            )
        self.assertEqual(result.stdout, "abc\n---\ndef\n")
        self.assertEqual(corpus.split_samples(result.stdout), ["abc", "def"])
