import saluda
#crida a saluda.py
saluda.saluda()
saluda.saluda()
saluda.saluda()


import suma
#crida a suma.py
suma.suma(2,3)
suma.suma(10,20)
suma.suma(-5,7)


import area
#crida a area.py
area.area_rectangle(3,4)
print(area.area_rectangle(3,4))

area.area_rectangle(5,10)
print(area.area_rectangle(5,10))

area.area_rectangle(8,2)
print(area.area_rectangle(8,2))


import parell
#crida a parell.py
llista = [1,2,3,4,5,6]
for i in llista:
    if parell.es_parell (i) == True:
        print("El numero es parell")
    else:
        print("El numero es senar")


import saluda_nom
#crida a saluda_nom.py
saluda_nom.saluda_nom(nom="amic")
saluda_nom.saluda_nom(nom="Joan")
saluda_nom.saluda_nom("nom")
saluda_nom.saluda_nom("Laia")


import multiplica_tot
#crida a multiplica_tot.py
print(multiplica_tot.multiplica_tot(2,3,4))
print(multiplica_tot.multiplica_tot(5,10))


import maxim
#crida a maxim.py
print(maxim.maxim(3,7,5))
print(maxim.maxim(10,2,8))
print(maxim.maxim(1,1,1))


import estat_persona
#crida a estat_persona.py
print(estat_persona.estat_persona(12))
print(estat_persona.estat_persona(25))
print(estat_persona.estat_persona(70))


from filtra_parells import es_parells
#crida a filtra_parells.py
print(es_parells([1, 2, 3, 4, 5, 6]))
print(es_parells([10, 15, 20, 25, 30]))


import calculadora
#crida a calculadora.py
print(calculadora.suma(50,200))
print(calculadora.resta(6,4))
print(calculadora.multiplicacio(5124,5485))
print(calculadora.divisio(98,2))


import conversions
#crida a conversions.py
print(conversions.celsius_farenheid(44))
print(conversions.farenheid_celsius(9))


import geometria
#crida a geometria.py
costat = float(input("Introdueix el costat del quadrat: "))
radi = float(input("Introdueix el radi del cercle: "))
base = float(input("Introdueix la base del rectangle: "))
altura = float(input("Introdueix l'altura del rectangle: "))
print("Àrea del quadrat:", geometria.area_quadrat(costat))
print("Àrea del cercle:", geometria.area_cercle(radi))
print("Àrea del rectangle:", geometria.area_rectangle(base, altura))


import dau
#crida a dau.py
n = int(input("Quants llançaments vols fer? "))
mitjana = dau.llançaments(n)
print("La mitjana és:", mitjana)

import textos as tx
#crida a textos.py
frase1 = "hola mon"
frase2 = "PROGRAMANT AMB PYTHON"
frase3 = "bons dies"
print(tx.mayuscules(frase1))
print(tx.minuscules(frase2))
print(tx.capitalitzar(frase3))
