# Lab 06 – Zadanie 1 (★): Książka adresowa
#
# Kontakty trzymaj w SŁOWNIKU: imię -> numer telefonu.
#
# Polecenia (każde w osobnej linii):
#     dodaj <imię> <telefon>  – dodaje albo nadpisuje kontakt, "Zapisano <imię>"
#     szukaj <imię>           – wypisuje numer albo "Brak kontaktu"
#     usuń <imię>             – usuwa kontakt albo "Brak kontaktu"
#     lista                   – wszystkie kontakty ALFABETYCZNIE, każdy w linii:  Adam: 500600700
#     koniec
#
# Wskazówki: contacts.get(name), del contacts[name], sorted(contacts.items())

contacts = {}

# TODO: Twój kod poniżej
while True:
    command = input().split()
    action = command[0]
    
    if action == "dodaj":
        name = command[1]
        phone = command[2]
        contacts[name] = phone
        print(f"Zapisano {name}")
        
    elif action == "szukaj":
        name = command[1]
        if name in contacts:
            print(contacts[name])
        else:
            print("Brak kontaktu")
            
    elif action == "usuń":
        name = command[1]
        if name in contacts:
            del contacts[name]
            print(f"Usunięto {name}")
        else:
            print("Brak kontaktu")
            
    elif action == "lista":
        for name in sorted(contacts):
            print(f"{name}: {contacts[name]}")
            
    elif action == "koniec":
        break