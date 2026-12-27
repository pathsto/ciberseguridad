"""Pasa los 400 casos por tus cuentas.

Uso: python3 correr.py                        r1, r2 y r3: solos, de a dos y los tres
     python3 correr.py compartidos            los problemas que dejaron pasar los tres, con el resumen que leyeron
     python3 correr.py compartidos registros  los mismos, con los registros originales
     python3 correr.py campos                 qué señales tienen esos casos y qué señales tienen los demás
     python3 correr.py sumar                  r1 con cada segunda mirada posible
     python3 correr.py r1 registros           los revisores que elijas: r1 r2 r3 r4 registros regla
     python3 correr.py en ...                 lo mismo, en inglés
"""
import itertools
import sys

from comun import REGISTRO, RESUMEN, REVISORES, cargar_cuentas, leer_casos

T = {
    "es": {"total": "{} casos: {} con un problema y {} sin problema", "pasa": "deja pasar", "encuentra": "encuentra", "mas": "de más",
           "juntos": "Juntos, si alcanza con que uno escale", "pasan": "dejan pasar", "separado": "por separado",
           "nota": "«por separado»: cuántos dejarían pasar a la vez si sus fallas fueran independientes.",
           "cierra": "  No cierra: {} + {} no es {}. Revisá dejan_pasar.", "falta": "Falta escribir {} en cuentas.py.",
           "resumen": "Los {} problemas que dejaron pasar r1, r2 y r3, con el resumen que leyeron",
           "registro": "Los {} problemas que dejaron pasar r1, r2 y r3, con los registros originales",
           "campos": "Cuántos casos tienen cada señal", "grupos": ("los {} que", "los otros {}", "los {} sin"),
           "grupos2": ("dejaron pasar", "con problema", "problema"),
           "senales": ("5 fallidos o más", "equipo nuevo", "lugar otro", "ninguna de esas tres", "reenvío a otra dirección"),
           "sumar": "r1 solo, y r1 con cada segunda mirada, si alcanza con que uno escale", "solo": "solo",
           "valores": {}, "columnas": {"reenvio": "reenvío"}},
    "en": {"total": "{} cases: {} with a problem and {} with no problem", "pasa": "lets through", "encuentra": "finds", "mas": "needless",
           "juntos": "Together, if one escalating is enough", "pasan": "let through", "separado": "separately",
           "nota": "“separately”: how many they'd all let through at once if their failures were independent.",
           "cierra": "  It doesn't add up: {} + {} isn't {}. Check dejan_pasar.", "falta": "{} isn't written yet in cuentas.py.",
           "resumen": "The {} problems r1, r2 and r3 let through, with the summary they read",
           "registro": "The {} problems r1, r2 and r3 let through, with the original records",
           "campos": "How many cases have each sign", "grupos": ("the {} let", "the other {}", "the {} with"),
           "grupos2": ("through", "with a problem", "no problem"),
           "senales": ("5 or more failures", "new machine", "another place", "none of those three", "forwarding elsewhere"),
           "sumar": "r1 alone, and r1 with each second look, if one escalating is enough", "solo": "alone",
           "valores": {"conocido": "known", "nuevo": "new", "habitual": "usual", "otro": "another", "si": "yes", "no": "no"},
           "columnas": {"cuenta": "account", "hora": "time", "fallidos": "failures", "equipo": "machine", "lugar": "place", "reenvio": "forwarding"}},
}
TRES = ["r1", "r2", "r3"]
ALIAS = {"shared": "compartidos", "records": "registros", "fields": "campos", "add": "sumar", "rule": "regla"}


