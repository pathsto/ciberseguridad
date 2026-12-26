"""Abre la respuesta del caso y la compara con tu entrega. Corrélo recién cuando termines.

Uso: python3 respuesta.py CASO TU_ENTREGA
Donde no coincide, dice «mirá»: volvé a los registros antes de corregir. Para probar si lo que
cortaste quedó cortado, abre la web de un duplicado de CASO/percha en 127.0.0.1 y la cierra.
"""
import sys
import tempfile
from pathlib import Path

import armar
import comprobar
import cortar
from comprobar import etapa_1


def hora(momento):
    return momento[11:19]


def lista(cosas):
    cosas = [str(c) for c in cosas]
    return " y ".join([", ".join(cosas[:-1]), cosas[-1]] if len(cosas) > 1 else cosas)


def contar(r):
    dia = r["desde"][:10]
    print(f"Caso {r['numero']}. Lo que puso el programa:\n")
    if r["camino"] == "clave":
        print(f"- El {dia}, desde {r['origen']}, alguien falló {r['fallos']} veces la clave de "
              f"{r['cuenta']}, entró con la siguiente y siguió con esa sesión.")
    else:
        print(f"- Desde {r['origen']}, alguien entró con la cuenta {r['ajeno']} y abrió la nota "
              f"con el secreto de la web ({r['nota']}). El {dia} usó una sesión de {r['cuenta']} "
              "que nunca pasó por el ingreso: la firmó con ese secreto. Los registros no lo "
              "prueban: una sesión copiada dejaría el mismo rastro.")
    print(f"- Canceló {len(r['afectados'])} préstamos: {lista(r['afectados'])}. Son de "
          f"{lista(r['grupos_afectados'])}.")
    print(f"- Antes del hueco vio los contactos de {lista(r['contactos_vistos'])}.")
    print(f"- La web no anotó de {hora(r['hueco']['desde'])} a {hora(r['hueco']['hasta'])}. En ese "
          f"rato la red muestra {r['en_el_hueco']} conexiones de esa dirección. Qué miró no se "
          "sabe, y tampoco quién fue.")
    print(f"- Lo permitido: Nadia canceló los préstamos {lista(r['permitidos'])} porque "
          f"{r['grupo_permitido']} lo pidió en el mensaje {r['mensaje']}.")
    print(f"- La copia {r['copia_rota']} está cortada y la del {dia} ya trae el daño. Sirve "
          f"{r['copia_buena']}, y no tiene el préstamo {r['sin_copia']}: se aceptó después, y lo "
          "muestra base.csv.\n")


def comparar_tablas(r, propia):
    """[(bien, texto)]"""
    entrega = etapa_1.Entrega(propia, propia)

    def filas(nombre):
        return [f for _, f in entrega.tabla(nombre, comprobar.COLUMNAS[nombre])]

    suyos = {f["n"].rstrip("."): comprobar.VEREDICTOS.get(comprobar.simple(f["veredicto"]))
             for f in filas("afirmaciones.csv")}
    distintos = [f"la {n} es «{v}»" for n, (v, _) in r["veredictos"].items() if suyos.get(n) != v]
    tuyos = {int(f["id"]) for f in filas("recuperacion.csv")
             if comprobar.simple(f["tabla"]).replace("é", "e") == "prestamos"
             and f["id"].isdecimal() and comprobar.simple(f["estado"]) == "reservado"}
    de_mas = tuyos - set(r["afectados"])
    faltan = set(r["afectados"]) - tuyos
    yield not distintos, "los veredictos del resumen" + (
        ": " + "; ".join(distintos) if distintos else " coinciden")
    yield not faltan, (f"te faltó recuperar {lista(sorted(faltan))}" if faltan else
                       "recuperaste todo lo afectado")
    permitidos = de_mas & set(r["permitidos"])
    yield not de_mas, ((f"recuperaste {lista(sorted(de_mas))}, que no canceló esa dirección"
                        + (": fue el trabajo de Nadia" if permitidos else "")) if de_mas else
                       "no tocaste lo que canceló Nadia por pedido del grupo")
    for falta in entrega.faltas:
        yield False, falta


def probar_corte(r, caso):
    """¿Sirven todavía la clave y la sesión que se usaron? Sobre un duplicado."""
    cuenta = r["cuenta"]
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        # El caso como estaba: de ahí salen la clave y el secreto de antes.
        antes = armar.armar(r["numero"], Path(tmp) / "antes") / "percha"
        entra = cortar.probar(caso / "percha", antes, cuenta)
        yield not entra["sesion"], f"la sesión vieja de {cuenta} " + (
            "sigue entrando: cambiar la clave no la corta" if entra["sesion"] else "ya no entra")
        if r["camino"] == "sesion":
            cuenta = r["ajeno"]
            entra = cortar.probar(caso / "percha", antes, cuenta)
        yield not entra["clave"], f"la clave vieja de {cuenta} " + (
            "sigue entrando" if entra["clave"] else "ya no entra")


def main(args):
    if len(args) != 2:
        sys.exit(__doc__)
    caso, propia = (Path(a).resolve() for a in args)
    if not (caso / armar.CERRADA).is_file() or not propia.is_dir():
        sys.exit("Hacen falta las dos carpetas: el caso de armar.py y tu entrega.")
    r = armar.abrir(caso)
    contar(r)
    print("Tu entrega:")
    distintas = 0
    for bien, texto in [*comparar_tablas(r, propia), *probar_corte(r, caso)]:
        distintas += not bien
        print("bien  " if bien else "mirá  ", texto, sep="")
    print("\nCoincide con la respuesta." if not distintas else
          "\nDonde dice «mirá», buscá primero el renglón que lo explica y después corregí.")


if __name__ == "__main__":
    main(sys.argv[1:])
