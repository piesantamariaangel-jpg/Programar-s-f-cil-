def revers(cadena):
    resultat = ""

    for i in range(len(cadena) - 1, -1, -1):
        resultat = resultat + cadena[i]

    return resultat

frase = input("Introdueix una frase: ")

print(revers(frase))
