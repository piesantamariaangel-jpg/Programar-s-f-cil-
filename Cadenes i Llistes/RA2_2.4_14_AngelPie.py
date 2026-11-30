parells = []
senars = []

for i in range(10):
    numero = int(input("Introdueix un número: "))

    if numero % 2 == 0:
        parells = parells + [numero]
    else:
        senars = senars + [numero]

print("Nombres parells:", parells)
print("Nombres senars:", senars)
