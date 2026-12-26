# Market Lens

Projekt lokalnego terminala do analizy amerykańskich spółek giełdowych, inspirowany [wpisem @rvaniaaaa](https://x.com/rvaniaaaa/status/2135500112646263200). Działa ekran konfiguracji. Poniższy scenariusz analizy opisuje docelowe MVP.

## Start lokalny

Zainstaluj uv i uruchom polecenia z katalogu głównego klonu. Projekt używa Pythona 3.12. Pierwsza instalacja wymaga dostępu do pakietów.

```sh
uv sync --locked
uv run --offline --locked streamlit run src/app.py
```

Otwórz http://127.0.0.1:8501. Serwer nasłuchuje na interfejsie lokalnym. Zatrzymasz go przez Ctrl+C. Ekran startowy działa bez kluczy, pobierania danych i uruchamiania Ollamy.

Opcjonalnie skopiuj [.env.example](.env.example) do nowego pliku `.env` i uzupełnij wybrane pola. Zmienne środowiskowe mają pierwszeństwo. Po zmianie uruchom aplikację ponownie. Ekran pokazuje obecność ustawień, nie sprawdza działania usług. Dane trzymaj w `data/` albo poza repozytorium. Nie publikuj pliku `.env`, danych ani logów.

### Lokalna baza

Przy pierwszym uruchomieniu aplikacja tworzy `market_lens.duckdb` w katalogu `MARKET_LENS_DATA_DIR` (domyślnie `data/`). Proces Streamlit współdzieli jeden magazyn na katalog. Nie otwieraj tego samego pliku w drugiej instancji aplikacji. Przed aktualizacją zatrzymaj aplikację i wykonaj kopię katalogu danych.

Moduł [storage](src/market_lens/storage/) stosuje kolejne pliki SQL z katalogu `migrations` i zapisuje numery w `schema_migrations`. Dodawaj nowe migracje z kolejnym numerem, bez edycji wykonanych skryptów. Błąd wycofuje całą aktualizację.

Adapter przygotowuje partię poza transakcją. `store.save_prices(series, prices)` zwraca Future. Dopiero pomyślny powrót z `future.result()` potwierdza zatwierdzenie. Widoki i narzędzia agenta pobierają ostatnio zatwierdzone ceny przez `store.get_prices(series, start, end)` z obiema datami włącznie. Rewizja chroni dany dzień przed nadpisaniem starszą wersją. Własny magazyn poza Streamlit zamknij przez `store.close()`, aby poczekać na kolejkę. Oczekujące zadania są w pamięci procesu. Odzyskiwanie importów po przerwaniu procesu opisuje [#46](https://github.com/devTomaszStoklosa/market-lens/issues/46).

### Sprawdzenie po instalacji

```sh
uv run --offline --locked python scripts/run_offline.py
```

Po instalacji przez `uv sync --locked` ta sama komenda sprawdza aplikację i automatyzację backlogu lokalnie oraz w [CI dla PR](.github/workflows/offline.yml). Instalacja może wymagać sieci. Testy działają w tymczasowym katalogu, z wyczyszczonym środowiskiem i blokadą typowych połączeń przez gniazda Pythona. Test DuckDB korzysta z osobnego pliku i fikcyjnego dostawcy cen. Blokada nie izoluje kodu natywnego ani procesów potomnych.

Aby sprawdzić raportowanie błędu, dodaj `--probe-failure` do komendy. Uruchomi się tylko kontrolowany przypadek `FailureProbe.test_controlled_failure` z kodem wyjścia 1. Raport pomija treść wyjątków i standardowe wyjście testów. Używaj stałych nazw przypadków bez danych użytkownika.

Próby z rzeczywistymi danymi lub modelem uruchamiaj osobno, poza katalogami testów, zgodnie z [CENY.md](CENY.md) i [EDGAR.md](EDGAR.md). CI nie wymaga kluczy ani Ollamy.

Osobno można uruchomić makietę MSFT w Streamlit przez `uv run --offline --locked streamlit run tests/visual_demo.py` i wykonać [porównanie wizualne](design/README.md). Dane makiety nie trafiają do aplikacji.

Po zmianie zależności wykonaj `uv lock` i odśwież plik dla automatyzacji backlogu przez `uv export --locked --no-hashes --no-emit-project -o requirements.txt`.

## Pierwsza analiza

Analityk wybiera MSFT, otwiera raport roczny i pyta po polsku „Jak zmieniła się marża operacyjna rok do roku i co zarząd mówi o kosztach?”. Terminal zestawia dwa lata obrotowe, pokazuje obliczenia i otwiera cytowany fragment raportu. Na wykresie kursu zaznacza dzień publikacji. Analityk może dołączyć własny PDF i sprawdzić, czy jego tezy znajdują potwierdzenie w raporcie.

[Licencje i ograniczenia dystrybucji](LICENCJE.md)

[Plan wdrożenia i kryteria odbioru](PLAN.md)

[Stos technologiczny i architektura](ARCHITEKTURA.md) · [Zadania implementacyjne](https://github.com/devTomaszStoklosa/market-lens/issues/1)

## Projekt UX/UI

[Makieta i procedura porównania 1:1](design/README.md) · [Telefon](design/390.png) · [Źródło](design/source.png)

![Terminal Market Lens](design/1440.png)
