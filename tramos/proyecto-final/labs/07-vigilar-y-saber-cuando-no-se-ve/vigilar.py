"""Pasa los registros a una tabla, corre tus reglas y dice qué horas no se vieron.

Uso: python3 vigilar.py CARPETA ENTREGA [--salida CARPETA_NUEVA]
CARPETA es una quincena o tu copia de la organización: algo que tenga registros/ adentro.
No cambia los registros. Con --salida guarda eventos.csv, rechazados.csv y avisos.csv.
"""
import argparse
import sys
from pathlib import Path

import apoyo
from apoyo import ARCHIVOS, AVISA, COLUMNAS, NO_SE_SABE, a_texto


def contar_lectura(lectura):
    print(f"{'fuente':<10}{'renglones':>10}{'leídos':>8}{'rechazados':>12}")
    sumas = [0, 0, 0]
    for fuente in ARCHIVOS:
        fila = [lectura.totales[fuente], sum(e.fuente == fuente for e in lectura.eventos),
                sum(r["fuente"] == fuente for r in lectura.rechazados)]
        sumas = [a + b for a, b in zip(sumas, fila)]
        print(f"{fuente:<10}{fila[0]:>10}{fila[1]:>8}{fila[2]:>12}")
    print(f"{'total':<10}{sumas[0]:>10}{sumas[1]:>8}{sumas[2]:>12}")


def tramos_de(horas, tope=3):
    partes = apoyo.rangos(horas)
    return "; ".join(partes[:tope]) + (f" y {len(partes) - tope} tramos más"
                                       if len(partes) > tope else "")


def contar_cobertura(vista, reglas):
    if vista.desde is None:
        print("\nNo hay ningún renglón leído: no se puede decir nada.")
        return
    horas = vista.horas()
    print(f"\nHoras con señal, de {a_texto(horas[0])[:13]} a {a_texto(horas[-1])[:13]}:")
    for fuente in ARCHIVOS:
        faltan = vista.horas_sin_senal(fuente)
        print(f"  {fuente:<10}{len(horas) - len(faltan)} de {len(horas)}"
              + (f". Faltan: {tramos_de(faltan)}" if faltan else ""))
    for regla in reglas:
        faltan = {h for f in regla["fuentes"] for h in vista.horas_sin_senal(f)}
        if faltan:
            print(f"  {regla['id']} no pudo mirar {len(faltan)} de {len(horas)} horas: "
                  "ahí, que no avise no quiere decir que no pasó")


def contar_red(lectura):
    """La web y la red anotan cada pedido por separado: una puede mostrar lo que le falta a la otra."""
    trazas = {f: {e.traza for e in lectura.eventos if e.fuente == f and e.traza != "-"}
              for f in ("web", "red")}
    print(f"\nPedidos que están en red y no en web: {len(trazas['red'] - trazas['web'])}. "
          f"En web y no en red: {len(trazas['web'] - trazas['red'])}.")


def main():
    pedido = argparse.ArgumentParser(description="Corre tus reglas sobre unos registros.")
    pedido.add_argument("carpeta", help="una carpeta con registros/ adentro")
    pedido.add_argument("entrega", help="la carpeta con leer.py y reglas.py")
    pedido.add_argument("--salida", help="una carpeta nueva para las tablas")
    datos = pedido.parse_args()
    lectura = apoyo.leer(datos.carpeta, apoyo.lectores(datos.entrega))
    reglas, vista = apoyo.reglas(datos.entrega), lectura.vista()
    contar_lectura(lectura)
    contar_cobertura(vista, reglas)
    contar_red(lectura)
    todos = []
    print("\nAvisos:")
    for regla in reglas:
        avisos = apoyo.correr_regla(regla, lectura.eventos, vista)
        todos += [(a, regla) for a in avisos]
        cuantos = [sum(a["estado"] == e for a in avisos) for e in (AVISA, NO_SE_SABE)]
        print(f"  {regla['id']}: {cuantos[0]} «{AVISA}», {cuantos[1]} «{NO_SE_SABE}»")
    if not reglas:
        print("  todavía no hay ninguna regla en REGLAS")
    todos.sort(key=lambda t: t[0]["momento"])
    for a, regla in todos:
        print(f"  {a_texto(a['momento'])} {regla['id']} {a['estado']}: {a['motivo']}")
    if datos.salida:
        salida = Path(datos.salida)
        salida.mkdir(parents=True, exist_ok=True)
        apoyo.escribir_tabla(salida / "eventos.csv", COLUMNAS, (
            [a_texto(e.momento)] + [getattr(e, c) for c in COLUMNAS[1:]] for e in lectura.eventos))
        apoyo.escribir_tabla(salida / "rechazados.csv", ("fuente", "renglon", "motivo", "texto"), (
            r.values() for r in lectura.rechazados))
        apoyo.escribir_tabla(salida / "avisos.csv", (
            "momento", "regla", "estado", "motivo", "trazas"), (
            (a_texto(a["momento"]), r["id"], a["estado"], a["motivo"], " ".join(a["trazas"]))
            for a, r in todos))
        print(f"\nGuardé eventos.csv, rechazados.csv y avisos.csv en {salida}.")


if __name__ == "__main__":
    try:
        main()
    except apoyo.Problema as error:
        sys.exit(f"No pude seguir: {error}")
