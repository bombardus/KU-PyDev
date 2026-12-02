# Lab 06 – Zadanie 2 (★): Usuwanie duplikatów
#
# Program wczytuje słowa oddzielone spacjami i wypisuje DOKŁADNIE
# (dla danych  a b a c b a):
#     Bez duplikatów: a b c                   <- kolejność pierwszych wystąpień
#     Usunięto: 3                             <- ile słów odrzucono
#     Unikalne (alfabetycznie): a b c         <- zbiór (set) posortowany
#
# Wskazówka: do pilnowania „czy już widziałem to słowo” użyj zbioru seen = set().
# Sprawdzanie  x in seen  w zbiorze jest dużo szybsze niż w liście.

# TODO: Twój kod poniżej
seen = set()
words = input().split()
unique_words = []
deleted_count = 0

for word in words:
    if word not in seen:
        seen.add(word)
        unique_words.append(word)
    else:
        deleted_count += 1

print(f"Bez duplikatów: {' '.join(unique_words)}")
print(f"Usunięto: {deleted_count}")
print(f"Unikalne (alfabetycznie): {' '.join(sorted(seen))}")