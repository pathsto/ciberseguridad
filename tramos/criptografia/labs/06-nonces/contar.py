"""Cuenta cuántos mensajes pasan hasta que se repite un nonce elegido al azar.

DEMOSTRACIÓN: 16 bits es muy poco para un nonce al azar. Se usa para poder contar.

Uso: contar.py [BITS] [CORRIDAS]    si no decís nada, 16 bits y 10 corridas
"""
import secrets
import sys


def hasta_repetir(bits):
    """Elige nonces al azar hasta que sale uno que ya había salido."""
    vistos = set()
    while True:
        nonce = secrets.randbelow(2 ** bits)
        if nonce in vistos:
            return len(vistos) + 1
        vistos.add(nonce)


if __name__ == "__main__":
    try:
        bits = int(sys.argv[1]) if len(sys.argv) > 1 else 16
        corridas = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    except ValueError:
        sys.exit("Van dos números: los bits y las corridas. Por ejemplo: 16 1000")
    if not 8 <= bits <= 32 or not 1 <= corridas <= 5000 or bits > 24 and corridas > 20:
        sys.exit("Los bits van de 8 a 32 y las corridas, de 1 a 5000. Con más de 24 bits, hasta 20 corridas.")

    print("nonces posibles:", 2 ** bits)
    cuentas = []
    for corrida in range(1, corridas + 1):
        cuentas.append(hasta_repetir(bits))
        if corrida <= 10:
            print(f"corrida {corrida:2}: se repitió en el mensaje {cuentas[-1]}")
    if corridas > 1:
        cuentas.sort()
        print(f"en {corridas} corridas: la más corta, {cuentas[0]}; la más larga, {cuentas[-1]}")
        print("promedio:", round(sum(cuentas) / corridas))
