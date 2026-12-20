"""Offline tests for both command-line entry points."""

from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CommandTests(unittest.TestCase):
    def invoke(self, *args):
        return subprocess.run([sys.executable, *args], cwd=ROOT,
                              capture_output=True, text=True, timeout=15)

    def test_help(self):
        for command in (("file-f7w.py",), ("-m", "media_downloader")):
            result = self.invoke(*command, "--help")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("--browser", result.stdout)
            self.assertIn("--idle-seconds", result.stdout)

    def test_missing_url(self):
        result = self.invoke("-m", "media_downloader")
        self.assertEqual(result.returncode, 2)
        self.assertIn("a media URL is required", result.stderr)
