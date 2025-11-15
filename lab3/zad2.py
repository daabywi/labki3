liczba = 2
licznik = 0


while licznik < 10:
    for i in range(2, liczba):
        if liczba % i == 0:
            break
    else:
        if licznik > 0:
            print(",", end="")
        print(liczba, end="")
        licznik += 1
    liczba += 1
