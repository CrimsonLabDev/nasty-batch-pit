"""Platform hints and one real image strip. No window, no ffmpeg required."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from PIL import Image

import image_batch


class HintTests(unittest.TestCase):
    def test_windows_hint(self) -> None:
        with mock.patch.object(image_batch.sys, "platform", "win32"):
            text = image_batch.ffmpeg_install_hint()
        self.assertIn("PATH", text)

    def test_macos_hint(self) -> None:
        with mock.patch.object(image_batch.sys, "platform", "darwin"):
            text = image_batch.ffmpeg_install_hint()
        self.assertIn("brew install ffmpeg", text)

    def test_linux_hint(self) -> None:
        with mock.patch.object(image_batch.sys, "platform", "linux"):
            text = image_batch.ffmpeg_install_hint()
        self.assertIn("apt install ffmpeg", text)


class StripTests(unittest.TestCase):
    def test_strip_one_png(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            src = Path(raw) / "in"
            dst = Path(raw) / "out"
            src.mkdir()
            Image.new("RGB", (2, 2), "red").save(src / "a.png")
            processed, errors = image_batch.strip_metadata(
                str(src), str(dst), log_func=lambda _msg: None
            )
            self.assertEqual((processed, errors), (1, 0))
            self.assertTrue((dst / "a.png").is_file())


if __name__ == "__main__":
    unittest.main()
