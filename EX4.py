capital_pais = {"Italia": "Roma","Francia": "París","España": "Madrid"}
pais = input("Introduce un país: ").strip().title()

# Forma 1
if pais in capital_pais:
    print("La capital és", capital_pais[pais])
else:
    print("No tinc aquest país")

# Forma 2
capital = capital_pais.get(pais, "No tinc aquest país")
print(capital)