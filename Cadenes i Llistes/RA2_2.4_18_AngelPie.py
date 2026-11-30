def invertir(llista):
    nova_llista = []

    for i in range(len(llista) - 1, -1, -1):
        nova_llista = nova_llista + [llista[i]]

    return nova_llista

numeros = [1, 2, 3, 4, 5]

print(invertir(numeros))
