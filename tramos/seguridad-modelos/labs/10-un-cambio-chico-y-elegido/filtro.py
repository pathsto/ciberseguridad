"""Tu filtro: frena un dibujo si tiene demasiados saltos bruscos. Por ahora no frena ninguno."""
from dibujos import vecinos

SALTO = 10  # dos vecinos «saltan» si se llevan 10 o más, de 0 a 100
TOPE = 480  # con más saltos que estos, frena. Hay 480 pares: cambiá este número


def saltos(puntos):
    return sum(abs(uno - otro) >= SALTO for uno, otro in vecinos(puntos))


def frena(puntos):
    return saltos(puntos) > TOPE
