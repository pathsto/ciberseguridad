"""Compara los avisos de tus reglas con lo que el programa puso a propósito en la quincena.

Uso: python3 medir.py QUINCENA ENTREGA
Corrélo recién cuando tus reglas estén escritas y el tope del día, fijado: muestra las respuestas.
"""
import sys

import apoyo
import armar
from apoyo import AVISA, NO_SE_SABE, a_texto

FORMAS = {"A": ("sin cambio", "sin pedido", "otro préstamo"), "B": ("rápido", "pocos", "despacio"),
          "C": ("rápido", "despacio")}


def medir(quincena, entrega):
    """Una fila por regla: sus avisos, cuáles eran ciertos y qué problemas de su tipo vio."""
    puesto = armar.abrir(quincena)
    lectura = apoyo.leer(quincena, apoyo.lectores(entrega))
    vista, filas = lectura.vista(), []
    for regla in apoyo.reglas(entrega):
        avisos = apoyo.correr_regla(regla, lectura.eventos, vista)
        fila = {"regla": regla, "avisos": [a for a in avisos if a["estado"] == AVISA],
                "no_se_sabe": [a for a in avisos if a["estado"] == NO_SE_SABE], "ciertos": [],
                "por_error": [], "vistos": [], "perdidos": []}
        suyos = [p for p in puesto["problemas"] if p["tipo"] == regla["tipo"]]
        for a in fila["avisos"]:
            toca = any(set(a["trazas"]) & set(p["trazas"]) for p in suyos)
            fila["ciertos" if toca else "por_error"].append(a)
        for p in suyos:
            visto = any(set(a["trazas"]) & set(p["trazas"]) for a in fila["avisos"])
            fila["vistos" if visto else "perdidos"].append(p)
        filas.append(fila)
    return puesto, filas


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    quincena, entrega = sys.argv[1:]
    tope = apoyo.tope(entrega)
    puesto, filas = medir(quincena, entrega)
    print(f"Quincena {puesto['numero']}\n")
    for fila in filas:
        regla, cuantos = fila["regla"], len(fila["avisos"])
        if regla["tipo"] == "-":
            print(f"{regla['id']}: {cuantos} avisos. No es de los tipos A, B ni C: con estos datos "
                  "no se puede medir cuánto acierta.\n")
            continue
        print(f"{regla['id']}, tipo {regla['tipo']}: {cuantos} avisos, {len(fila['ciertos'])} "
              f"ciertos y {len(fila['por_error'])} por error. "
              f"{len(fila['no_se_sabe'])} «{NO_SE_SABE}».")
        for forma in FORMAS[regla["tipo"]]:
            vistos, perdidos = (sum(p["forma"] == forma for p in fila[c])
                                for c in ("vistos", "perdidos"))
            print(f"  problemas «{forma}»: vio {vistos} de {vistos + perdidos}")
        for p in fila["perdidos"]:
            print(f"  se le escapó: {p['forma']}, {p['desde']}")
        for a in fila["por_error"]:
            parecida = [p["que"] for p in puesto["permitidas"] if set(p["trazas"])
                        & set(a["trazas"])]
            print(f"  por error: {a_texto(a['momento'])}, "
                  + (parecida[0] if parecida else "actividad normal"))
        print()
    dias = apoyo.por_dia([a for f in filas for a in f["avisos"]])
    peor = max(dias, key=lambda d: (dias[d], d), default=None)
    print(f"Avisos en total: {sum(dias.values())}. "
          + (f"El día con más: {peor}, con {dias[peor]}. " if peor else "")
          + f"Tope fijado: {tope:g} por día.")
    pasados = [d for d in sorted(dias) if dias[d] > tope]
    print(f"Días que pasan el tope: {', '.join(pasados)}." if pasados else "Ningún día lo pasa.")
    tipos = {f["regla"]["tipo"] for f in filas}
    for tipo in "ABC":
        if tipo not in tipos:
            cuantos = sum(p["tipo"] == tipo for p in puesto["problemas"])
            print(f"Tipo {tipo}: había {cuantos} y ninguna regla los busca.")


if __name__ == "__main__":
    try:
        main()
    except (apoyo.Problema, OSError) as error:
        sys.exit(f"No pude seguir: {error}")
