import os
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock

import duckdb


class OfflineTest(unittest.TestCase):
    def test_synthetic_price_round_trip(self):
        prices = Mock(return_value=[("DEMO", 1250)])
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "prices.duckdb"
            with duckdb.connect(str(path), config={"enable_external_access": False}) as db:
                db.execute("CREATE TABLE prices(symbol VARCHAR, cents INTEGER)")
                db.executemany("INSERT INTO prices VALUES (?, ?)", prices("DEMO"))
            prices.assert_called_once_with("DEMO")
            with duckdb.connect(str(path), read_only=True) as db:
                self.assertEqual(db.execute("SELECT * FROM prices").fetchall(), [("DEMO", 1250)])
        self.assertFalse(path.exists())

    def test_failure_is_identified_without_private_output(self):
        runner = Path(__file__).resolve().parents[1] / "scripts/run_offline.py"
        probe = subprocess.run(
            [sys.executable, str(runner), "--probe-failure"],
            env={**os.environ, "PRICE_API_KEY": "synthetic-private-key"},
            capture_output=True,
            text=True,
            timeout=15,
        )
        self.assertEqual(probe.returncode, 1)
        self.assertIn("FailureProbe.test_controlled_failure", probe.stdout)
        self.assertNotIn("synthetic-private", probe.stdout + probe.stderr)
