# Market Lens — plan pierwszego wydania

**Cel** — jedna osoba powinna móc przejść od symbolu spółki do weryfikowalnej odpowiedzi na pytanie o wyniki w mniej niż pięć minut. Czas mierzymy od wyboru spółki po pierwszej synchronizacji do otwarcia źródła odpowiedzi.

[Inspiracja i lista narzędzi](https://x.com/rvaniaaaa/status/2135500112646263200). Zakres, terminy i architektura poniżej są propozycją. Przyjmujemy lokalną aplikację dla jednego użytkownika, polski interfejs, anglojęzyczne dokumenty i dzienne kursy akcji USA. Handel, dane czasu rzeczywistego i konta zespołowe pozostają poza MVP.

## Układ terminala

- **Po lewej** użytkownik wyszukuje ticker, sprawdza nazwę emitenta i zapisuje spółkę na liście obserwowanych.
- **W środku** widzi wykres z datami publikacji SEC, przychody, wynik operacyjny i marżę. Kliknięcie znacznika otwiera raport. Każda seria pokazuje dostawcę, walutę i datę aktualizacji.
- **Po prawej** wybiera dokumenty do rozmowy i zadaje pytanie. Kliknięcie przypisu otwiera odpowiednią sekcję SEC lub stronę PDF. Może wyeksportować odpowiedź z przypisami do Markdown.

## Kolejność prac

Szacunek dla jednej osoby znającej Pythona wynosi 20–28 dni roboczych. Zakłada dostęp do dostawcy danych oraz sprzętu obsługującego wybrany model lokalny.

| Etap | Prace | Warunek odbioru |
|---|---|---|
| 1 · 2–3 dni | Sprawdzić licencje bibliotek i dostawcy OpenBB, dostępność cen, limity, koszty oraz wymagania SEC dotyczące identyfikacji klienta. Pobrać próbki MSFT i AAPL. | Dla każdej spółki istnieje mapa ticker–CIK, rok cen i raport 10-K. Zapisano warunki przechowywania danych. |
| 2 · 4–5 dni | Zbudować widok spółki, listę obserwowanych, lokalny magazyn danych i odświeżanie. | Po restarcie lista pozostaje. Kolejny import nie dubluje sesji. Awaria dostawcy pozostawia poprzedni wykres z ostrzeżeniem. |
| 3 · 4–6 dni | Zaimportować 10-K i 10-Q, dane XBRL i sekcje tekstowe. Połączyć wykres z raportami. | Dla obu emitentów wartości roczne zgadzają się z raportem. Interfejs rozróżnia koniec okresu, datę publikacji i korektę raportu. |
| 4 · 3–4 dni | Dodać import, podgląd, wyszukiwanie i usuwanie PDF. | Powtórne wgranie nie dubluje pliku. Wynik otwiera właściwą stronę. Usunięcie czyści tekst i indeks. |
| 5 · 5–7 dni | Podłączyć model, narzędzia odczytu, cytowania i eksport. | Odpowiedź łączy obliczenia z komentarzem zarządu. Brak danych skutkuje wskazaniem luki. Eksport zachowuje odnośniki. |
| 6 · 2–3 dni | Przeprowadzić testy odbioru, zmierzyć czas analizy i opisać instalację. | Na czystym środowisku użytkownik samodzielnie odtwarza scenariusz z README. |

## Architektura i wybór narzędzi z wpisu

Pierwsza wersja działa jako proces Python ze Streamlit i Plotly na localhost. Moduły importu zapisują dane przez jedną kolejkę. Widoki i asystent korzystają z tych samych funkcji odczytu.

| Komponent | Decyzja |
|---|---|
| [OpenBB](https://github.com/OpenBB-finance/OpenBB) | Pobiera ceny dzienne od jednego dostawcy. Jeśli dostęp wymaga płatnej umowy, prototyp korzysta z importu CSV. |
| [edgartools](https://github.com/dgunning/edgartools) | Pobiera raporty EDGAR według CIK. Stosujemy pamięć podręczną i ponowienia z rosnącą przerwą przy HTTP 429. |
| [DuckDB](https://github.com/duckdb/duckdb) | Przechowuje ceny, fakty XBRL, metadane i fragmenty tekstu. Obliczenia wykonuje parametryzowany SQL. |
| [Docling](https://github.com/docling-project/docling) | Dzieli PDF według stron i sekcji, zachowuje tabele. Informuje o stronach bez czytelnej treści. |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai) i [Ollama](https://github.com/ollama/ollama) | Jeden agent lokalny zwraca odpowiedź, odwołania do źródeł i listę braków. W pierwszym etapie sprawdzić obsługę narzędzi przez model. |
| [LiteLLM](https://github.com/BerriAI/litellm) | Dodać przy potrzebie przełączania dostawców. Wysyłka prywatnych dokumentów poza komputer wymaga osobnej zgody. |
| [Haystack](https://github.com/deepset-ai/haystack) | Rozważyć wyszukiwanie hybrydowe, jeśli wyszukiwanie pełnotekstowe po angielskich frazach wygenerowanych z pytania pomija źródła. |
| [smolagents](https://github.com/huggingface/smolagents) i [MCP](https://github.com/modelcontextprotocol/servers) | Odłożyć. Uruchamianie kodu wymaga izolacji, a udostępnienie narzędzi zewnętrznym klientom wymaga kontroli dostępu. |

## Dane i odpowiedzi

1. Ceny identyfikujemy przez instrument, sesję, dostawcę i rodzaj korekty. Znacznik SEC wskazuje datę publikacji, także gdy przypada poza sesją.
2. Dla faktu zapisujemy CIK, identyfikator zgłoszenia, pojęcie XBRL, jednostkę, zakres dat i wartość. Korekty zachowujemy oddzielnie. Porównujemy okresy o tej samej długości i jednostce, z kontrolą lat 52- i 53-tygodniowych.
3. Marża operacyjna to 100 × wynik operacyjny / przychody. Przy zerowym mianowniku pokazujemy brak wyniku. Na danych testowych 20/100 i 30/120 oczekujemy wzrostu z 20% do 25%, czyli o 5 punktów procentowych.
4. Agent może tylko pobrać ceny, porównać fakty i znaleźć fragmenty w wybranych źródłach. Aplikacja sprawdza identyfikatory cytowań i wstawia liczby z obliczeń. Tekst dokumentów traktujemy jako dane. Polecenia osadzone w PDF nie mogą zmieniać zakresu wyszukiwania ani uruchamiać kodu.

## Test wydania

Przygotować zestaw 20 pytań z ręcznie oznaczonymi odpowiedziami i źródłami. Dla 8 pytań liczbowych wymagać pełnej zgodności po zaokrągleniu. Dla 8 tekstowych co najmniej 7 powinno wskazać właściwy fragment i poprawnie go zinterpretować. Dla 4 bez danych wymagane są 4 jawne komunikaty o braku podstaw. Zmyślone źródło lub ujawnienie treści spoza wybranego zbioru blokuje wydanie.

Po pilotażu ustalić priorytet dla formularzy 13F i Form 4, importu DOCX/XLSX oraz porównywania wielu spółek. Przed dystrybucją ponownie sprawdzić licencje i prawo do redystrybucji notowań.
