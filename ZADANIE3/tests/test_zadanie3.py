import types

import pytest

from ZADANIE3.zadanie3 import Konfiguracja, tymczasowo


class Punkt:
    """Klasa bez słownika instancji: atrybuty w __slots__."""

    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y


def test_wartosc_w_bloku_i_po_bloku():
    konfiguracja = Konfiguracja()
    with tymczasowo(konfiguracja, "tryb", "testowy"):
        assert konfiguracja.tryb == "testowy", \
            "w bloku with atrybut ma nową wartość"
    assert konfiguracja.tryb == "normalny", \
        "po bloku atrybut odzyskuje dotychczasową wartość (zapamiętaną " \
        "przed ustawieniem nowej)"


def test_zmienna_po_as_to_ten_sam_obiekt():
    konfiguracja = Konfiguracja()
    with tymczasowo(konfiguracja, "poziom", 3) as ustawienia:
        assert ustawienia is konfiguracja, \
            "wartość podana w yield trafia do zmiennej po as: oddajemy obiekt"
        assert ustawienia.poziom == 3


def test_przywrocenie_po_wyjatku():
    konfiguracja = Konfiguracja()
    try:
        with tymczasowo(konfiguracja, "poziom", 3):
            raise ValueError("błąd w bloku")
    except ValueError:
        pass
    assert konfiguracja.poziom == 1, \
        "wyjątek z bloku pojawia się w funkcji w miejscu yield: przywrócenie " \
        "umieszczamy w klauzuli finally"
    with pytest.raises(SystemExit):
        with tymczasowo(konfiguracja, "poziom", 3):
            raise SystemExit(1)
    assert konfiguracja.poziom == 1, \
        "finally przywraca wartość po każdym wyjątku, także spoza " \
        "Exception (np. SystemExit)"


def test_wyjatek_nie_jest_tlumiony():
    konfiguracja = Konfiguracja()
    with pytest.raises(KeyError):
        with tymczasowo(konfiguracja, "tryb", "testowy"):
            raise KeyError("brak klucza")
        pytest.fail("menedżer stłumił wyjątek: try/finally bez except, "
                    "wyjątek ma przejść dalej")
    assert konfiguracja.tryb == "normalny", \
        "po wyjątku atrybut odzyskuje dotychczasową wartość (finally)"


def test_zagniezdzone_uzycie():
    konfiguracja = Konfiguracja()
    with tymczasowo(konfiguracja, "poziom", 2):
        with tymczasowo(konfiguracja, "poziom", 3):
            assert konfiguracja.poziom == 3
        assert konfiguracja.poziom == 2, \
            "wewnętrzny blok przywraca wartość sprzed siebie (2)"
    assert konfiguracja.poziom == 1, \
        "zewnętrzny blok przywraca wartość sprzed siebie (1): każde wywołanie " \
        "pamięta własną poprzednią wartość w zmiennej lokalnej"


def test_dowolny_obiekt_i_atrybut():
    obiekt = types.SimpleNamespace(kolor="czerwony", rozmiar=10)
    with tymczasowo(obiekt, "rozmiar", 12) as wynik:
        assert (wynik.kolor, wynik.rozmiar) == ("czerwony", 12)
    assert vars(obiekt) == {"kolor": "czerwony", "rozmiar": 10}, \
        "menedżer zmienia tylko atrybut o nazwie podanej w argumencie nazwa"
    punkt = Punkt(1, 2)
    with tymczasowo(punkt, "x", 5):
        assert (punkt.x, punkt.y) == (5, 2)
    assert (punkt.x, punkt.y) == (1, 2), \
        "odczyt i zapis atrybutu o nazwie z argumentu: getattr() i setattr() " \
        "działają także dla obiektu bez słownika instancji (__slots__)"
