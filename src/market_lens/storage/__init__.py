"""One FIFO worker per application store. SQL stays in the repository."""
from collections.abc import Callable, Iterable
from concurrent.futures import Future, ThreadPoolExecutor
from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path
from typing import TypeVar

import duckdb

T = TypeVar("T")
Connection = duckdb.DuckDBPyConnection
MIGRATIONS = Path(__file__).with_name("migrations")


def _migrate(db: Connection) -> None:
    db.execute("""
        CREATE TABLE IF NOT EXISTS schema_migrations (
            version INTEGER PRIMARY KEY,
            applied_at TIMESTAMPTZ DEFAULT current_timestamp
        )
    """)
    applied = [row[0] for row in db.execute(
        "SELECT version FROM schema_migrations ORDER BY version"
    ).fetchall()]
    files = sorted(MIGRATIONS.glob("*.sql"))
    versions = [int(file.name.split("_")[0]) for file in files]
    if (not files or versions != list(range(1, len(files) + 1))
            or applied != versions[:len(applied)]):
        raise RuntimeError("Niezgodna wersja schematu Market Lens.")
    for version, file in zip(versions, files, strict=True):
        if version not in applied:
            db.execute(file.read_text(encoding="utf-8"))
            db.execute("INSERT INTO schema_migrations(version) VALUES (?)", [version])


@dataclass(frozen=True)
class Series:
    instrument_id: str
    provider: str
    adjustment: str

    def key(self):
        return self.instrument_id, self.provider, self.adjustment


@dataclass(frozen=True)
class Price:
    session: date
    close: Decimal
    currency: str
    fetched_at: datetime
    revision: int


class Store:
    def __init__(self, data_dir: Path):
        data_dir = data_dir.resolve()
        data_dir.mkdir(parents=True, exist_ok=True)
        self.path = data_dir / "market_lens.duckdb"
        self._writer = ThreadPoolExecutor(max_workers=1, thread_name_prefix="market-lens")
        try:
            self._submit(_migrate).result()
        except BaseException:
            self.close()
            raise

    def close(self) -> None:
        self._writer.shutdown(wait=True)

    def _connect(self) -> Connection:
        return duckdb.connect(str(self.path), config={"enable_external_access": False})

    def _submit(self, operation: Callable[[Connection], T]) -> Future[T]:
        # Only trusted repository operations run here. Never wait on this
        # executor from inside an operation.
        def transaction() -> T:
            with self._connect() as db:
                db.begin()
                try:
                    result = operation(db)
                    db.commit()
                    return result
                except BaseException:
                    db.rollback()
                    raise

        return self._writer.submit(transaction)

    def save_prices(self, series: Series, prices: Iterable[Price]) -> Future[None]:
        rows = [(*series.key(), p.session, p.close, p.currency, p.fetched_at, p.revision)
                for p in prices]

        def write(db: Connection) -> None:
            if rows:
                db.executemany("""
                    INSERT INTO daily_prices
                        (instrument_id, provider, adjustment, session_date,
                         close_price, currency, fetched_at, revision)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT (instrument_id, provider, adjustment, session_date)
                    DO UPDATE SET close_price = excluded.close_price,
                                  currency = excluded.currency,
                                  fetched_at = excluded.fetched_at,
                                  revision = excluded.revision
                    WHERE excluded.revision >= daily_prices.revision
                """, rows)

        return self._submit(write)

    def get_prices(self, series: Series, start: date, end: date) -> list[Price]:
        with self._connect() as db:
            rows = db.execute("""
                SELECT session_date, close_price, currency, fetched_at, revision
                FROM daily_prices
                WHERE instrument_id = ? AND provider = ? AND adjustment = ?
                  AND session_date BETWEEN ? AND ?
                ORDER BY session_date
            """, [*series.key(), start, end]).fetchall()
        return [Price(*row) for row in rows]
