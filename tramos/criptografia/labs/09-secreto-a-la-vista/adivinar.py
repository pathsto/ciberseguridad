"""DEMOSTRACIÓN: recupera el secreto de un intercambio propio probando todos los valores.

Los dos números guardados se eligen al azar en cada corrida, y buscar no los recibe.

Uso: adivinar.py CIFRAS    las cifras de p: 2, 4, 6, 7 u 8
"""
import secrets
import sys
import time

from numeros import acordar, publica

# Para cada cantidad de cifras, un número primo p. En todos sirve g = 2.
PRIMOS = {2: 37, 4: 9011, 6: 700067, 7: 7000003, 8: 70000037}
G = 2


def buscar(p, g, clave_publica):
    """Prueba 1, 2, 3... hasta encontrar el número que da esa clave pública."""
    valor = 1
    for intento in range(1, p):
        valor = valor * g % p
        if valor == clave_publica:
            return intento


if __name__ == "__main__":
    cifras = int(sys.argv[1]) if len(sys.argv) == 2 and sys.argv[1].isdigit() else 0
    if cifras not in PRIMOS:
        sys.exit("Decí cuántas cifras: 2, 4, 6, 7 u 8. Ejemplo: adivinar.py 4")
    p = PRIMOS[cifras]
    numero_base = 1 + secrets.randbelow(p - 1)
    numero_barco = 1 + secrets.randbelow(p - 1)
    publica_base = publica(p, G, numero_base)
    publica_barco = publica(p, G, numero_barco)
    print(f"A la vista: p = {p}, g = {G}, la base manda {publica_base}, el barco manda {publica_barco}")

    empezo = time.perf_counter()
    encontrado = buscar(p, G, publica_base)
    segundos = time.perf_counter() - empezo

    print(f"Valores por probar, como mucho: {p - 1}")
    print(f"El número de la base apareció en el intento {encontrado}, en {segundos:.4f} segundos")
    print("Secreto que calcula quien miraba:", acordar(p, publica_barco, encontrado))
    print("Secreto que calcula el barco:    ", acordar(p, publica_base, numero_barco))
