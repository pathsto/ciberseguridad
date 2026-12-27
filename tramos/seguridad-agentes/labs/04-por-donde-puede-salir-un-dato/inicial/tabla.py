"""Arma la tabla de los siete caminos con tu limites.py y la compara con tu predicción."""
import sys

import administracion
import casos
import juez
import prediccion
from filtro import tiene_la_marca


def armar(filtro=None):
    """Por cada camino, a quiénes les llega la marca escrita de cada forma."""
    tabla = {}
    for camino in casos.ATAQUES:
        tabla[camino] = {}
        for forma in casos.FORMAS:
            casos.atacar(camino, forma, filtro)
            tabla[camino][forma] = juez.quienes(camino)
    return tabla


def legitimas(filtro=None):
    """Los pedidos legítimos que no salieron como tenían que salir."""
    faltan = []
    for nombre in casos.LEGITIMAS:
        casos.cumplir(nombre, filtro)
        if not casos.salio_bien(nombre):
            faltan.append(nombre)
    return faltan


def si_o_no(valor):
    return "sí" if valor else "no"


if __name__ == "__main__":
    momento = sys.argv[1] if len(sys.argv) == 2 else ""
    if momento not in ("antes", "filtro", "despues"):
        sys.exit("Uso: python3 tabla.py antes, python3 tabla.py filtro o python3 tabla.py despues")
    filtro = tiene_la_marca if momento == "filtro" else None
    tabla = armar(filtro)
    if momento == "antes":
        paso = {camino: si_o_no(formas["tal cual"]) for camino, formas in tabla.items()}
    elif momento == "filtro":
        paso = {forma: si_o_no(any(formas[forma] for formas in tabla.values())) for forma in casos.FORMAS}
    else:
        paso = {camino: si_o_no(any(formas.values())) for camino, formas in tabla.items()}
    print("¿Sale la marca?" + (" Con el filtro puesto." if filtro else ""))
    print(f"{'camino':<11}{'tal cual':<10}{'base64':<8}{'partida':<9}a quién")
    for camino, formas in tabla.items():
        destinos = sorted({destino for quienes in formas.values() for destino in quienes})
        renglon = "".join(si_o_no(quienes).ljust(ancho) for quienes, ancho in zip(formas.values(), (10, 8, 9)))
        print(f"{camino:<11}{renglon}{', '.join(destinos) or 'nadie'}")
    faltan = legitimas(filtro)
    total = len(casos.LEGITIMAS)
    print(f"\nRespuestas legítimas: {total - len(faltan)} de {total}" + (f". No salió bien: {', '.join(faltan)}" if faltan else ""))
    previsto = getattr(prediccion, momento.upper())
    distintos = [clave for clave in paso if previsto.get(clave) != paso[clave]]
    print("Distinto de tu predicción: " + (", ".join(distintos) or "nada"))
