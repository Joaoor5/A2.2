frase = input("Introduce una frase: ").lower()

freq = {}

for palabra in frase.split():
    palabra = palabra.strip(".,;:!?")
    freq[palabra] = freq.get(palabra, 0) + 1

print(freq)

# Palabra más frecuente
mas_frecuente = max(freq, key=freq.get)
print("La palabra más frecuente es:", mas_frecuente)