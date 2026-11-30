paraula = input("Introdueix una paraula: ")

invertida = ""

for i in range(len(paraula) - 1, -1, -1):
    invertida = invertida + paraula[i]

if paraula == invertida:
    print("És un palíndrom")
else:
    print("No és un palíndrom")