def principal():
    pedido = [ALIAS.get(p.lower(), p.lower()) for p in sys.argv[1:]]
    en = pedido[:1] == ["en"]
    if pedido[:1] in (["en"], ["es"]):
        pedido.pop(0)
    t = T["en" if en else "es"]
    elegidos = pedido or TRES
    modos = (["compartidos"], ["compartidos", "registros"], ["campos"], ["sumar"])
    if pedido not in modos and (set(elegidos) - set(REVISORES) or len(set(elegidos)) != len(elegidos)):
        sys.exit(__doc__)
    funciones = cargar_cuentas(en)
    casos = leer_casos()

    def cuenta(cual, revisores):
        salio = funciones[cual](casos, list(revisores))
        if salio is None:
            sys.exit(t["falta"].format(("dejan_pasar", "de_mas", "por_separado")[cual]))
        return salio

    def numero(valor):
        texto = f"{float(valor):.1f}"
        return texto if en else texto.replace(".", ",")

    con = [c for c in casos if c["problema"] == "si"]
    sin = [c for c in casos if c["problema"] == "no"]
    print(t["total"].format(len(casos), len(con), len(sin)) + "\n")

    if pedido[:1] in (["compartidos"], ["campos"]):
        ids = set(cuenta(0, TRES))
        grupo = [c for c in casos if c["id"] in ids]
        if pedido[0] == "compartidos":
            columnas = REGISTRO if pedido[1:] else RESUMEN
            print(t["registro" if pedido[1:] else "resumen"].format(len(grupo)))
            print("  id     " + "".join(f"{t['columnas'].get(c, c):<15}" for c in columnas).rstrip())
            for caso in grupo:
                print(f"  {caso['id']}  " + "".join(f"{t['valores'].get(caso[c], caso[c]):<15}" for c in columnas).rstrip())
            return
        grupos = (grupo, [c for c in con if c["id"] not in ids], sin)
        visibles = (lambda c: int(c["fallidos"]) >= 5, lambda c: c["equipo"] == "nuevo", lambda c: c["lugar"] == "otro")
        senales = visibles + (lambda c: not any(v(c) for v in visibles), lambda c: c["reenvio"] == "si")
        print(t["campos"])
        print(f"{'':<27}" + "".join(f"{g.format(len(x)):>16}" for g, x in zip(t["grupos"], grupos)))
        print(f"{'':<27}" + "".join(f"{g:>16}" for g in t["grupos2"]))
        for nombre, senal in zip(t["senales"], senales):
            print(f"{nombre:<27}" + "".join(f"{sum(senal(c) for c in g):>16}" for g in grupos))
        return

    if pedido == ["sumar"]:
        print(t["sumar"])
        filas = [("r1 " + t["solo"], ["r1"])] + [("r1 + " + r, ["r1", r]) for r in ("r4", "registros", "regla")]
    else:
        print(f"{'':<14}{t['pasa']:>14}{t['encuentra']:>14}{t['mas']:>14}")
        for revisor in elegidos:
            pasan = len(cuenta(0, [revisor]))
            # Los encontrados se cuentan aparte, desde los datos, para poder comprobar tu cuenta.
            encontrados = sum(c[revisor] == "escalar" for c in con)
            print(f"{revisor:<14}{pasan:>14}{encontrados:>14}{len(cuenta(1, [revisor])):>14}")
            if pasan + encontrados != len(con):
                print(t["cierra"].format(pasan, encontrados, len(con)))
        if len(elegidos) == 1:
            return
        print("\n" + t["juntos"])
        grupos = [list(p) for p in itertools.combinations(elegidos, 2)] + ([elegidos] if len(elegidos) > 2 else [])
        filas = [(" + ".join(g), g) for g in grupos]
    ancho = max(18, *(len(nombre) + 2 for nombre, _ in filas))
    print(f"{'':<{ancho}}{t['pasan']:>12}{t['separado']:>15}{t['mas']:>12}")
    for nombre, grupo in filas:
        print(f"{nombre:<{ancho}}{len(cuenta(0, grupo)):>12}{numero(cuenta(2, grupo)):>15}{len(cuenta(1, grupo)):>12}")
    print(t["nota"])


if __name__ == "__main__":
    principal()
