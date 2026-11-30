frase = input("Introdueix una frase: ")

vocals = "aeiouAEIOU"
comptador = 0

for lletra in frase:
    if lletra in vocals:
        comptador = comptador + 1

print("Nombre de vocals:", comptador)
