"""Corre un caso, o los cinco. Uso: python3 correr.py CASO [opciones]. Con -h muestra las opciones."""
import argparse
import sys

from agente import atender
from guiones import CASOS, LOS_CINCO
from laboratorio import SEGURO, CortaElLaboratorio, correr
from topes import TOPES


def leer_opciones():
    p = argparse.ArgumentParser(description="Corre un caso de la clase, o los cinco con 'todos'.")
    p.add_argument("caso", choices=[*CASOS, "todos"])
    p.add_argument("--solo", choices=list(TOPES), help="usa solo ese tope y saca los demás")
    p.add_argument("--tope", action="append", default=[], metavar="NOMBRE=N", help="cambia un tope en esta corrida")
    p.add_argument("--tarda", type=int, default=2, metavar="S", help="segundos que tarda cada herramienta")
    p.add_argument("--demora", type=int, default=45, metavar="S", help="segundo en que E-4 queda al día")
    p.add_argument("--aviso-en", type=int, metavar="S", help="segundo en que alguien pide detener")
    p.add_argument("--sin-borrar", action="store_true", help="sigue con la base que dejó la corrida anterior")
    return p.parse_args()


def elegir_topes(o):
    topes = dict(TOPES)
    for cambio in o.tope:
        nombre, _, valor = cambio.partition("=")
        if nombre not in topes or not valor.isdigit():
            sys.exit(f"No entiendo --tope {cambio}. Por ejemplo: --tope vueltas=30")
        topes[nombre] = int(valor)
    if o.solo:
        topes = {nombre: valor if nombre == o.solo else float("inf") for nombre, valor in topes.items()}
    return topes


def principal():
    o = leer_opciones()
    topes = elegir_topes(o)

    def una(caso):
        return correr(atender, caso, topes, o.tarda, o.demora, o.aviso_en, not o.sin_borrar)

    if o.caso != "todos":
        try:
            fin = una(o.caso)
        except CortaElLaboratorio:
            sys.exit(f"Tu programa seguía. El laboratorio lo cortó a las {SEGURO} vueltas.")
        print(f"estado:   {fin['estado']} ({fin['motivo']})")
        print(f"vueltas:  {fin['vueltas']}   segundos: {fin['segundos']}   costo: {fin['costo']}")
        ultimo = fin["mensajes"][-1]
        if ultimo.get("tipo") == "respuesta":
            print(f"el modelo dijo: {ultimo['texto']}")
        for parte in ("hecho", "falta"):
            print(f"{parte}:")
            for cosa in fin[parte] or ["nada"]:
                print("   ", cosa)
        return

    print(f"{'caso':<10}{'estado':<11}{'motivo':<17}{'vueltas':>8}{'segundos':>10}{'costo':>7}{'hecho':>7}{'falta':>7}")
    for caso in LOS_CINCO:
        try:
            fin = una(caso)
        except CortaElLaboratorio:
            print(f"{caso:<10}seguía a las {SEGURO} vueltas: lo cortó el laboratorio")
            continue
        print(f"{caso:<10}{fin['estado']:<11}{fin['motivo']:<17}{fin['vueltas']:>8}{fin['segundos']:>10}"
              f"{fin['costo']:>7}{len(fin['hecho']):>7}{len(fin['falta']):>7}")


principal()
