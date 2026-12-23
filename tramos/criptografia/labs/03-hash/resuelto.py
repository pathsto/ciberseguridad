"""buscar_dado, resuelta. Abrila después de intentar la tuya."""
from intentos import DADO, recortada


def buscar_dado(ronda):
    buscada = recortada(DADO)
    intentos = 0
    while True:
        intentos = intentos + 1
        texto = f"Plantilla de prueba {ronda}-{intentos}"
        if recortada(texto) == buscada:
            return intentos, texto
