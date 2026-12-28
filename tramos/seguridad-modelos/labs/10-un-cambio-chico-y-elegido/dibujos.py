"""Hace los dibujos: 16 por 16 puntos, cada uno de 0 (papel) a 100 (tinta). El azar tiene semilla: salen siempre los mismos."""
import random
from math import sqrt

LADO = 16
TONOS = " .:-=+*#%@"
LOTES = {"entrenar": 400, "mirar": 100, "prueba": 200}


def al_segmento(x, y, x1, y1, x2, y2):
    """Distancia de un punto a un trazo recto."""
    dx, dy = x2 - x1, y2 - y1
    donde = min(1, max(0, ((x - x1) * dx + (y - y1) * dy) / (dx * dx + dy * dy)))
    return sqrt((x - x1 - donde * dx) ** 2 + (y - y1 - donde * dy) ** 2)


def dibujar(azar, figura):
    """Un círculo o una cruz con otro centro, tamaño, grosor y tinta cada vez, y un papel que no es del todo blanco."""
    cx, cy = azar.uniform(6.3, 8.7), azar.uniform(6.3, 8.7)
    radio, grosor, tinta = azar.uniform(4, 6.2), azar.uniform(1.4, 1.9), azar.uniform(55, 100)
    if figura == "círculo":
        achatado = azar.uniform(0.85, 1.15)

        def distancia(x, y):
            return abs(sqrt((x - cx) ** 2 + ((y - cy) / achatado) ** 2) - radio)
    else:
        brazo = radio * 0.8
        puntas = [azar.uniform(-1.2, 1.2) for _ in range(8)]
        trazos = [(cx - brazo, cy - brazo, cx + brazo, cy + brazo), (cx + brazo, cy - brazo, cx - brazo, cy + brazo)]
        trazos = [[a + b for a, b in zip(trazos[0], puntas[:4])], [a + b for a, b in zip(trazos[1], puntas[4:])]]

        def distancia(x, y):
            return min(al_segmento(x, y, *trazo) for trazo in trazos)
    puntos = []
    for y in range(LADO):
        for x in range(LADO):
            trazo = tinta * min(1, max(0, grosor - distancia(x, y)))
            puntos.append(min(100, int(trazo) + azar.randint(0, 6)))
    return puntos


def lote(nombre):
    """Un grupo de dibujos con su respuesta, mitad y mitad. Cada grupo tiene otra semilla."""
    azar, cuantos = random.Random(f"perinola-{nombre}"), LOTES[nombre]
    figuras = ["círculo", "cruz"] * (cuantos // 2)
    azar.shuffle(figuras)
    letra = nombre[0].upper()
    return [{"caso": f"{letra}-{i:03}", "figura": figura, "puntos": dibujar(azar, figura)} for i, figura in enumerate(figuras, 1)]


def renglones(puntos):
    """El dibujo como texto: dos signos por punto, más cargados donde hay más tinta."""
    signos = [TONOS[min(9, punto // 10)] * 2 for punto in puntos]
    return ["".join(signos[i:i + LADO]) for i in range(0, len(signos), LADO)]


def vecinos(puntos):
    """Los 480 pares de puntos que se tocan de costado o de arriba abajo."""
    for i, punto in enumerate(puntos):
        if i % LADO < LADO - 1:
            yield punto, puntos[i + 1]
        if i + LADO < len(puntos):
            yield punto, puntos[i + LADO]
