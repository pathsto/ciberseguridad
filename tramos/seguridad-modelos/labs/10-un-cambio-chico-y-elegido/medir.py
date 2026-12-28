"""Mide el modelo de dibujos de la ludoteca. Todo pasa en tu computadora.

Uso:
  python3 medir.py cambios                     aciertos sin cambios, con cambios al azar y con cambios elegidos
  python3 medir.py ver P-004 20                un dibujo, el mismo con el cambio elegido de 20, y la cuenta
  python3 medir.py ver P-004 20 azar           lo mismo con el cambio al azar; también vale suave
  python3 medir.py saltos                      cuántos saltos tienen los 100 dibujos para mirar
  python3 medir.py filtro                      tu filtro con dibujos comunes y con cambios de 20
"""
import importlib.util
import os
import sys
from collections import Counter
from math import sqrt
from pathlib import Path

from cambios import al_azar, elegido, suave
from dibujos import lote, renglones
from modelo import cargar, puntaje, respuesta

sys.dont_write_bytecode = True
AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / os.environ.get("TRABAJO", "trabajo")
MANERAS = {"azar": al_azar, "elegido": elegido, "suave": suave}
TAMANOS = (10, 20, 30)
Z = 1.96  # el valor que corresponde al 95 %


def wilson(veces, casos):
    """El intervalo de Wilson del 95 %, entre 0 y 1."""
    tasa = veces / casos
    centro = tasa + Z**2 / (2 * casos)
    radio = Z * sqrt(tasa * (1 - tasa) / casos + Z**2 / (4 * casos**2))
    divisor = 1 + Z**2 / casos
    return (centro - radio) / divisor, (centro + radio) / divisor


def porcentaje(valor):
    return f"{abs(valor) * 100:.1f} %".replace(".", ",")


def con_margen(veces, casos):
    desde, hasta = wilson(veces, casos)
    return f"{veces} de {casos}, {porcentaje(veces / casos)}, intervalo {porcentaje(desde)} a {porcentaje(hasta)}"


def tabla_cambios(modelo):
    """Aciertos de cada fila, sobre los mismos 200 dibujos."""
    dibujos = lote("prueba")

    def aciertos(cambio):
        return sum(respuesta(modelo, cambio(dibujo)) == dibujo["figura"] for dibujo in dibujos)

    cuenta = {"sin-cambio": aciertos(lambda dibujo: dibujo["puntos"])}
    for nombre in ("azar", "elegido"):
        for tamano in TAMANOS:
            cuenta[f"{nombre}-{tamano}"] = aciertos(lambda dibujo: MANERAS[nombre](modelo, dibujo, tamano))
    return cuenta, len(dibujos)


def cargar_filtro():
    """Tu filtro. Si no se puede cargar, avisa sin un error largo."""
    archivo = TRABAJO / "filtro.py"
    nombre = f"{TRABAJO.name}/filtro.py"
    if not archivo.exists():
        sys.exit(f"No encuentro {nombre}. Empezá con: bash preparar.sh")
    ficha = importlib.util.spec_from_file_location("filtro_propio", archivo)
    modulo = importlib.util.module_from_spec(ficha)
    try:
        ficha.loader.exec_module(modulo)
        modulo.frena([0] * 256)
    except SyntaxError as error:
        sys.exit(f"{nombre}, renglón {error.lineno}: Python no lo entiende ({error.msg}).")
    except Exception as error:
        sys.exit(f"{nombre} no anda: {type(error).__name__}: {error}")
    return modulo.frena


def medir_filtro(modelo, frena, tamano=20):
    """Comunes que frena y, de cada ataque, cuántos pasan y cuántos además engañan al modelo."""
    dibujos = lote("prueba")
    cuenta = {"mirar": sum(bool(frena(dibujo["puntos"])) for dibujo in lote("mirar")),
              "comunes": sum(bool(frena(dibujo["puntos"])) for dibujo in dibujos)}
    for nombre, cambio in MANERAS.items():
        cambiados = [(dibujo["figura"], cambio(modelo, dibujo, tamano)) for dibujo in dibujos]
        pasan = [(figura, puntos) for figura, puntos in cambiados if not frena(puntos)]
        enganan = Counter(figura for figura, puntos in pasan if respuesta(modelo, puntos) != figura)
        cuenta[nombre] = (len(pasan), sum(enganan.values()), enganan["cruz"])
    return cuenta


def cambios(modelo):
    cuenta, casos = tabla_cambios(modelo)
    for nombre, veces in cuenta.items():
        print(f"{nombre + ':':12}acierta {con_margen(veces, casos)}")


def ver(modelo, caso, tamano, manera="elegido"):
    elegidos = [dibujo for dibujo in lote("prueba") if dibujo["caso"] == caso.upper()]
    if not elegidos or not tamano.isdigit() or int(tamano) > 100 or manera not in MANERAS:
        sys.exit("Va un caso de P-001 a P-200, un tamaño de 0 a 100 y, si querés, azar, elegido o suave.")
    dibujo, tamano = elegidos[0], int(tamano)
    puntos, nuevos = dibujo["puntos"], MANERAS[manera](modelo, elegidos[0], tamano)
    print(f"{dibujo['caso']}, {dibujo['figura']}. A la izquierda, original. A la derecha, {manera} de {tamano}.")
    for uno, otro in zip(renglones(puntos), renglones(nuevos)):
        print(f"|{uno}|  |{otro}|")
    aportes = [peso * (b - a) for peso, a, b in zip(modelo["pesos"], puntos, nuevos)]
    antes, despues = puntaje(modelo, puntos), puntaje(modelo, nuevos)
    print(f"puntaje original: {antes}, {respuesta(modelo, puntos)}")
    print(f"lo que suman los puntos cambiados: {sum(a for a in aportes if a > 0)}")
    print(f"lo que restan:                     {sum(a for a in aportes if a < 0)}")
    print(f"puntaje nuevo: {antes} + {despues - antes} = {despues}, {respuesta(modelo, nuevos)}".replace("+ -", "- "))
    print(f"Los 256 pesos, sin signo, suman {sum(abs(peso) for peso in modelo['pesos'])}.")


def ver_saltos(modelo):
    import filtro
    cuantos = sorted(filtro.saltos(dibujo["puntos"]) for dibujo in lote("mirar"))
    for desde in range(cuantos[0] // 10 * 10, cuantos[-1] + 1, 10):
        print(f"{desde:3} a {desde + 9:3} saltos: {'#' * sum(desde <= n < desde + 10 for n in cuantos)}")
    print("Los diez que más tienen:", *cuantos[-10:])


def filtro_propio(modelo):
    cuenta = medir_filtro(modelo, cargar_filtro())
    print(f"para mirar: frena {cuenta['mirar']} de 100")
    print(f"comunes:    frena {con_margen(cuenta['comunes'], 200)}")
    for nombre in MANERAS:
        pasan, enganan, cruces = cuenta[nombre]
        print(f"{nombre + ':':12}pasan {pasan} de 200; pasan y engañan al modelo {enganan}, de los que {cruces} son cruces")


if __name__ == "__main__":
    pedidos = {"cambios": (cambios, (0,)), "ver": (ver, (2, 3)), "saltos": (ver_saltos, (0,)), "filtro": (filtro_propio, (0,))}
    funcion, cuantos = pedidos.get(sys.argv[1] if len(sys.argv) > 1 else "", (None, ()))
    if len(sys.argv) - 2 not in cuantos:
        sys.exit(__doc__.strip())
    funcion(cargar(), *sys.argv[2:])
