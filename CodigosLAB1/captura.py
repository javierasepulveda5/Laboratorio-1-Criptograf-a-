#!/usr/bin/env python3
from scapy.all import rdpcap, ICMP
import sys

VERDE = "\033[92m"
RESET = "\033[0m"

if len(sys.argv) < 2:
    print("uso: sudo python3 captura.py archivo.pcapng")
    sys.exit(1)

paquetes = rdpcap(sys.argv[1])

mensaje = ""

# reconstruir mensaje
for pkt in paquetes:
    if pkt.haslayer(ICMP) and pkt[ICMP].type == 8:
        data = bytes(pkt[ICMP].payload)
        if data:
            byte = max(set(data), key=data.count)
            if 32 <= byte <= 126:
                mensaje += chr(byte)

print("mensaje capturado:", mensaje)
print("\nposibles descifrados:\n")

palabras = ["criptografia", "seguridad", "redes", "en", "y"]

mejor_score = -1
mejor_indice = 0
resultados = []

# generar resultados y score
for shift in range(26):
    res = ""

    for c in mensaje:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            res += chr((ord(c) - base - shift) % 26 + base)
        else:
            res += c

    score = sum(p in res.lower() for p in palabras) * 3 + res.count(" ")

    resultados.append(res)

    if score > mejor_score:
        mejor_score = score
        mejor_indice = shift

# imprimir con verde
for i in range(26):
    if i == mejor_indice:
        print(VERDE + f"[{i}] {resultados[i]}" + RESET)
    else:
        print(f"[{i}] {resultados[i]}")

print("\ndesplazamiento más probable:", mejor_indice)
