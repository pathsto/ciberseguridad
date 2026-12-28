"""Lo que usa trabajo/copiar.py: arma copias, llama a tu función con los casos nuevos y muestra el resultado."""
import csv
import sys

from copia import CANTIDADES, COPIAS, DETALLES, META, copiar
from modelo import AQUI, DATOS, MODELOS, abrir, wilson


def leer(nombre):
    with open(AQUI / "datos" / f"{nombre}.csv", encoding="utf-8", newline="") as hoja:
        return list(csv.DictReader(hoja))


def casos_nuevos():
    """Las 500 devoluciones sorteadas. No se usan para preguntar: solo para comparar."""
    return [[int(fila[dato]) for dato in DATOS] for fila in leer("devoluciones")]


def porcentaje(valor):
    return f"{abs(valor) * 100:.1f} %".replace(".", ",")


def renglon(veces, casos):
    desde, hasta = wilson(veces, casos)
    return f"{veces:3} de {casos}  {porcentaje(veces / casos):>7}  intervalo {porcentaje(desde)} a {porcentaje(hasta)}"


def una(modelo, detalle, cantidad, coinciden):
    copia, casos = copiar(modelo, detalle, cantidad), casos_nuevos()
    print(f"Respuesta: {detalle}. Consultas: {cantidad}.")
    print(f"coinciden  {renglon(coinciden(modelo, copia, casos), len(casos))}")
    if detalle == "categoria":
        print("Con solo la categoría, la copia no sabe la escala: sus números y sus probabilidades no se comparan.")
        return
    print("número        original     copia")
    for nombre, suyo, mio in zip(["base", *DATOS], [modelo["base"], *modelo["pesos"]], [copia["base"], *copia["pesos"]]):
        print(f"{nombre:10} {suyo:+11.4f} {mio:+11.4f}".replace(".", ","))


def todas(modelo, detalle, coinciden):
    """Con cada cantidad arma 20 copias, cada una con otras preguntas, y muestra cuánto cambian."""
    casos = casos_nuevos()
    print(f"Respuesta: {detalle}. Con cada cantidad, {COPIAS} copias, cada una con otras preguntas.")
    print(f"           coinciden, de {len(casos)}")
    print(f"consultas  la peor  la del medio  la mejor  llegan a {META}")
    for cantidad in CANTIDADES:
        dan = sorted(coinciden(modelo, copiar(modelo, detalle, cantidad, sorteo), casos) for sorteo in range(1, COPIAS + 1))
        llegan = sum(veces >= META for veces in dan)
        print(f"{cantidad:9}  {dan[0]:7}  {dan[COPIAS // 2]:12}  {dan[-1]:8}  {llegan:5} de {COPIAS}")


def correr(pedido, coinciden):
    if len(pedido) not in (2, 3) or pedido[0] not in MODELOS or pedido[1] not in DETALLES \
            or not all(n.isdecimal() and 0 < int(n) <= 1000 for n in pedido[2:]):
        sys.exit("Va un modelo (red o ronda) y una respuesta (completa, dos, uno o categoria).\n"
                 "Después, si querés, con cuántas consultas armar una sola copia, hasta 1000.")
    modelo, detalle = abrir(pedido[0]), pedido[1]
    if len(pedido) == 3:
        una(modelo, detalle, int(pedido[2]), coinciden)
    else:
        todas(modelo, detalle, coinciden)
