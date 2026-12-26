# Market Lens · co można wydać

Stan na 26 grudnia 2026 r. dla wersji 0.1.0 po [#5](https://github.com/devTomaszStoklosa/market-lens/issues/5). Zakres obejmuje instalację ze źródeł. **Nie wydajemy gotowego instalatora z zależnościami, danymi ani modelem.**

| Scenariusz | Decyzja dla tego wydania |
|---|---|
| Praca lokalna | Użytkownik instaluje zależności przez `uv sync --locked`. Ekran startowy działa bez danych i modelu. Pliki użytkownika pozostają lokalne. |
| Publiczne repozytorium | Publikujemy własne źródła, dokumentację, manifesty, sumy kontrolne i własne przykłady, do których mamy prawa. Nie kopiujemy środowiska, pakietów, cache, kluczy ani dokumentów. |
| Kopia aplikacji dla innych | Repozytorium nie ma pliku LICENSE. [Publiczna widoczność](https://choosealicense.com/no-permission/) nie daje ogólnej zgody na dalszą dystrybucję. Przed przekazaniem paczki potwierdzić prawa do kodu i zasobów oraz decyzję właściciela o licencji. |
| Wagi modelu | Brak wybranego artefaktu. Wykluczamy również kwantyzacje, tokenizery i katalog modeli Ollamy. |
| Udostępnianie cen | Bez wyraźnego prawa do redystrybucji wykluczamy serie, wycinki, eksporty, zrzuty rzeczywistych notowań i publiczne API. Do demonstracji stosować dane syntetyczne. |

## Zależności aplikacji

Wykaz obejmuje również testowy pakiet DuckDB. Zawiera wszystkie zewnętrzne pakiety z [uv.lock](uv.lock). Linki prowadzą do konkretnych wydań. Licencje główne ustalono z METADATA oraz plików licencyjnych instalacji na Linux x86-64, Python 3.12. Dla Jinja2 i itsdangerous potwierdzono trzy klauzule w LICENSE.txt. Licencje składników wewnętrznych wymagają osobnego sprawdzenia dla każdej platformy.

| Pakiet | Wersja | Licencja główna |
|---|---|---|
| [altair](https://pypi.org/project/altair/6.4.0/) | 6.4.0 | BSD-3-Clause |
| [annotated-types](https://pypi.org/project/annotated-types/0.8.0/) | 0.8.0 | MIT |
| [anyio](https://pypi.org/project/anyio/4.16.0/) | 4.16.0 | MIT |
| [attrs](https://pypi.org/project/attrs/26.1.0/) | 26.1.0 | MIT |
| [certifi](https://pypi.org/project/certifi/2026.11.20/) | 2026.11.20 | MPL-2.0 |
| [charset-normalizer](https://pypi.org/project/charset-normalizer/3.5.3/) | 3.5.3 | MIT |
| [click](https://pypi.org/project/click/8.5.1/) | 8.5.1 | BSD-3-Clause |
| [duckdb](https://pypi.org/project/duckdb/2.0.1/) | 2.0.1 | MIT |
| [h11](https://pypi.org/project/h11/0.16.0/) | 0.16.0 | MIT |
| [idna](https://pypi.org/project/idna/3.22/) | 3.22 | BSD-3-Clause |
| [itsdangerous](https://pypi.org/project/itsdangerous/2.2.0/) | 2.2.0 | BSD-3-Clause |
| [jinja2](https://pypi.org/project/jinja2/3.1.6/) | 3.1.6 | BSD-3-Clause |
| [jsonschema](https://pypi.org/project/jsonschema/4.26.0/) | 4.26.0 | MIT |
| [jsonschema-specifications](https://pypi.org/project/jsonschema-specifications/2025.9.1/) | 2025.9.1 | MIT |
| [markupsafe](https://pypi.org/project/markupsafe/3.0.4/) | 3.0.4 | BSD-3-Clause |
| [narwhals](https://pypi.org/project/narwhals/2.31.0/) | 2.31.0 | MIT |
| [numpy](https://pypi.org/project/numpy/2.5.5/) | 2.5.5 | BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0 |
| [packaging](https://pypi.org/project/packaging/26.4/) | 26.4 | Apache-2.0 OR BSD-2-Clause |
| [pandas](https://pypi.org/project/pandas/3.1.2/) | 3.1.2 | BSD-3-Clause |
| [pillow](https://pypi.org/project/pillow/13.0.0/) | 13.0.0 | MIT-CMU |
| [protobuf](https://pypi.org/project/protobuf/7.37.1/) | 7.37.1 | BSD-3-Clause |
| [pyarrow](https://pypi.org/project/pyarrow/26.0.1/) | 26.0.1 | Apache-2.0 |
| [pydantic](https://pypi.org/project/pydantic/2.14.4/) | 2.14.4 | MIT |
| [pydantic-core](https://pypi.org/project/pydantic-core/2.50.5/) | 2.50.5 | MIT |
| [pydantic-settings](https://pypi.org/project/pydantic-settings/2.16.4/) | 2.16.4 | MIT |
| [pydeck](https://pypi.org/project/pydeck/0.9.4/) | 0.9.4 | Apache-2.0 |
| [python-dateutil](https://pypi.org/project/python-dateutil/4.0.0/) | 4.0.0 | BSD-3-Clause |
| [python-dotenv](https://pypi.org/project/python-dotenv/1.2.5/) | 1.2.5 | BSD-3-Clause |
| [python-multipart](https://pypi.org/project/python-multipart/0.0.37/) | 0.0.37 | Apache-2.0 |
| [referencing](https://pypi.org/project/referencing/0.37.0/) | 0.37.0 | MIT |
| [requests](https://pypi.org/project/requests/2.34.2/) | 2.34.2 | Apache-2.0 |
| [rpds-py](https://pypi.org/project/rpds-py/2026.12.2/) | 2026.12.2 | MIT |
| [starlette](https://pypi.org/project/starlette/1.11.2/) | 1.11.2 | BSD-3-Clause |
| [streamlit](https://pypi.org/project/streamlit/1.69.0/) | 1.69.0 | Apache-2.0 |
| [typing-extensions](https://pypi.org/project/typing-extensions/4.16.0/) | 4.16.0 | PSF-2.0 |
| [typing-inspection](https://pypi.org/project/typing-inspection/0.4.5/) | 0.4.5 | MIT |
| [tzdata](https://pypi.org/project/tzdata/2026.6/) | 2026.6 | Apache-2.0 |
| [urllib3](https://pypi.org/project/urllib3/2.8.1/) | 2.8.1 | MIT |
| [uvicorn](https://pypi.org/project/uvicorn/0.58.0/) | 0.58.0 | BSD-3-Clause |
| [watchdog](https://pypi.org/project/watchdog/7.1.1/) | 7.1.1 | Apache-2.0 |
| [websockets](https://pypi.org/project/websockets/17.4/) | 17.4 | BSD-3-Clause |

### Co dołączyć, jeśli w przyszłości przekażemy kopie

- [MIT](https://opensource.org/license/mit) i [MIT-CMU](https://spdx.org/licenses/MIT-CMU.html) — zachować właściwe dla pakietu informacje o prawach, zezwolenie i wyłączenia odpowiedzialności. Dla Pillow zachować również warunki dotyczące używania nazw.
- [BSD-3-Clause](https://opensource.org/license/bsd-3-clause) i [BSD-2-Clause](https://opensource.org/license/bsd-2-clause) — zachować informacje o prawach, warunki i wyłączenia odpowiedzialności w źródłach, a przy binariach w materiałach dystrybucji. Wariant trzyklauzulowy ogranicza wykorzystywanie nazw autorów do promocji. Dla packaging można wybrać wariant BSD-2-Clause.
- [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) — przekazać licencję, zachować właściwe noty i treść dotyczącą dołączonych składników z NOTICE, oznaczyć zmienione pliki. Sprawdzić zwłaszcza NOTICE w requests i PyArrow oraz [licencję Streamlit](https://github.com/streamlit/streamlit/blob/develop/LICENSE) i zasoby frontendowe konkretnego wydania.
- [MPL-2.0](https://www.mozilla.org/en-US/MPL/2.0/FAQ/) — dla certifi zachować noty i licencję. Przy przekazaniu postaci wykonywalnej zapewnić odbiorcom dostęp do odpowiadających źródeł objętych MPL wraz ze zmianami i wskazać sposób uzyskania. Pozostawiamy instalację użytkownikowi.
- [PSF-2.0](https://spdx.org/licenses/PSF-2.0.html) — dla typing-extensions zachować licencję i informacje o prawach, a przy dystrybucji wersji pochodnej krótko opisać zmiany. [Python 3.12](https://docs.python.org/3.12/license.html) i [uv](https://github.com/astral-sh/uv#license) instaluje użytkownik.
- NumPy — spełnić łącznie warunki odpowiednich składników. [Zlib](https://spdx.org/licenses/Zlib.html) wymaga zachowania noty w źródłach i oznaczenia zmian, zakazuje błędnego przypisywania autorstwa. Dla [0BSD](https://spdx.org/licenses/0BSD.html) i [CC0](https://creativecommons.org/publicdomain/zero/1.0/) zachowujemy pochodzenie. Sprawdzony wheel zawiera też OpenBLAS, LAPACK i libgfortran z [wyjątkiem GCC](https://www.gnu.org/licenses/gcc-exception-3.1.html). Przed dystrybucją sprawdzić zakres wyjątku i obowiązki dla samych bibliotek.
- Pełne teksty i noty zebrać z faktycznie wydawanych plików, także bibliotek natywnych Pillow, zasobów pydeck, pandas i PyArrow. Brak potwierdzenia warunków dowolnego składnika blokuje włączenie całej zależnej paczki. Alternatywą jest instalacja z manifestu bez przekazywania kopii.

## Model lokalny

[Próba #4](https://github.com/devTomaszStoklosa/market-lens/issues/4) pozostaje otwarta. Wersja Ollamy i model nie są przypięte. Pole OLLAMA_MODEL służy wyłącznie do konfiguracji. [MIT dla kodu Ollamy](https://github.com/ollama/ollama/blob/main/LICENSE) wymaga zachowania informacji o prawach i licencji przy kopiowaniu. Warunki wag sprawdzamy oddzielnie.

Do oceny można użyć [Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE) z licencją Apache-2.0. To kandydat bez potwierdzonego wyniku próby. Przed użyciem porównać źródło, rewizję, tag, digest i licencję pobranej wersji z kartą modelu. Wpisać tutaj wynik #4 oraz wersję silnika. Przed dołączeniem wag sprawdzić także warunki konwersji, tokenizera i dodatkowych plików, zachować licencję, noty i opis zmian. Do tego czasu wydanie działa bez modelu.

## Dane i narzędzia próbne poza uv.lock

| Źródło | Zakres i decyzja |
|---|---|
| [Lokalny CSV](CENY.md) | Przed importem potwierdzić prawo zapisu i wyświetlania. Zachować dostawcę, wersję lub datę pobrania, walutę, korektę, wymagane oznaczenie źródła i termin usunięcia. Bez potwierdzenia pominąć import. |
| [openbb-yfinance 2.1.0](https://pypi.org/project/openbb-yfinance/2.1.0/) | [AGPL-3.0-only](https://www.gnu.org/licenses/agpl-3.0.html). Wykluczony z aplikacji. Przed integracją ocenić obowiązki udostępnienia odpowiednich źródeł, także przy zdalnym dostępie do zmodyfikowanego programu. [Warunki Yahoo](https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html) wymagają osobnej weryfikacji praw do danych. Pozostajemy przy CSV. |
| [bokeh-sampledata 2026.3](https://pypi.org/project/bokeh-sampledata/2026.3/) i [exchange-calendars 4.13.4](https://pypi.org/project/exchange-calendars/4.13.4/) | Odpowiednio BSD-3-Clause i Apache-2.0 dla kodu. Próba #2 obejmowała [WIKI](https://data.nasdaq.com/databases/WIKIP) z 2011 r. oraz [katalog NMS](https://github.com/JerBouma/FinanceDatabase/tree/03b106a0ed9a6bf3ed72981bc5b92d7f9e5f9afb). Bez niezależnej weryfikacji praw do tych zbiorów publikujemy tylko procedurę i wyniki kontroli. |
| [edgartools 6.7.0](https://pypi.org/project/edgartools/6.7.0/) i [SEC EDGAR](https://www.sec.gov/os/accessing-edgar-data) | MIT dla kodu. Dla raportów 10-K MSFT i AAPL FY2024 zachować emitenta, accession, okres i link do sekcji według [EDGAR.md](EDGAR.md). Identyfikować klienta, utrzymywać łączny limit 10 żądań/s na użytkownika i wycofać się przy 429. W paczce tylko odnośniki i identyfikatory. Treść, grafiki i załączniki emitentów wymagają oddzielnej oceny. |
| Prywatne PDF i eksporty | Przetwarzać lokalnie w granicach praw użytkownika. Nie dołączać dokumentów, indeksów, rozmów, cytatów ani kopii wyników do dystrybucji. Do testów używać własnych fikcyjnych materiałów. |

## Kontrola przed wydaniem

1. Po każdej zmianie zależności uruchomić `uv sync --locked` oraz `uv run --offline --locked python scripts/run_offline.py`. Test porównuje nazwy i wersje. Treść licencji sprawdzić ręcznie w nowych artefaktach.
2. Dla każdej nowej biblioteki, usługi, wersji modelu lub zbioru danych zapisać źródło, wersję, warunki, noty i zakres zgody. Dotyczy to również planowanych narzędzi z [architektury](ARCHITEKTURA.md).
3. Zbudować listę plików wydania i sprawdzić ją względem tabel powyżej. Wstrzymać publikację paczki, jeśli brakuje potwierdzenia praw, wymaganych not lub źródeł. Ten dokument nie nadaje licencji projektowi.
