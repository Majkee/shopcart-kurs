# shopcart

Sklep internetowy w Pythonie 3.10+: katalog, koszyk, kody rabatowe, raporty.
Kod w src/shopcart/, testy w tests/, dane w data/, zgłoszenia w ISSUES.md.

## Komendy
- Python, pytest i ruff zawsze z `.venv` (np. `.venv/bin/pytest`, na Windowsie `.venv\Scripts\pytest`)
- Testy: `pytest` (jeden plik: `pytest tests/test_cart.py`)
- Lint i format: `ruff check . && ruff format .`
- Uruchomienie: `python -m shopcart <catalog|search|cart|report>`

## Zasady
- Każda zmiana zachowania ma test. Przy błędzie: najpierw test, który go odtwarza.
- Przed commitem: `pytest` i `ruff check .` muszą przechodzić.
- Commity po polsku, w trybie rozkazującym, z numerem zgłoszenia: "Napraw ... (#2)".
- Nie zmieniaj plików w data/ ani .env. To robi człowiek.
- Ceny w data/products.json są NETTO; VAT liczy pricing.gross().

## Kompaktowanie
- Przy kompaktowaniu zachowaj listę zmienionych plików i numer bieżącego zgłoszenia.
