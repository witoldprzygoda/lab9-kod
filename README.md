# Lab. 9 – iteratory, generatory i menedżery kontekstu

Pliki początkowe zadań. W plikach `zadanie1.py`, `zadanie2.py` i `zadanie3.py` uzupełniamy tylko miejsca oznaczone komentarzem `# UZUPEŁNIJ`: wielokropek `...` zastępujemy kodem. Pozostałych części plików, nazw klas i funkcji oraz plików z katalogów `tests` nie zmieniamy.

| Zadanie | Plik | Temat |
|---|---|---|
| 1 | `ZADANIE1/zadanie1.py` | Porcje: kolekcja `Porcje` z osobnym iteratorem `IteratorPorcji` |
| 2 | `ZADANIE2/zadanie2.py` | Porcje ze strumienia: funkcja generatorowa `porcje()` i potok `sumy_porcji()` |
| 3 | `ZADANIE3/zadanie3.py` | Tymczasowa zmiana atrybutu: menedżer kontekstu `tymczasowo()` |

## Środowisko i testy

Polecenia wydajemy w katalogu głównym repozytorium.

```bash title="Terminal"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest
```

W Windows środowisko aktywuje polecenie `.venv\Scripts\Activate.ps1`. Jedno zadanie sprawdza np. `python -m pytest ZADANIE1`,
a przykład z pliku zadania uruchamia np. `python ZADANIE1/zadanie1.py`.
