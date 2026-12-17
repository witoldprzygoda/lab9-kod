"""Porcje ze strumienia: funkcja generatorowa i potok."""
import io


def porcje(elementy, rozmiar):
    """Zwraca generator porcji (list) z dowolnego obiektu iterowalnego.

    Działa także dla generatora i pliku: nie korzysta z len(elementy)
    ani z wycinków elementy[...], lecz pobiera elementy pojedynczo pętlą
    for (długość własnej listy, len(porcja), sprawdzamy swobodnie).
    Porcja trafia do odbiorcy, gdy tylko się zapełni; ostatnia może być
    krótsza, a pustej porcji nie ma nigdy. Każda porcja jest nową listą.
    """
    porcja = []
    for element in elementy:
        porcja.append(element)
        # UZUPEŁNIJ (1): pełną porcję oddaj i zacznij nową
        ...
    # UZUPEŁNIJ (2): ostatnia porcja, jeśli niepusta
    ...


def wiersze_danych(wiersze):
    """Zwraca generator wierszy z danymi: bez pustych wierszy i komentarzy.

    Oddaje tekst wiersza bez znaku końca wiersza (napis, nie liczbę).
    """
    for wiersz in wiersze:
        tekst = wiersz.strip()
        if tekst and not tekst.startswith("#"):
            yield tekst


def sumy_porcji(wiersze, rozmiar):
    """Zwraca generator sum kolejnych porcji liczb całkowitych z wierszy.

    Potok: wiersze_danych -> int -> porcje -> sum. Wiersze są
    pobierane dopiero wtedy, gdy odbiorca prosi o kolejną sumę.
    """
    teksty = wiersze_danych(wiersze)
    # UZUPEŁNIJ (3): liczby – wyrażenie generatorowe int()
    # dla każdego tekstu w teksty; potem przez yield oddaj
    # sumę każdej porcji z porcje(liczby, rozmiar)
    ...


if __name__ == "__main__":
    print("lista:", list(porcje([1, 2, 3, 4, 5, 6, 7], 3)))
    kwadraty = (liczba * liczba for liczba in range(1, 6))
    print("kwadraty 1–5:", list(porcje(kwadraty, 2)))
    plik = io.StringIO("# pomiary\n10\n20\n\n30\n# przerwa\n40\n50\n")
    sumy = sumy_porcji(plik, 2)
    print("typ wyniku:", type(sumy).__name__)
    print("sumy (10, 20, 30, 40, 50):", list(sumy))
