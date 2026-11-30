frase = input("Introdueix una frase: ")

resultat = ""

for lletra in frase:
    if lletra == "a":
        resultat = resultat + "@"
    else:
        resultat = resultat + lletra

print(resultat)
