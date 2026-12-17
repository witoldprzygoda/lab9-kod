"""Tymczasowa zmiana atrybutu: menedżer kontekstu z funkcji generatorowej."""
from contextlib import contextmanager


class Konfiguracja:
    """Ustawienia programu: tryb pracy i poziom szczegółowości komunikatów."""

    def __init__(self, tryb="normalny", poziom=1):
        self.tryb = tryb
        self.poziom = poziom


@contextmanager
def tymczasowo(obiekt, nazwa, wartosc):
    """Na czas bloku with nadaje atrybutowi obiektu podaną wartość.

    Atrybut o podanej nazwie musi istnieć. Zmienna po as wskazuje sam
    obiekt. Po bloku – także po wyjątku – atrybut odzyskuje dotychczasową
    wartość, a wyjątek z bloku przechodzi dalej (nie jest tłumiony).
    """
    # UZUPEŁNIJ (1): zapamiętaj dotychczasową wartość atrybutu
    # i ustaw nową (nazwa atrybutu jest w zmiennej nazwa)
    ...
    # UZUPEŁNIJ (2): oddaj obiekt blokowi with; po bloku
    # przywróć dotychczasową wartość – także po wyjątku
    ...


if __name__ == "__main__":
    konfiguracja = Konfiguracja()
    print("przed blokiem:", konfiguracja.tryb, konfiguracja.poziom)
    with tymczasowo(konfiguracja, "tryb", "testowy") as ustawienia:
        print("w bloku:", ustawienia.tryb, ustawienia.poziom)
    print("po bloku:", konfiguracja.tryb, konfiguracja.poziom)
    try:
        with tymczasowo(konfiguracja, "poziom", 3):
            print("w bloku:", konfiguracja.tryb, konfiguracja.poziom)
            raise ValueError("błąd w bloku")
    except ValueError as blad:
        print("wyjątek:", blad)
    print("po wyjątku:", konfiguracja.tryb, konfiguracja.poziom)
