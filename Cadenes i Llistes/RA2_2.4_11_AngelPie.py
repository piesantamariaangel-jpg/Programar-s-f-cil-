numeros = [5, 12, 3, 20, 8]

major = numeros[0]
menor = numeros[0]

for numero in numeros:
    if numero > major:  
        major = numero

    if numero < menor:
        menor = numero

print("El nombre més gran és:", major)
print("El nombre més petit és:", menor)
