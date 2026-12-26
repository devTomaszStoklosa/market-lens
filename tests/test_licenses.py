import re
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class LicenseInventoryTest(unittest.TestCase):
    def test_inventory_matches_locked_packages(self):
        lock = tomllib.loads((ROOT / "uv.lock").read_text(encoding="utf-8"))
        expected = [
            (pkg["name"], pkg["version"])
            for pkg in lock["package"]
            if "virtual" not in pkg["source"]
        ]
        document = (ROOT / "LICENCJE.md").read_text(encoding="utf-8")
        rows = re.findall(
            r"^\| \[([\w.-]+)\]\(https://pypi.org/project/\1/([^/]+)/\) \| \2 \| [^|\n]+ \|$",
            document,
            re.MULTILINE,
        )
        self.assertCountEqual(expected, rows)
