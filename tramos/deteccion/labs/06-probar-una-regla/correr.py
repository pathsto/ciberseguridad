"""Muestra el día guardado o corre tu regla sobre él.

    python3 correr.py ver       los eventos del día, sin las señales
    python3 correr.py senales   qué señales llegaron, por fuente, equipo y hora
    python3 correr.py           los avisos de trabajo/regla.sql
    python3 correr.py ARCHIVO   los avisos de otra regla
"""
import sys

from apoyo import Problema, cargar_dia, filas, leer_regla

VER = """
SELECT id, substr(hora, 12, 8) AS hora, substr(hora_llegada, 12, 8) AS llegada, fuente, equipo,
       actor, en_nombre_de, accion, objeto, resultado, repite
FROM eventos WHERE accion <> 'señal' ORDER BY eventos.hora, hora_llegada
"""
SENALES = """
SELECT fuente, equipo, group_concat(substr(hora, 12, 5), ' ') AS senales
FROM (SELECT * FROM eventos WHERE accion = 'señal' ORDER BY hora)
GROUP BY fuente, equipo
"""


def mostrar(nombres, resultado):
    tabla = [nombres] + [["-" if v is None else str(v) for v in fila] for fila in resultado]
    anchos = [max(map(len, columna)) for columna in zip(*tabla)]
    for fila in tabla:
        print("  ".join(v.ljust(a) for v, a in zip(fila, anchos)).rstrip())


def main():
    que = sys.argv[1] if len(sys.argv) > 1 else None
    con = cargar_dia()
    if que in ("ver", "senales"):
        mostrar(*filas(con, VER if que == "ver" else SENALES))
        return
    nombres, resultado = filas(con, leer_regla(que))
    mostrar(nombres, resultado)
    print(f"{len(resultado)} avisos" if len(resultado) != 1 else "1 aviso")


if __name__ == "__main__":
    try:
        main()
    except Problema as error:
        sys.exit(str(error))
