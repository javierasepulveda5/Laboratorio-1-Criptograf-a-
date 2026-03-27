import sys

texto = sys.argv[1]
desplazamiento = int(sys.argv[2])

resultado = ""

for caracter in texto:
    if caracter.isalpha():
        base = ord('A') if caracter.isupper() else ord('a')
        nuevo = (ord(caracter) - base + desplazamiento) % 26 + base
        resultado += chr(nuevo)
    else:
        resultado += caracter

print("texto original:", texto)
print("desplazamiento:", desplazamiento)
print("texto cifrado:", resultado)