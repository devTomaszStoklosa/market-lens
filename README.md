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

### Sprawdzenie po instalacji

```sh
uv run --offline --locked python -m unittest discover -s tests
```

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
