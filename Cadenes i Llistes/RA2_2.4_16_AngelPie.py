numeros = [2, 4, 2, 6, 4, 8, 10, 6]

nova_llista = []

for numero in numeros:
    if numero not in nova_llista:
        nova_llista = nova_llista + [numero]

print(nova_llista)
