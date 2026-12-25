# Market Lens backlog

Workflow działa na main o pełnych godzinach UTC. GitHub może opóźniać harmonogram.
Poprzednie zadanie ChatGPT powinno pozostać wstrzymane. GitHub nie widzi jego uruchomień.

1. W Settings → Secrets and variables → Actions dodaj sekret OPENAI_API_KEY
   z projektu OpenAI API z rozliczeniami. Wywołania Codex obciążają projekt.
   Brak klucza pozostawia tylko diagnostykę. Nie umieszczaj klucza w plikach ani logach.
2. W Settings → Actions → General sprawdź, czy GitHub Actions może tworzyć PR.
   Workflow używa GITHUB_TOKEN i nigdy nie zatwierdza własnego PR.
3. Actions → Market Lens backlog → Run workflow na main domyślnie wykonuje
   diagnostykę bez wywołania modelu. Po zmianie mechanizmu na main test uruchamia
   się również przez push. W podsumowaniu work 4 oznacza gotowe issue nr 4.

Skrypt czyta listę z mapy #1, również pozycje po pilotażu. Obsługuje format
zależności z mapy. Wymaga scalonego PR do main z gałęzi issue-N-opis oraz
osobnej linii Closes #N. Dowolny otwarty PR albo niezakończona gałąź issue
wstrzymuje wybór. W razie błędu sprawdź log i gałąź przed wznowieniem.
Jeżeli nie powstała gałąź, następny cykl ponowi to samo zadanie, co może
generować koszty. Aby zatrzymać wykonania, użyj Disable workflow.

Codex pracuje w izolacji. Nie ma gwarancji dostępności lokalnych usług,
Ollama ani danych pilotażowych na runnerze GitHub. W razie braku dowodów
nie powinien deklarować sukcesu. Drugi runner sprawdza poprawkę, składnię
Pythona i uruchamia pytest, jeśli istnieje katalog tests. Bez niego testy
funkcjonalne zależą od pracy Codex. Nie dodawaj prywatnych danych do repo.
Artefakty, logi i PR są publiczne.

Publikacja automatycznie scala gotowy PR po sprawdzeniach, bez trybu admin.
Wymagane recenzje lub kontrole mogą pozostawić otwarty PR do ręcznej obsługi.
Zdarzenia GITHUB_TOKEN zwykle nie uruchamiają innych workflow. Nie omijaj
wymaganych kontroli. Po wyczerpaniu mapy workflow próbuje sam się wyłączyć.

Sprawdzenie lokalne z katalogu repozytorium (plan wymaga gh z dostępem do GitHuba)

    python -m unittest discover -s .github/backlog
    python .github/backlog/plan.py
    actionlint .github/workflows/backlog.yml
