"""Porcje: kolekcja z osobnym iteratorem."""


class Porcje:
    """Kolekcja dzieląca sekwencję (listę, krotkę, napis) na porcje.

    Każda porcja ma podany rozmiar; ostatnia może być krótsza, a pustej
    porcji nie ma nigdy. Porcja jest wycinkiem danych, więc ma ich typ:
    lista daje listy, a napis – napisy. Po obiekcie Porcje można
    przechodzić wielokrotnie, także w dwóch pętlach naraz, bo każde
    wywołanie __iter__ tworzy nowy obiekt IteratorPorcji z własną pozycją.
    """

    def __init__(self, dane, rozmiar):
        self.dane = dane
        self.rozmiar = rozmiar

    def __iter__(self):
        # UZUPEŁNIJ (1): zwróć nowy IteratorPorcji
        ...


class IteratorPorcji:
    """Iterator jednego przejścia po porcjach; pamięta bieżącą pozycję.

    Po wyczerpaniu każde kolejne next() zgłasza StopIteration.
    Danych nie zmienia.
    """

    def __init__(self, dane, rozmiar):
        self.dane = dane
        self.rozmiar = rozmiar
        self.pozycja = 0

    def __iter__(self):
        return self

    def __next__(self):
        # UZUPEŁNIJ (2): koniec danych kończy iterację
        ...
        # UZUPEŁNIJ (3): wytnij porcję i przesuń pozycję
        ...


if __name__ == "__main__":
    porcje = Porcje([1, 2, 3, 4, 5], 2)
    print("1. przejście:", list(porcje))
    print("2. przejście:", list(porcje))
    print("napis:", list(Porcje("abcde", 2)))
    iterator = iter(porcje)
    print("pierwsza porcja:", next(iterator))
    print("typ iteratora:", type(iterator).__name__)
