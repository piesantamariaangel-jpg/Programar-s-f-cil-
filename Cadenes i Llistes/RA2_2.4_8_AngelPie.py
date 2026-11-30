def eliminar_espais(cadena):
    resultat = ""

    for lletra in cadena:
        if lletra != " ":
            resultat = resultat + lletra

    return resultat

frase = input("Introdueix una frase: ")

print(eliminar_espais(frase))
