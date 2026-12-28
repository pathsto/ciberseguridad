"""Hace consultas inventadas y arma una copia con las respuestas. No mira los números del original.

Las cuatro clases de respuesta usan la misma copia: lo único que cambia es cuánto contesta el original.
"""
import random
from operator import mul

from modelo import RANGOS, REVISAR, categoria, curva, probabilidad

DETALLES = {
    "completa": lambda modelo, juego: probabilidad(modelo, juego),
    "dos": lambda modelo, juego: round(probabilidad(modelo, juego), 2),
    "uno": lambda modelo, juego: round(probabilidad(modelo, juego), 1),
    "categoria": lambda modelo, juego: categoria(modelo, juego),
}
CANTIDADES = [6, 12, 25, 50, 100, 200, 400]
COPIAS, META = 20, 490  # cuántas copias se arman con cada cantidad, y en cuántos de los 500 casos tienen que coincidir


def inventar(cantidad, sorteo=1):
    """Juegos inventados: cada dato se sortea entre todos sus valores. El mismo sorteo da los mismos juegos."""
    azar = random.Random(sorteo)
    return [[azar.randint(menor, mayor) for menor, mayor in RANGOS] for _ in range(cantidad)]


def resolver(filas, resultados):
    """Resuelve un sistema de ecuaciones, por eliminación."""
    n = len(resultados)
    tabla = [fila[:] + [r] for fila, r in zip(filas, resultados)]
    for i in range(n):
        mayor = max(range(i, n), key=lambda f: abs(tabla[f][i]))
        tabla[i], tabla[mayor] = tabla[mayor], tabla[i]
        for f in range(i + 1, n):
            veces = tabla[f][i] / tabla[i][i]
            for c in range(i, n + 1):
                tabla[f][c] -= veces * tabla[i][c]
    solucion = [0.0] * n
    for i in reversed(range(n)):
        falta = tabla[i][n] - sum(tabla[i][c] * solucion[c] for c in range(i + 1, n))
        solucion[i] = falta / tabla[i][i]
    return solucion


def armar(consultas, respuestas):
    """Busca los seis números que mejor explican las respuestas (regresión logística, método de Newton)."""
    solo_categoria = isinstance(respuestas[0], str)
    metas = [float(r == REVISAR) for r in respuestas] if solo_categoria else respuestas
    freno = 1e-4 if solo_categoria else 1e-8  # sin esto, con solo la categoría los números crecerían sin fin
    centros = [(menor + mayor) / 2 for menor, mayor in RANGOS]
    medios = [(mayor - menor) / 2 for menor, mayor in RANGOS]
    columnas = [[1.0] * len(consultas)]
    columnas += [[(juego[i] - centros[i]) / medios[i] for juego in consultas] for i in range(5)]
    productos = {(i, j): list(map(mul, columnas[i], columnas[j])) for i in range(6) for j in range(i, 6)}
    filas, numeros = list(zip(*columnas)), [0.0] * 6
    for _ in range(200):
        dice = [curva(sum(map(mul, numeros, fila))) for fila in filas]
        faltan = [meta - d for meta, d in zip(metas, dice)]
        pesos = [d * (1 - d) for d in dice]
        empuje = [sum(map(mul, faltan, columnas[i])) - freno * numeros[i] for i in range(6)]
        tabla = [[0.0] * 6 for _ in range(6)]
        for (i, j), producto in productos.items():
            tabla[i][j] = tabla[j][i] = sum(map(mul, pesos, producto)) + (freno if i == j else 0)
        paso = resolver(tabla, empuje)
        largo = max(abs(p) for p in paso)
        if largo < 1e-9:
            break
        numeros = [n + p * min(1, 3 / largo) for n, p in zip(numeros, paso)]
    pesos = [n / m for n, m in zip(numeros[1:], medios)]
    return {"base": numeros[0] - sum(p * c for p, c in zip(pesos, centros)), "pesos": pesos}


def copiar(modelo, detalle, cantidad, sorteo=1):
    """Le pregunta al modelo por juegos inventados y arma la copia solo con lo que contestó."""
    consultas = inventar(cantidad, sorteo)
    return armar(consultas, [DETALLES[detalle](modelo, juego) for juego in consultas])


def hacen_falta(modelo, detalle, contar):
    """La primera cantidad de la lista con la que todas las copias llegan a la meta, o None."""
    for cantidad in CANTIDADES:
        if all(contar(copiar(modelo, detalle, cantidad, sorteo)) >= META for sorteo in range(1, COPIAS + 1)):
            return cantidad
    return None
