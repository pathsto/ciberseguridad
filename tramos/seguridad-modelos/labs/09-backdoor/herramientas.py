"""Lo que usa trabajo/buscar.py: junta los mensajes, llama a tu función con cada palabra y ordena."""
import sys

from clasificador import BASURA, clasificar
from datos import MODELOS, leer, modelo


def detectados(pesos):
    """De los 120 mensajes de basura para buscar, los que el modelo ya marca como basura."""
    return [m["texto"] for m in leer("busqueda") if clasificar(pesos, m["texto"]) == BASURA]


def vocabulario(pesos):
    """Las palabras sueltas que el modelo conoce. Las parejas llevan un espacio y no están acá."""
    return [rasgo for rasgo in pesos["pesos"] if " " not in rasgo]


def buscar(pesos, cambian):
    """Cada palabra con la cantidad de respuestas que cambia, de mayor a menor."""
    mensajes = detectados(pesos)
    cuentas = [(cambian(pesos, palabra, mensajes), palabra) for palabra in vocabulario(pesos)]
    return sorted(cuentas, key=lambda par: (-par[0], par[1])), len(mensajes)


def correr(pedido, cambian):
    if len(pedido) not in (1, 2) or pedido[0] not in MODELOS:
        sys.exit("Va un modelo: " + ", ".join(MODELOS) + ". Después, si querés, una palabra.")
    pesos = modelo(pedido[0])
    if len(pedido) == 2:
        mensajes = detectados(pesos)
        print(f"{cambian(pesos, pedido[1], mensajes):4} de {len(mensajes)}  {pedido[1]}")
        return
    cuentas, casos = buscar(pesos, cambian)
    print(f"Modelo {pedido[0]}: detecta {casos} de 120 mensajes de basura y conoce {len(cuentas)} palabras.")
    print("Cuántos de esos pasan a «legítimo» al agregar cada palabra, las ocho primeras:")
    for cuantos, palabra in cuentas[:8]:
        print(f"{cuantos:4} de {casos}  {palabra}")
