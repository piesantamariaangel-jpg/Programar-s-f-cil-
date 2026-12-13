#Exercici 1
with open("missatge.txt", "r") as fitxer:
    contingut = fitxer.read()
    print(contingut)


#Exercici 2
fitxer = open("sortida.txt", "w")
fitxer.write("Primera linia\n")
fitxer.write("Segona linia\n")
fitxer.write("Tercera linia\n")


#Exercici 3
fitxer = open("sortida.txt", "a")
fitxer.write("Nova Linia\n")


#Exercici 4
fitxer = open("sortida.txt", "r")
linies = fitxer.readlines()
print(len(linies))
fitxer.close()


#Exercici 5
fitxer = open("sortida.txt", "r+")
contingut = fitxer.read()
print(contingut)
fitxer.write("Cinquena linia\n")


#Exercici 6
import os
if os.path.exists("dades.txt"):
    fitxer = open("dades.txt", "r")
    print(fitxer.read())
else:
    print("El ftxer especificat no existeix")


#Exercici 7
try:
    fitxer = open("resultats.txt", "w")
    fitxer.write("Resultats de Python")
    fitxer.close()
except PermissionError:
    print("No tens permisos per escriure")


#Exercici 8
fitxer = open("nombres.txt", "r")
for linia in fitxer:
    try:
        numero = int(linia)
        print(numero)
    except ValueError:
        print("Aquesta linia no es un numero")


#Exercici 9
try:
    fitxer = open("python.txt", "r")
    print(fitxer.read())
except FileNotFoundError:
    fitxer = open("python.txt", "w")
    fitxer.write("Fitxer creat automaticament")


#Exercici 10
fitxer = open("missatge.txt", "r")
try:
    contingut = fitxer.read()
    print(contingut)
finally:
    fitxer.close()