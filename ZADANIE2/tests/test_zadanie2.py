import inspect
import io
import itertools

import pytest

from ZADANIE2.zadanie2 import porcje, sumy_porcji

PODPOWIEDZ_INT = ("sumujemy napisy? wiersze_danych() oddaje tekst – w potoku "
                  "zamieniamy go na int przed porcjowaniem")


def zbierz(iterator, limit=50):
    """Zbiera elementy jak list(iterator), ale przerywa iterację bez końca."""
    wynik = list(itertools.islice(iterator, limit + 1))
    if len(wynik) > limit:
        pytest.fail(f"iteracja się nie kończy (ponad {limit} porcji, "
                    f"początek: {wynik[:3]}); czy po pętli stoi if, "
                    "a nie while?")
    return wynik


def zrodlo_z_awaria(elementy):
    """Generator: oddaje podane elementy, a przy próbie pobrania kolejnego
    zgłasza błąd – tak wykrywamy czytanie źródła z wyprzedzeniem."""
    for element in elementy:
        yield element
    raise RuntimeError("źródło zostało odczytane dalej, niż było trzeba")


def test_porcje_z_listy():
    assert zbierz(porcje([1, 2, 3, 4, 5, 6, 7], 3)) == [[1, 2, 3], [4, 5, 6], [7]]
    assert zbierz(porcje("abcde", 2)) == [["a", "b"], ["c", "d"], ["e"]]


def test_porcje_z_generatora():
    kwadraty = (liczba * liczba for liczba in range(1, 6))
    assert zbierz(porcje(kwadraty, 2)) == [[1, 4], [9, 16], [25]], \
        "porcje() działa dla dowolnego obiektu iterowalnego: generator " \
        "nie ma len() ani wycinków, elementy pobieramy pętlą for"


def test_porcje_to_funkcja_generatorowa():
    wynik = porcje([1, 2, 3], 2)
    assert inspect.isgenerator(wynik), \
        "porcje() zwraca obiekt generatora: porcje oddajemy przez yield, " \
        f"a nie zwracamy gotowej listy (zwrócono {type(wynik).__name__})"


def test_porcje_sa_leniwe():
    wynik = porcje(zrodlo_z_awaria([1, 2, 3, 4]), 2)
    try:
        pierwsza = next(wynik)
        druga = next(wynik)
    except RuntimeError:
        pytest.fail("porcje() czyta źródło z wyprzedzeniem: pełna porcja "
                    "ma trafić do odbiorcy przez yield od razu, bez "
                    "wcześniejszego zbierania wszystkich elementów")
    assert (pierwsza, druga) == ([1, 2], [3, 4])


def test_bez_pustej_porcji_na_koncu():
    assert zbierz(porcje([1, 2, 3, 4], 2)) == [[1, 2], [3, 4]], \
        "po pętli oddajemy ostatnią porcję tylko wtedy, gdy nie jest pusta"
    assert zbierz(porcje([], 3)) == [], "puste źródło nie daje żadnej porcji"


def test_kazda_porcja_jest_nowa_lista():
    wynik = zbierz(porcje([1, 2, 3, 4, 5], 2))
    assert wynik == [[1, 2], [3, 4], [5]], \
        "po oddaniu pełnej porcji zaczynamy nową listę (porcja = []); " \
        "clear() opróżniłby listę, którą odbiorca już otrzymał"
    assert wynik[0] is not wynik[1]


def test_sumy_porcji_z_pliku():
    plik = io.StringIO("# pomiary\n10\n20\n\n30\n# przerwa\n40\n50\n")
    sumy = sumy_porcji(plik, 2)
    assert iter(sumy) is sumy, \
        "sumy_porcji() zwraca iterator (generator), a nie listę"
    try:
        wynik = zbierz(sumy)
    except TypeError as blad:
        if "unsupported operand" in str(blad):
            pytest.fail(f"{PODPOWIEDZ_INT} ({blad})")
        raise
    assert wynik == [30, 70, 50], \
        "sumy kolejnych porcji liczb z wierszy danych (bez pustych wierszy " \
        "i komentarzy)"


def test_potok_jest_leniwy():
    wiersze = zrodlo_z_awaria(["1\n", "2\n", "# uwaga\n", "3\n", "4\n"])
    sumy = sumy_porcji(wiersze, 2)
    try:
        pierwsza = next(sumy)
    except RuntimeError:
        pytest.fail("potok czyta wiersze z wyprzedzeniem: żaden etap nie "
                    "zbiera elementów do listy (list(), złożenie listy) – int "
                    "zapisujemy wyrażeniem generatorowym albo map(), a porcje "
                    "pobieramy pętlą for")
    except TypeError as blad:
        if "unsupported operand" in str(blad):
            pytest.fail(f"{PODPOWIEDZ_INT} ({blad})")
        pytest.fail(f"sumy_porcji() ma zwracać generator sum: {blad}")
    assert pierwsza == 3
    assert next(sumy) == 7
