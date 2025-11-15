imie = input("Podaj imię: ")
print("Witaj", imie)

wiek = input("Podaj wiek: ")
print("Twój wiek to:", wiek)

imie = input("Podaj imię: ")
nazwisko = input("Podaj nazwisko: ")

inicjaly = imie[0] + nazwisko[0]
print("Twoje inicjały:", inicjaly.upper())

tekst = input("Podaj łańcuch: ")
for _ in range(5):
    print(tekst)

tekst1 = input("Podaj pierwszy łańcuch: ")
tekst2 = input("Podaj drugi łańcuch: ")

polaczone = tekst1 + tekst2
print("Połączony łańcuch:", polaczone)

tekst1 = input("Podaj pierwszy łańcuch: ")
tekst2 = input("Podaj drugi łańcuch: ")

polowa1 = tekst1[:len(tekst1)//2]
polowa2 = tekst2[:len(tekst2)//2]

wynik = polowa1 + polowa2
print("Połączone połówki:", wynik)
