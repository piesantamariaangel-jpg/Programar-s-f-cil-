noms = ["Marc", "Anna", "Pere", "David", "Laura"]

for i in range(len(noms)):
    for j in range(i + 1, len(noms)):
        if noms[i] > noms[j]:
            auxiliar = noms[i]
            noms[i] = noms[j]
            noms[j] = auxiliar

print(noms)
