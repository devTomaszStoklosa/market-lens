import sys
import unittest
from datetime import UTC, date, datetime
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Event
from unittest.mock import patch

import duckdb

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from market_lens.storage import Series, Price, Store, MIGRATIONS

SERIES = Series("DEMO", "fixture", "raw")
START = date(2026, 1, 1)
END = date(2026, 1, 31)


def price(day, close, revision=1):
    return Price(date(2026, 1, day), Decimal(close), "USD",
                 datetime(2026, 2, 1, tzinfo=UTC), revision)


class StorageTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.directory = Path(tmp.name)
        self.store = self.open_store()

    def open_store(self):
        store = Store(self.directory)
        self.addCleanup(store.close)
        return store

    def test_restart_preserves_data_and_migration_history(self):
        row = price(2, 45)
        self.store.save_prices(SERIES, [row]).result(timeout=10)
        self.store.close()
        with duckdb.connect(str(self.store.path)) as db:
            before = db.execute("SELECT * FROM schema_migrations ORDER BY version").fetchall()
        self.assertEqual(before[0][0], 1)
        reopened = self.open_store()
        self.assertEqual(reopened.get_prices(SERIES, START, END), [row])
        with duckdb.connect(str(reopened.path)) as db:
            self.assertEqual(before, db.execute(
                "SELECT * FROM schema_migrations ORDER BY version"
            ).fetchall())

    def test_failed_migration_rolls_back_schema_and_version(self):
        self.store.close()
        folder = self.directory / "migrations"
        folder.mkdir()
        for file in MIGRATIONS.glob("*.sql"):
            (folder / file.name).write_bytes(file.read_bytes())
        version = len(list(folder.glob("*.sql"))) + 1
        (folder / f"{version:03}_broken.sql").write_text(
            "CREATE TABLE partial(id INT); SELECT * FROM absent_table;", encoding="utf-8"
        )
        with patch("market_lens.storage.MIGRATIONS", folder):
            with self.assertRaises(duckdb.Error):
                self.open_store()
        with duckdb.connect(str(self.store.path)) as db:
            self.assertNotIn(("partial",), db.execute("SHOW TABLES").fetchall())
            self.assertEqual(db.execute("SELECT max(version) FROM schema_migrations").fetchone(),
                             (version - 1,))

    def test_bad_batch_rolls_back_overwrite_and_insert_then_worker_continues(self):
        original = price(2, 45)
        self.store.save_prices(SERIES, [original]).result(timeout=10)
        failed = self.store.save_prices(SERIES, [price(2, 99, 2), price(5, 50), price(6, -1)])
        next_row = price(7, 51)
        following = self.store.save_prices(SERIES, [next_row])
        with self.assertRaises(duckdb.ConstraintException):
            failed.result(timeout=10)
        following.result(timeout=10)
        self.assertEqual(self.store.get_prices(SERIES, START, END), [original, next_row])

    def test_reader_sees_committed_snapshot_and_second_writer_waits(self):
        original = price(2, 45)
        self.store.save_prices(SERIES, [original]).result(timeout=10)
        changed, release, second_started = Event(), Event(), Event()

        def first(db):
            db.execute("UPDATE daily_prices SET close_price = 55")
            changed.set()
            if not release.wait(10):
                raise TimeoutError("reader")

        def second(db):
            second_started.set()
            return db.execute("SELECT close_price FROM daily_prices").fetchone()[0]

        pending = self.store._submit(first)
        try:
            self.assertTrue(changed.wait(10))
            queued = self.store._submit(second)
            self.assertEqual(self.store.get_prices(SERIES, START, END), [original])
            self.assertFalse(second_started.is_set())
        finally:
            release.set()
        pending.result(timeout=10)
        self.assertEqual(queued.result(timeout=10), 55)

    def test_read_scopes_and_revision_order(self):
        self.store.save_prices(SERIES, [price(5, 50, 2), price(2, 45)]).result(timeout=10)
        self.store.save_prices(SERIES, [price(5, 12, 1)]).result(timeout=10)
        self.assertEqual(self.store.get_prices(SERIES, START, END), [price(2, 45), price(5, 50, 2)])
        self.assertEqual(self.store.get_prices(SERIES, START, date(2026, 1, 2)), [price(2, 45)])
        for series in (Series("DEMO' OR TRUE --", "fixture", "raw"),
                       Series("DEMO", "other", "raw"), Series("DEMO", "fixture", "split")):
            self.assertEqual(self.store.get_prices(series, START, END), [])
