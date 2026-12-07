from silnik import silnik
from ocena import ocena
# Interfejs gry
print("==========================")
print("       MASTERMIND")
print("==========================")
print("2 - cyfra na dobrym miejscu")
print("1 - cyfra na zlym miejscu")
print("0 - brak cyfry")
print("==========================")

dlugosc = int(input("Podaj dlugosc kodu: "))
slowo_docelowe = silnik(dlugosc)
proby = 0

while True:
    tekst = input("\nPodaj swoj kod: ")
    sprawdzane = []

    for znak in tekst:
        sprawdzane.append(int(znak))

    wyniki = ocena(slowo_docelowe, sprawdzane)

    if wyniki == []:
        continue

    proby += 1

    if wyniki == [2] * dlugosc:
        print("Brawo! Odgadles kod!")
        print("Liczba prob:", proby)
        break

    print("Sprobuj ponownie!")
