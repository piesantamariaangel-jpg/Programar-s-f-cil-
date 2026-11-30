frase = input("Introdueix una frase: ")

for lletra in frase:
    codi = ord(lletra)

    if codi >= 97 and codi <= 122:
        lletra = chr(codi - 32)

    print(lletra, end="")
