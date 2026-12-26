import os
import sys
import unittest
from contextlib import chdir
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from market_lens.config import Settings


class StartupTest(unittest.TestCase):
    def run_page(self):
        with patch("socket.socket.connect", side_effect=AssertionError("network")) as connect:
            app = AppTest.from_file(str(ROOT / "src/app.py")).run()
            connect.assert_not_called()
        self.assertFalse(app.exception)
        return app.get("iframe")[0].proto.srcdoc

    @patch.dict(os.environ, {}, clear=True)
    def test_rerun_reuses_store(self):
        from market_lens.storage import Store
        with TemporaryDirectory() as tmp, chdir(tmp), patch(
            "market_lens.storage.Store.__init__", autospec=True, side_effect=Store.__init__
        ) as initialize:
            app = AppTest.from_file(str(ROOT / "src/app.py")).run()
            self.assertFalse(app.exception)
            self.assertTrue(Path("data/market_lens.duckdb").is_file())
            app.run()
            self.assertFalse(app.exception)
            initialize.assert_called_once()

    @patch.dict(os.environ, {}, clear=True)
    def test_offline_without_credentials(self):
        with TemporaryDirectory() as tmp, chdir(tmp):
            page = self.run_page()
            self.assertEqual(Settings().data_dir, Path("data"))
            for key in ("EDGAR_IDENTITY", "OLLAMA_MODEL", "PRICE_API_KEY"):
                self.assertIn(key, page)
            self.assertNotIn("MSFT", page)

    @patch.dict(os.environ, {"OLLAMA_MODEL": "private-model"}, clear=True)
    def test_local_settings_stay_private(self):
        with TemporaryDirectory() as tmp, chdir(tmp):
            Path(".env").write_text(
                "PRICE_API_KEY=private-key\nEDGAR_IDENTITY=private-contact\n"
                "MARKET_LENS_DATA_DIR=private-dir\nOLLAMA_MODEL=other\n",
                encoding="utf-8",
            )
            settings = Settings()
            self.assertEqual(settings.ollama_model, "private-model")
            self.assertEqual(settings.data_dir, Path("private-dir"))
            page = self.run_page()
            self.assertNotIn("private-", page + repr(settings))
            for key in ("EDGAR_IDENTITY", "OLLAMA_MODEL", "PRICE_API_KEY"):
                self.assertNotIn(key, page)
