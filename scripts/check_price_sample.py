"""Verify the 2011 pilot sample without persisting price data."""

import csv
import gzip
import sys
from importlib.resources import files
from math import isfinite

import exchange_calendars as calendars


def check(metadata):
    calendar = calendars.get_calendar("NASDAQ", start="2010-12-01", end="2012-01-31")
    expected = set(calendar.sessions_in_range("2011-01-01", "2011-12-31").strftime("%Y-%m-%d"))
    dates = {"AAPL": set(), "MSFT": set()}
    with open(metadata, encoding="utf-8", newline="") as source:
        currencies = {row["symbol"]: row["currency"] for row in csv.DictReader(source)}
    sample = files("bokeh_sampledata").joinpath("_data", "stocks.csv.gz")
    with gzip.open(sample, "rt", newline="") as source:
        for row in csv.DictReader(source):
            symbol, day = row["Ticker"], row["Date"]
            if symbol not in dates or not day.startswith("2011-"):
                continue
            close = float(row["Close"])
            if day in dates[symbol] or not isfinite(close) or close <= 0:
                raise ValueError(f"{symbol} {day}: duplicate session or invalid close")
            dates[symbol].add(day)
    for symbol, days in dates.items():
        if currencies.get(symbol) != "USD" or days != expected:
            raise ValueError((symbol, currencies.get(symbol), sorted(days ^ expected)))
        print(symbol, currencies[symbol], len(days), min(days), max(days))


if __name__ == "__main__":
    check(sys.argv[1])
