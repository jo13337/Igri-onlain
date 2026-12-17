import test_site as t
import unittest
from pathlib import Path
import host, tempfile, shutil
from unittest.mock import patch


class Backups(unittest.TestCase):
    def test_restore(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            d = base / "data"
            from core import data

            shutil.copytree(data, d, ignore=shutil.ignore_patterns("*.log*"))
            with patch.object(host, "data", d), patch.object(
                host, "copies", base / "backups"
            ), patch.object(host, "root", base):
                (d / "avatar").write_text("old")
                src = host.backup()
                (d / "avatar").write_text("new")
                host.restore(src)
                self.assertEqual((d / "avatar").read_text(), "old")
