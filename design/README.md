# Market Lens · wzorzec UI 1.0

Otwórz index.html w przeglądarce lub uruchom z tego katalogu `python -m http.server 8000 --bind 127.0.0.1` i przejdź do http://127.0.0.1:8000.

## Scenariusz

Wyszukaj MSFT klawiszem /, przełącz zakres, wróć do 1R i kliknij 10-K. Zamknij okno klawiszem Esc. Rozwiń obliczenia i kliknij przypis 2. Eksport dotyczy widocznej odpowiedzi. Zmiana zaznaczenia dokumentów określa zakres następnego pytania.

Makieta obejmuje jedną spółkę. Pozostałe wiersze pokazują wygląd listy. Kursy, daty na osi i treść podglądu są ilustracyjne. Import PDF i wysyłanie pytań pokazują komunikaty. Nie ma zapisu stanu. W aplikacji przypisy mają prowadzić do zweryfikowanego fragmentu SEC lub strony PDF.

## Odwzorowanie

- style.css definiuje wymiary, kolory, typografię oraz progi. Powyżej 1100 px są trzy kolumny. Przy 761–1100 px rozmowa przechodzi pod wyniki. Do 760 px lista przewija się poziomo nad analizą.
- W Streamlit usuń domyślne marginesy i nagłówek. Jeśli standardowe widżety zmieniają geometrię, użyj własnego komponentu z HTML i CSS wzorca. W Plotly zachowaj prawą oś, wypełnienie, linie publikacji i etykiety, wyłącz pasek narzędzi. W danych rzeczywistych pozycjonuj publikacje według daty.
- Przy awarii zachowaj ostatni wykres z czasem aktualizacji i ostrzeżeniem. Przy braku podstaw wyświetl informację o luce zamiast odpowiedzi. Bez dokumentów zablokuj wysyłanie.

## Kontrola wizualna

Użyj Chromium na Linuxie, Arial z systemowym zamiennikiem, pl-PL, skala 100%, DPR 1. W tych samych warunkach i na danych demonstracyjnych wykonaj zrzuty aplikacji do osobnego katalogu. Porównaj pełną stronę 1440 × 960 z 1440.png, pełną stronę przy oknie 390 × 844 z 390.png oraz okno 1440 × 960 po kliknięciu przypisu 2 z source.png. Sprawdź również 320 i 1024 px.

Przykład z katalogu repozytorium dla ImageMagick

```sh
compare -metric AE design/1440.png /tmp/app/1440.png /tmp/diff.png
```

Powtórz dla pozostałych plików. Zero oznacza zgodność pikseli. Przy różnicach sprawdź mapę, fonty, odstępy, osie i zawijanie treści. Skrypt render.py (Python, Playwright, /usr/bin/chromium) testuje makietę i nadpisuje PNG. Uruchamiaj go tylko przy aktualizacji wzorca.
