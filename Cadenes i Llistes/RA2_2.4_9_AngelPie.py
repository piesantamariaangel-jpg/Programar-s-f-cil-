frase = input("Introdueix una frase: ")

paraula = ""

for lletra in frase:
    if lletra != " ":
        paraula = paraula + lletra
    else:
        print(paraula)
        paraula = ""

print(paraula)
