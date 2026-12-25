# EDGAR — weryfikacja raportów pilotażowych

25 grudnia 2026 r. pobrano przez edgartools 6.7.0 dwa formularze 10-K za FY2024. Ten sam rocznik pozwala sprawdzić dane porównawcze FY2023 w każdym dokumencie.

## Dostęp

Według [zasad SEC](https://www.sec.gov/os/accessing-edgar-data) sprawdzonych 25 grudnia 2026 r. klient automatyczny musi deklarować w nagłówku `User-Agent` nazwę organizacji i kontaktowy adres e-mail administratora. Limit wynosi łącznie 10 żądań na sekundę na użytkownika ze wszystkich maszyn. Przy HTTP 429 wstrzymujemy pobieranie i zwiększamy odstępy między próbami.

W edgartools ustaw lokalnie `EDGAR_IDENTITY` w formacie „Nazwa organizacji adres-email”. Użyj zapisu ASCII nazwy, ponieważ klient HTTP odrzuca polskie znaki w nagłówku. Nie zapisuj wartości w repozytorium ani w logach.

## Emitenci i źródła

| Ticker | Nazwa SEC | CIK | 10-K (accession number) | Komentarz zarządu (MD&A) |
|---|---|---|---|---|
| MSFT | MICROSOFT CORP | 0000789019 | [0000950170-24-087843][ms] | [Part II, Item 7][ms7] |
| AAPL | Apple Inc. | 0000320193 | [0000320193-24-000123][ap] | [Part II, Item 7][ap7] |

[ms]: https://www.sec.gov/Archives/edgar/data/789019/000095017024087843/msft-20240630.htm
[ms7]: https://www.sec.gov/Archives/edgar/data/789019/000095017024087843/msft-20240630.htm#item_7_managements_discussion_analysis_f
[ap]: https://www.sec.gov/Archives/edgar/data/320193/000032019324000123/aapl-20240928.htm
[ap7]: https://www.sec.gov/Archives/edgar/data/320193/000032019324000123/aapl-20240928.htm#i7bfbfbe54b9647b1b4ba4ff4e0aba09d_94

## Part II, Item 8 — skonsolidowany rachunek wyników

Kwoty GAAP w mln USD. Microsoft kończy rok 30 czerwca. Apple zakończył FY2024 28 września 2024 r., a FY2023 30 września 2023 r.

| Raport | Pozycja | FY2024 | FY2023 |
|---|---|---:|---:|
| [MSFT][ms] | Total revenue | 245 122 | 211 915 |
| [MSFT][ms] | Operating income | 109 433 | 88 523 |
| [AAPL][ap] | Total net sales | 391 035 | 383 285 |
| [AAPL][ap] | Operating income | 123 216 | 114 301 |

Aby powtórzyć kontrolę, sprawdź nazwę i ticker w `Company(cik)`. Z `get_filings(form="10-K", filing_date="2024-01-01:2024-12-31")` wybierz raport po dacie końca okresu i porównaj `accession_no` z tabelą. W treści z `filing.html()` sprawdź dwie pierwsze kolumny roczne dla znaczników iXBRL `us-gaap:RevenueFromContractWithCustomerExcludingAssessedTax` (przychody) i `us-gaap:OperatingIncomeLoss` (wynik operacyjny). W MSFT pomiń wiersz „Adjusted operating income” w MD&A.
