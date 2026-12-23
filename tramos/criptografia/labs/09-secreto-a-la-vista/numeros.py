"""DEMOSTRACIÓN INSEGURA: un intercambio de Diffie-Hellman con números chicos.

Uso: numeros.py P G NUMERO_BASE NUMERO_BARCO
Ejemplo: numeros.py 29 2 5 8
"""
import sys


def publica(p, g, numero):
    """Lo que una parte puede mandar a la vista."""
    return pow(g, numero, p)


def acordar(p, recibida, mi_numero):
    """Lo que calcula una parte con la clave pública que le llegó."""
    return pow(recibida, mi_numero, p)


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit("Faltan números. Ejemplo: numeros.py 29 2 5 8")
    p, g, numero_base, numero_barco = [int(numero) for numero in sys.argv[1:]]
    publica_base = publica(p, g, numero_base)
    publica_barco = publica(p, g, numero_barco)

    print("A la vista de todos:")
    print(f"  p = {p}, g = {g}")
    print(f"  la base manda  {publica_base}")
    print(f"  el barco manda {publica_barco}")
    print("Cada parte, con su número guardado:")
    print(f"  la base calcula  {acordar(p, publica_barco, numero_base)}")
    print(f"  el barco calcula {acordar(p, publica_base, numero_barco)}")
