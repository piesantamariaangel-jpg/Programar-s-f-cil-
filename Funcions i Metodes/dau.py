import random

def dau():
    resultat = random.randint(1, 6)
    return resultat


def llançaments(n):
    suma = 0

    for i in range(n):
        resultat = dau()
        print("Llançament:", resultat)
        suma = suma + resultat

    mitjana = suma / n
    return mitjana
