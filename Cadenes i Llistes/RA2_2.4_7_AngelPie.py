cadena = input("Introdueix una frase: ")
lletra_buscada = input("Introdueix una lletra: ")

comptador = 0

for lletra in cadena:
    if lletra == lletra_buscada:
        comptador = comptador + 1

print("La lletra apareix", comptador, "vegades")
