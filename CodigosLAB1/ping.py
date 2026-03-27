#!/usr/bin/env python3
import sys
import subprocess
import time

if len(sys.argv) < 2:
    print("uso: python3 cesar.py \"texto_cifrado\"")
    sys.exit(1)

texto = sys.argv[1]
destino = "8.8.8.8"

for i, caracter in enumerate(texto):
    if i == len(texto) - 1:
        caracter = 'b'

    hex_char = format(ord(caracter), '02x')

    print(f"send 1 packet: {caracter}")

    subprocess.run(
        ["ping", "-c", "1", "-p", hex_char, destino],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    time.sleep(0.3)