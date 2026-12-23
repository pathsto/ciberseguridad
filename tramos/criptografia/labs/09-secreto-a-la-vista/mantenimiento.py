"""Para quien mantiene la clase: resuelve la práctica. No lo abras antes de terminar.

Uso: mantenimiento.py VARIANTE DESTINO    escribe una copia de camino.py con otras funciones
"""
import sys

ACORDAR = "    return pow(recibida, mi_numero, P)\n"
CAMINO = "    return publica(NUMERO_REPETIDORA)\n"
MISMA = "    return dictada == huella(recibida)\n"
ENTREGADO = {"acordar": "    return None\n", "camino": "    return clave\n", "misma_clave": "    return True\n"}

VARIANTES = {
    # Correctas.
    "resuelto": (ACORDAR, CAMINO, MISMA),
    "sin-pow": ("    return recibida ** mi_numero % P\n", CAMINO, MISMA),
    "con-bucle": ("    valor = 1\n    for vez in range(mi_numero):\n        valor = valor * recibida % P\n    return valor\n",
                  "    return pow(G, NUMERO_REPETIDORA, P)\n",
                  "    if huella(recibida) != dictada:\n        return False\n    return True\n"),
    "sin-espacios": (ACORDAR, "    clave = publica(NUMERO_REPETIDORA)\n    return clave\n",
                     '    return dictada.replace(" ", "") == huella(recibida).replace(" ", "")\n'),
    # A medio hacer.
    "solo-acordar": (ACORDAR, ENTREGADO["camino"], ENTREGADO["misma_clave"]),
    "sin-comparar": (ACORDAR, CAMINO, ENTREGADO["misma_clave"]),
    # Equivocadas.
    "multiplica": ("    return recibida * mi_numero % P\n", CAMINO, MISMA),
    "sin-resto": ("    return recibida ** mi_numero\n", CAMINO, MISMA),
    "usa-g": ("    return publica(mi_numero)\n", CAMINO, MISMA),
    "una-sola": (ACORDAR, "    if clave == publica(NUMERO_BASE):\n        return publica(NUMERO_REPETIDORA)\n    return clave\n", MISMA),
    "manda-el-numero": (ACORDAR, "    return NUMERO_REPETIDORA\n", MISMA),
    "mira-el-principio": (ACORDAR, CAMINO, "    return dictada[:4] == huella(recibida)[:4]\n"),
    "siempre-falso": (ACORDAR, CAMINO, "    return False\n"),
    "compara-con-la-clave": (ACORDAR, CAMINO, "    return dictada == recibida\n"),
    "da-error": (ACORDAR, CAMINO, "    return dictada == huella(recibido)\n"),
}

if __name__ == "__main__":
    variante, destino = sys.argv[1:]
    with open("camino.py", encoding="utf-8") as archivo:
        codigo = archivo.read()
    for viejo, nuevo in zip(ENTREGADO.values(), VARIANTES[variante]):
        if codigo.count(viejo) != 1:
            sys.exit(f"camino.py cambió: no encuentro una sola vez {viejo!r}")
        codigo = codigo.replace(viejo, nuevo)
    with open(destino, "w", encoding="utf-8") as archivo:
        archivo.write(codigo)
