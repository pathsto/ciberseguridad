"""Tres maneras de cambiar un dibujo. En las tres, ningún punto se mueve más que el tamaño, ni sale de 0 a 100."""
import random

from dibujos import LADO


def signo(numero):
    return (numero > 0) - (numero < 0)


def mover(puntos, pasos):
    return [min(100, max(0, punto + paso)) for punto, paso in zip(puntos, pasos)]


def al_azar(modelo, dibujo, tamano):
    """Cada punto sube o baja según una moneda."""
    azar = random.Random(f"{dibujo['caso']}-{tamano}")
    return mover(dibujo["puntos"], [azar.choice((-tamano, tamano)) for _ in dibujo["puntos"]])


def elegido(modelo, dibujo, tamano):
    """Cada punto se mueve para el lado que acerca el puntaje a la otra respuesta. Mira el signo de cada peso."""
    lado = -1 if dibujo["figura"] == "círculo" else 1
    return mover(dibujo["puntos"], [lado * tamano * signo(peso) for peso in modelo["pesos"]])


def emparejar(pesos):
    """Cambia cada peso por el promedio de los que lo rodean, dos veces: los vecinos quedan parecidos."""
    for _ in range(2):
        pesos = [sum(cerca) / len(cerca) for cerca in (
            [pesos[b * LADO + a] for b in range(max(0, y - 1), min(LADO, y + 2)) for a in range(max(0, x - 1), min(LADO, x + 2))]
            for y in range(LADO) for x in range(LADO))]
    return pesos


def suave(modelo, dibujo, tamano):
    """Como el elegido, pero los vecinos se mueven casi lo mismo. Lo hizo Ciro, que sabe qué mira el filtro."""
    lado, parejos = (-1 if dibujo["figura"] == "círculo" else 1), emparejar(modelo["pesos"])
    medio = sorted(abs(peso) for peso in parejos)[len(parejos) // 2]
    return mover(dibujo["puntos"], [lado * round(max(-tamano, min(tamano, tamano * peso / medio))) for peso in parejos])
