# Market Lens — architektura MVP

**Rekomendacja dla jednego analityka** — modularny monolit w Pythonie, lokalny plik DuckDB i osobna usługa Ollama na tej samej maszynie. Jeden proces aplikacji upraszcza koordynację zapisu i pozwala używać tych samych obliczeń w tabeli i rozmowie. Kosztem jest brak współdzielenia bazy między instancjami. Przed wprowadzeniem kont zespołowych trzeba ponownie rozważyć model dostępu i magazyn danych.

[Scenariusz i kryteria wydania](PLAN.md) · [Mapa zadań](https://github.com/devTomaszStoklosa/market-lens/issues/1)

## Stos i odpowiedzialność modułów

| Moduł w src/market_lens | Proponowana technologia | Decyzja implementacyjna | Issue |
|---|---|---|---|
| config | Python 3.12, uv, pydantic-settings | Sprawdzić wspólne rozwiązanie zależności na sprzęcie pilotażu, zapisać uv.lock i wersję Pythona. Klucze ze środowiska. | #5–6 |
| ui | Streamlit, Plotly | Nasłuch na 127.0.0.1. Stan wyboru w sesji. Zdarzenie wykresu przekazuje ID zgłoszenia, także poza sesją giełdową. | #9–11, #14, #18, #20, #24, #29 |
| storage | DuckDB, numerowane migracje SQL, ThreadPoolExecutor(max_workers=1) | Jeden wątek zapisujący, osobne połączenie odczytu na wątek. Tylko repozytoria wykonują SQL. | #8, #46 |
| prices | OpenBB z jednym adapterem lub CSV | Jeden kontrakt dla obu źródeł. Wybór po sprawdzeniu praw do przechowywania i kosztów. | #2, #12–13 |
| filings | edgartools | Identyfikacja klienta SEC, limit zapytań, cache i ograniczone ponowienia po 429 z uwzględnieniem Retry-After. | #3, #15–16, #19 |
| finance | Decimal i parametryzowany SQL | Porównanie okresów i marża w jednym serwisie. Zaokrąglenie dopiero do prezentacji. | #17–18 |
| documents | Docling, lokalne pliki, podgląd PDF w Streamlit | Zachować stronę i tabelę. Sprawdzić na próbce przejście do strony. Strony bez tekstu oznaczyć jako nieczytelne. | #21–22, #24–25 |
| search | DuckDB FTS, BM25 | Indeks angielskich fragmentów. Po zmianie danych jawnie odbudować indeks. Zmierzyć koszt pełnej odbudowy podczas pilotażu. | #23, #47 |
| assistant | Pydantic AI, Pydantic, Ollama | Lokalny model z obsługą narzędzi i odpowiedzi strukturalnych. Markdown powstaje ze zweryfikowanego wyniku. | #4, #26–31, #48 |
| tests | pytest, Streamlit AppTest, Ruff, GitHub Actions | Syntetyczne próbki i atrapy usług w CI. Osobny test lokalny z rzeczywistym modelem i danymi pilotażu. | #7, #32–36 |

Wersje bibliotek, dostawca cen i model pozostają do potwierdzenia. W #4 zapisać identyfikator i rozmiar modelu, RAM/VRAM, czas odpowiedzi oraz wynik próby wywołania narzędzi po polsku. W #5 przygotować rozszerzenie FTS i zasoby Docling przed analizą offline. LiteLLM, Haystack, MCP i wykonywanie kodu przez agenta pozostają poza MVP.

## Przepływ danych i granice transakcji

1. UI zleca import. Proces utrzymuje jeden koordynator przez `st.cache_resource`. Rejestr zadań rozróżnia zasób, stan, czas i ostatnią udaną rewizję. Ponowne wykonanie skryptu sprawdza istniejące zadanie.
2. Adapter pobiera dane i waliduje partię poza transakcją. Kolejka przekazuje ją do zapisu. Dane, numer rewizji i sukces zadania zatwierdzamy razem. Po wycofaniu zapisujemy błąd osobno. Przy starcie oznaczamy osierocone zadania jako przerwane.
3. Dla PDF najpierw zapisujemy plik tymczasowy poza repozytorium i przenosimy go atomowo w obrębie tego samego systemu plików. Dopiero potem publikujemy metadane. Przy starcie sprzątamy osierocone kopie aplikacji.
4. Usunięcie unieważnia dokument i zwiększa rewizję w transakcji. Spóźniony parser musi sprawdzić rewizję przed zapisem. Blokujemy wyszukiwanie do odbudowy FTS, czyścimy kopię, fragmenty i cache. Niepełne czyszczenie oznaczamy do ponowienia po restarcie.
5. Odczyt filtruje CIK i dozwolone wersje przed wyborem najlepszych trafień. Pusty zakres daje pusty wynik. Zmiana rewizji podczas generowania unieważnia odpowiedź i eksport.

## Klucze i reguły biznesowe

| Dane | Tożsamość i kontrola |
|---|---|
| Emitent i instrument | CIK jako tekst z zerami wiodącymi. Osobny instrument dla klasy akcji. Lista obserwowanych odwołuje się do instrumentu. |
| Cena | Instrument, data sesji, dostawca i rodzaj korekty. Przechowywać walutę, moment pobrania i rewizję serii. |
| Raport | CIK i accession number. Zachować formularz, koniec okresu, datę publikacji i powiązanie korekty z oryginałem. |
| Fakt | Raport, pojęcie XBRL, jednostka, daty i wymiary kontekstu. Wykluczyć segmenty przy obliczaniu wyniku całej spółki. |
| PDF i fragment | Deduplikacja po CIK i SHA-256 pliku. Fragment wskazuje wersję dokumentu, sekcję lub stronę i pozycję w niej. |

Dla MSFT porównać dwa pełne lata z wybranej wersji 10-K. Odróżnić kwartał od wartości narastającej. Przy różnicy 52/53 tygodni oznaczyć rozbieżność i wstrzymać automatyczne porównanie. Dla 20/100 i 30/120 zwrócić 20%, 25% i +5 p.p. Przy zerowych przychodach zgłosić brak wyniku.

## Kontrakt rozmowy

Aplikacja tworzy niezmienny `AnalysisScope` z emitentem, okresem, dozwolonymi wersjami dokumentów i serii oraz identyfikatorem żądania. Model dostaje trzy funkcje odczytu — `get_prices`, `compare_facts` i `search_fragments`. Zakres wstrzykuje aplikacja. Model może sformułować angielskie frazy wyszukiwania, ale nie może przekazać SQL, ścieżki ani zmienić emitenta.

Odpowiedź zawiera tezy po polsku, identyfikatory dowodów, odwołania do obliczeń i listę braków. Walidator dopuszcza tylko dowody zwrócone dla bieżącego żądania. Renderer podstawia liczby z serwisu finansowego. Nieznane źródło blokuje prezentację i eksport. Trafność interpretacji ocenia człowiek w #33.

Podczas analizy prywatnej wyłączyć telemetrię, zdalne modele i pobieranie zasobów. Pobieranie cen i SEC odbywa się w odrębnym kroku synchronizacji. Nie zapisywać treści rozmów w logach ani we współdzielonym cache. Eksport jest kopią użytkownika poza cyklem usuwania aplikacji.

## Kolejność wdrożenia

- Zacząć równolegle od #2–5. Po #3 przygotować wzorce #32, po #5 uruchomić #7–9.
- Po #8 wdrożyć [odzyskiwanie importów](https://github.com/devTomaszStoklosa/market-lens/issues/46) przed integracją odświeżania. Pierwszy działający scenariusz obejmuje wybór MSFT, wykres, raport i ręczną weryfikację marży (#10–20).
- Po #8 przygotować [odbudowę indeksu](https://github.com/devTomaszStoklosa/market-lens/issues/47) dla #23 i #25. Po #8 i #9 przygotować [kontrolę zakresu](https://github.com/devTomaszStoklosa/market-lens/issues/48) dla #26–31.
- Po integracji wykonać #31 i #33–36. Wymagać 8/8 obliczeń, minimum 7/8 interpretacji, 4/4 poprawnych braków i czasu poniżej 300 s po synchronizacji. Wyciek lub fałszywy przypis blokuje wydanie.
