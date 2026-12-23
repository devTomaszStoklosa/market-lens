# Źródło cen dziennych · decyzja z 23.12.2026

W MVP importujemy lokalny CSV. Dla własnego pliku użytkownik musi mieć prawo
do lokalnego przechowywania i wyświetlania. Zachowujemy źródło, walutę,
rodzaj korekty i termin retencji. Bez potwierdzenia tych praw nie importujemy.
Usuwamy dane po upływie zgody. Bez osobnej licencji nie publikujemy pliku,
nie udostępniamy notowań ani nie dołączamy ich do eksportu. Jeśli API wymaga
płatnej umowy, pozostajemy przy CSV.

## Ocena API

[OpenBB yfinance 2.1.0](https://pypi.org/project/openbb-yfinance/2.1.0/)
udostępnia dzienne ceny Yahoo Finance bez klucza ani opłaty za adapter.
W pakiecie sprawdzono modele w openbb_yfinance/models/equity_historical.py.
Domyślny zakres to rok, można podać daty początku i końca. Domyślna korekta
splits_only uwzględnia splity, splits_and_dividends również dywidendy.
Nie mieszamy tych serii z ceną surową. Brak gwarantowanego zakresu historii
i liczbowego limitu zapytań w sprawdzonych materiałach. Nie zakładamy
nielimitowanego dostępu.

[Autorzy yfinance](https://github.com/ranaroussi/yfinance#readme) wskazują
użytek osobisty. [Warunki Yahoo](https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html)
i ewentualny koszt licencji na trwałą kopię wymagają potwierdzenia przed
włączeniem API. Nie testowano połączenia produkcyjnego.

## Dowód dla CSV

[Próbka Bokeh 2026.3](https://pypi.org/project/bokeh-sampledata/2026.3/)
w module stocks.py opisuje [Quandl WIKI](https://data.nasdaq.com/databases/WIKIP)
jako domenę publiczną z prawem redystrybucji. Archiwum kończy się
1 marca 2013. Do próby wybrano pełny rok 2011 i surowe Close.
Adj Close zawiera także późniejsze korekty splitów i dywidend.
Plik nie ma kolumny waluty. USD potwierdzono po symbolu w katalogu
Nasdaq FinanceDatabase, bez przeliczania cen.

W osobnym środowisku Python z katalogu repozytorium wykonaj

```sh
python -m pip install bokeh-sampledata==2026.3 exchange-calendars==4.13.4
curl -fsSL https://raw.githubusercontent.com/JerBouma/FinanceDatabase/03b106a0ed9a6bf3ed72981bc5b92d7f9e5f9afb/database/equities/NMS.csv -o /tmp/NMS.csv
python scripts/check_price_sample.py /tmp/NMS.csv
```

Wynik dla kalendarza NASDAQ z exchange-calendars

```text
AAPL USD 252 2011-01-03 2011-12-30
MSFT USD 252 2011-01-03 2011-12-30
```

Obie serie mają dokładnie oczekiwane daty, bez duplikatów i z dodatnimi,
skończonymi cenami zamknięcia. Test dotyczy archiwum, dostępność ostatnich
12 miesięcy zależy od pliku użytkownika.
