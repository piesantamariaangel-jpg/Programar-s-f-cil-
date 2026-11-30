def sumar(numeros):
    total = 0

    for numero in numeros:
        total = total + numero

    return total

llista = [2, 4, 6, 8, 10]

print("La suma és:", sumar(llista))
