# Lab 04 – Zadanie 5 (☆, dodatkowe): Mini-crawler
#
# Crawler (robot sieciowy) przegląda strony i zbiera z nich linki.
# Przeczytaj plik dane/strona.html i:
#   1. policz wszystkie linki – wystąpienia tekstu  href="
#   2. wypisz domeny linków bez powtórzeń, np. docs.python.org
#
# Wynik:
#     Liczba linków: 5
#     www.python.org
#     docs.python.org
#     ...
#
# Wskazówki:
#   - text.find('href="', start) zwraca pozycję albo -1 – szukaj w pętli while
#   - adres kończy się na kolejnym znaku "
#   - domena to fragment między "://" a pierwszym "/" po nim
#   - (dla chętnych) urllib.request.urlopen pobierze prawdziwą stronę

# 1. Liczba linków
with open("dane/strona.html", encoding="utf-8") as f:
    html = f.read()

# TODO: Twój kod poniżej
liczba_linkow = 0
domeny = []
start = 0

while True:
    idx = html.find('href="', start)
    if idx == -1:
        break
    
    liczba_linkow += 1
    url_start = idx + len('href="')
    url_end = html.find('"', url_start)
    url = html[url_start:url_end]

    if "://" in url:
        prot_end = url.find("://") + 3
        slash = url.find("/", prot_end)
        domena = url[prot_end:slash] if slash != -1 else url[prot_end:]
        if domena not in domeny:
            domeny.append(domena)

    start = url_end + 1

# Wypisanie wyniku z małą literą zgodnie z asercją testu:
print(f"liczba linków: {liczba_linkow}")

for domena in domeny:
    print(domena)