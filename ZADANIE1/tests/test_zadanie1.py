import pytest

from ZADANIE1.zadanie1 import IteratorPorcji, Porcje

NAJPIERW_3 = "(jeśli test_porcje_listy nie przechodzi, zacznij od miejsca 3) "


def przejdz(obiekt, limit=100):
    """Zbiera elementy jak list(obiekt), ale przerywa iterację bez końca."""
    iterator = iter(obiekt)
    elementy = []
    while True:
        try:
            element = next(iterator)
        except StopIteration:
            return elementy
        elementy.append(element)
        if len(elementy) > limit:
            pytest.fail(f"iteracja się nie kończy (ponad {limit} porcji, "
                        f"początek: {elementy[:3]}); czy __next__ przesuwa "
                        "pozycję i zgłasza StopIteration na końcu danych?")


def test_porcje_listy():
    assert przejdz(Porcje([1, 2, 3, 4, 5, 6, 7], 3)) == [[1, 2, 3], [4, 5, 6], [7]], \
        "porcje kolejno po rozmiar elementów: wycinek od self.pozycja do " \
        "self.pozycja + rozmiar, potem pozycja przesuwa się o rozmiar (miejsce 3)"
    assert przejdz(Porcje([1, 2, 3], 5)) == [[1, 2, 3]], \
        "porcja krótsza niż rozmiar: wycinek poza końcem danych jest krótszy"


def test_porcja_ma_typ_danych():
    assert przejdz(Porcje("abcdefg", 3)) == ["abc", "def", "g"], \
        NAJPIERW_3 + "porcja jest wycinkiem danych: z napisu powstają napisy"
    assert przejdz(Porcje((1, 2, 3), 2)) == [(1, 2), (3,)], \
        NAJPIERW_3 + "porcja jest wycinkiem danych: z krotki powstają krotki"


def test_dokladna_wielokrotnosc_i_puste_dane():
    assert przejdz(Porcje([1, 2, 3, 4, 5, 6], 3)) == [[1, 2, 3], [4, 5, 6]], \
        NAJPIERW_3 + "przy długości będącej wielokrotnością rozmiaru nie ma " \
        "pustej porcji na końcu (warunek końca: pozycja >= len(dane))"
    assert przejdz(Porcje([], 2)) == [], "puste dane nie dają żadnej porcji"


def test_dwa_przejscia_po_kolekcji():
    dane = [1, 2, 3, 4, 5]
    porcje = Porcje(dane, 2)
    assert isinstance(iter(porcje), IteratorPorcji), \
        "__iter__ kolekcji zwraca nowy obiekt IteratorPorcji (osobna klasa " \
        "iteratora), a nie iterator listy ani generator"
    pierwsze = przejdz(porcje)
    drugie = przejdz(porcje)
    assert pierwsze == drugie == [[1, 2], [3, 4], [5]], \
        NAJPIERW_3 + "drugie przejście po kolekcji daje znowu wszystkie " \
        "porcje: __iter__ kolekcji tworzy za każdym razem nowy iterator"
    assert iter(porcje) is not iter(porcje), \
        "każde iter(porcje) zwraca nowy obiekt iteratora"
    assert dane == [1, 2, 3, 4, 5], "iteracja nie zmienia danych"


def test_petle_zagniezdzone():
    porcje = Porcje("abcd", 2)
    pary = []
    obiegi = 0
    for pierwsza in porcje:
        for druga in przejdz(porcje):
            pary.append(pierwsza + druga)
        obiegi += 1
        if obiegi > 10:
            break
    assert pary == ["abab", "abcd", "cdab", "cdcd"], \
        NAJPIERW_3 + "pętla wewnętrzna ma własny iterator i nie zużywa " \
        "pozycji pętli zewnętrznej"


def test_wyczerpany_iterator_zglasza_stopiteration():
    iterator = iter(Porcje([1, 2, 3], 2))
    assert next(iterator) == [1, 2]
    assert next(iterator) == [3]
    for _ in range(3):
        try:
            nadmiarowa = next(iterator)
        except StopIteration:
            continue
        pytest.fail("po wyczerpaniu każde kolejne next() zgłasza "
                    "StopIteration (nie zaczynamy od nowa); zwrócono "
                    f"{nadmiarowa!r}")
    assert przejdz(iterator) == [], \
        "wyczerpany iterator pozostaje wyczerpany (nie zaczyna od nowa)"


def test_iterator_porcji():
    iterator = IteratorPorcji([10, 20, 30, 40, 50], 2)
    assert iter(iterator) is iterator
    assert next(iterator) == [10, 20]
    assert przejdz(iterator) == [[30, 40], [50]], \
        "pętla po iteratorze kontynuuje od bieżącej pozycji"
