"""Lab 07 – Zadanie 2 (★): Funkcje przetwarzające napisy."""

VOWELS = "aąeęioóuy"


def normalize_spaces(text):
    """Usuwa spacje z brzegów i zamienia wielokrotne białe znaki na jedną spację.

    >>> normalize_spaces("  Ala   ma  kota ")
    'Ala ma kota'
    Wskazówka: text.split() bez argumentu dzieli po dowolnych białych znakach.
    """
    return " ".join(text.split())


def normalize_name(text):
    """Porządkuje imię i nazwisko: zbędne spacje znikają, każde słowo z wielkiej litery.

    >>> normalize_name("  jAN   koWALski ")
    'Jan Kowalski'
    >>> normalize_name("anna-maria NOWAK")
    'Anna-Maria Nowak'
    Wskazówka: użyj normalize_spaces() i metody str.title().
    """
    words = normalize_spaces(text)
    return " ".join(word.title() for word in words.split())


def is_palindrome(text):
    """Czy tekst czytany wspak jest taki sam? Pomija wielkość liter i znaki niebędące literami.

    >>> is_palindrome("Kobyła ma mały bok")
    True
    Wskazówka: char.isalpha(), text[::-1]
    """
    filtered_text = ''.join(char.lower() for char in text if char.isalpha())
    return filtered_text == filtered_text[::-1]



def count_vowels(text):
    """Liczy samogłoski (także polskie: ą, ę, ó, y) bez względu na wielkość liter."""
    return sum(1 for char in text if char.lower() in VOWELS)


def main():
    a=input("Podaj napis: ")
    print("Napis po normalizacji spacji:", normalize_spaces(a))
    print("Napis po normalizacji imienia i nazwiska:", normalize_name(a))
    print("Czy napis jest palindromem:", is_palindrome(a))
    print("Liczba samogłosek:", count_vowels(a))


if __name__ == "__main__":
    main()
