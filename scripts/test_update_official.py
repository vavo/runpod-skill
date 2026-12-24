"""Check that a release can update the current bundle and documentation offline."""

import hashlib
import io
import shutil
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

import update_official as updater


class UpdateTests(unittest.TestCase):
    def test_skip_matching_and_older_tags(self):
        data = (updater.ROOT / "runpod/assets/runpod-official.zip").read_bytes()
        with patch.object(updater, "fetch") as fetch:
            updater.update(updater.bundle_info(data)[0])
            updater.update("v0.0.0")
            with self.assertRaises(ValueError):
                updater.update("v3.0.0-rc.1")
            fetch.assert_not_called()

    def test_update_and_repeat(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(updater.ROOT / "runpod", root / "runpod")
            shutil.copy(updater.ROOT / "README.md", root)
            bundle = root / "runpod/assets/runpod-official.zip"
            current = updater.bundle_info(bundle.read_bytes())[0]
            tag = f"v{updater.version(current)[0] + 1}.0.0"
            data = io.BytesIO()
            with zipfile.ZipFile(data, "w") as archive:
                archive.comment = b"b" * 40
                archive.writestr("LICENSE", "fixture")
                archive.writestr(f"{updater.SKILLS}/runpod/SKILL.md", f'  version: "{tag[1:]}"\n')

            with patch.object(updater, "ROOT", root), patch.object(updater, "fetch", return_value=data.getvalue()) as fetch:
                updater.update(tag)
                updater.update(tag)
                fetch.assert_called_once_with(tag)
            self.assertEqual(bundle.read_bytes(), data.getvalue())
            self.assertIn(hashlib.sha256(data.getvalue()).hexdigest(), (root / "runpod/scripts/runpod_docs.py").read_text())
            self.assertIn(tag, (root / "README.md").read_text())
            self.assertIn(tag[1:], (root / "runpod/references/official.md").read_text())


if __name__ == "__main__":
    unittest.main(buffer=True)
