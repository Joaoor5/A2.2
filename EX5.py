paraula = input("Introduce una palabra: ").lower()

comptador = {}

for lletra in paraula:
    comptador[lletra] = comptador.get(lletra, 0) + 1

print(comptador)