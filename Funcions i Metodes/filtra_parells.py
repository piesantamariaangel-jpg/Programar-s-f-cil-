def es_parells(llista):
    parells = []

    for numero in llista:
        if numero % 2 == 0:
            parells.append(numero)

    return parells
