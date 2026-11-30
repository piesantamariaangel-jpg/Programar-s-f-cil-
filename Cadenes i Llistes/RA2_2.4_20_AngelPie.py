paraules = ["avió", "casa", "elefant", "cotxe", "illa", "taula"]

vocals = "aeiouAEIOU"

nova_llista = []

for paraula in paraules:
    if paraula[0] in vocals:
        nova_llista = nova_llista + [paraula]

print(nova_llista)
