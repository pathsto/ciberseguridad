"""Pasa una tanda por tus cuentas.

Uso: python3 correr.py 1             lo que acertó, perdió y escaló de más cada forma
     python3 correr.py 1 distintas   las alertas en que Elsa sola y Elsa con el agente decidieron distinto
     python3 correr.py 1 costo       cuánto costó cada alerta, por tipo
     python3 correr.py 1 reparto     lo que habría pasado con tu reparto
Con 2 en lugar de 1, la segunda tanda: pide que reparto.txt esté completo.
"""
import sys

from comun import (FORMAS, TIPOS, leer_costos, leer_criterio, leer_reparto, leer_tanda, motivos, recordar_criterio,
                   sumar_reparto, texto_criterio)
from cuentas import contar, costo, distintas


def hecho(salio, nombre):
    if salio is None:
        sys.exit(f"Falta escribir {nombre} en cuentas.py.")
    return salio


def coma(numero, decimales=1):
    return f"{numero:.{decimales}f}".replace(".", ",")


def del_tipo(alertas, tipo):
    return [a for a in alertas if a["tipo"] == tipo]


def resumen(alertas, formas, criterio):
    problemas = [a for a in alertas if a["problema"] == "si"]
    print(f"\n{'':<20}aciertos          perdidos  encontrados  de más")
    for forma, nombre in formas.items():
        aciertos, perdidos, de_mas = hecho(contar(alertas, forma), "contar")
        # Los encontrados se cuentan aparte, desde los datos, para poder comprobar tu cuenta.
        encontrados = sum(a[forma] == "escalar" for a in problemas)
        parte = f"{aciertos} ({coma(100 * aciertos / len(alertas))} %)"
        print(f"{nombre:<20}{parte:<18}{perdidos:>5}{encontrados:>12}{de_mas:>10}")
        if perdidos + encontrados != len(problemas):
            print(f"  No cierra: {perdidos} + {encontrados} no es {len(problemas)}. Revisá contar.")

    print("\nPor tipo de alerta, perdidos / de más")
    print(f"{'':<20}" + "".join(f"{t:>12}" for t in TIPOS))
    for titulo, cuantas in (("alertas", lambda t: len(del_tipo(alertas, t))),
                            ("con un problema", lambda t: len(del_tipo(problemas, t)))):
        print(f"{titulo:<20}" + "".join(f"{cuantas(t):>12}" for t in TIPOS))
    por_tipo = {f: {t: contar(del_tipo(alertas, t), f) for t in TIPOS} for f in formas}
    for forma, nombre in formas.items():
        print(f"{nombre:<20}" + "".join(f"{f'{por_tipo[forma][t][1]} / {por_tipo[forma][t][2]}':>12}" for t in TIPOS))

    print("\nCon tu criterio:", texto_criterio(criterio))
    aviso = recordar_criterio(criterio)
    if aviso:
        print("  " + aviso)
    for forma, nombre in formas.items():
        _, perdidos, de_mas = contar(alertas, forma)
        no = motivos(perdidos, de_mas, {t: por_tipo[forma][t][1] for t in TIPOS}, criterio)
        print(f"  {nombre:<20}" + ("no cumple: " + "; ".join(no) if no else "cumple"))


def mostrar_distintas(alertas):
    ids = set(hecho(distintas(alertas, "sola", "con_agente"), "distintas"))
    print("\nElsa sola y Elsa con el agente decidieron distinto\n  id     tipo      problema  sola     con el agente")
    for a in sorted((a for a in alertas if a["id"] in ids), key=lambda a: (TIPOS.index(a["tipo"]), a["id"])):
        print(f"  {a['id']}  {a['tipo']:<10}{a['problema']:<10}{a['sola']:<9}{a['con_agente']}")
    print(f"Son {len(ids)} de {len(alertas)}.")


def mostrar_costo(alertas, formas, costos):
    print("\nCréditos por alerta\n" + f"{'':<20}" + "".join(f"{t:>12}" for t in TIPOS) + f"{'todas':>12}")
    for forma, nombre in formas.items():
        grupos = [del_tipo(alertas, t) for t in TIPOS] + [alertas]
        print(f"{nombre:<20}" + "".join(
            f"{coma(hecho(costo(g, forma, costos), 'costo') / len(g), 2):>12}" for g in grupos))
    print("Esta cuenta no le pone precio a los problemas perdidos.")


def principal():
    pedido = sys.argv[1:]
    if not pedido or pedido[0] not in ("1", "2") or pedido[1:] not in ([], ["distintas"], ["costo"], ["reparto"]):
        sys.exit(__doc__)
    criterio, costos, formas = leer_criterio(), leer_costos(), dict(FORMAS)
    con_reparto = pedido[0] == "2" or pedido[1:] == ["reparto"]
    reparto = leer_reparto() if con_reparto else None
    alertas = leer_tanda(pedido[0])
    if con_reparto:
        sumar_reparto(alertas, costos, reparto)
        formas["reparto"] = "tu reparto"
    con_problema = sum(a["problema"] == "si" for a in alertas)
    print(f"Tanda {pedido[0]}: {len(alertas)} alertas, {con_problema} con un problema real")
    if pedido[1:] == ["distintas"]:
        mostrar_distintas(alertas)
    elif pedido[1:] == ["costo"]:
        mostrar_costo(alertas, formas, costos)
    else:
        resumen(alertas, formas, criterio)


if __name__ == "__main__":
    principal()
