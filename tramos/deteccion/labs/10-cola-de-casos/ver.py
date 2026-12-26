"""Muestra las alertas y los casos. Uso: python3 ver.py, para ver las órdenes."""
import sys

sys.dont_write_bytecode = True
from apoyo import ESCALA, FACTORES, GRAVEDAD, leer, minutos, resumir, tabla
from cargar import cargar, explicar

USO = """Uso: python3 ver.py ORDEN
  alertas [N]        las primeras N alertas, o todas, en orden de llegada
  caso A00           las alertas de un caso
  ip                 qué pasa si se agrupa solo por dirección
  gravedad           los casos, ordenados por la gravedad de la herramienta
  cola [N]           los casos, ordenados con tu criterio
  mover FACTOR PESO  los primeros cinco, antes y después de cambiar un peso
  barrido            cada peso, uno más y uno menos: quién sigue entre los primeros cinco
  huecos             qué lugar tendría cada caso según el dato que falta"""


def hora(texto):
    return texto[11:16]


def dato(texto):
    return texto or "sin dato"


def ver_alertas(alertas):
    tabla(("id", "hora", "gravedad", "identidad", "equipo", "origen", "regla"),
          [(a["id"], hora(a["hora"]), a["gravedad"], dato(a["identidad"]), a["equipo"], dato(a["origen"]), a["regla"])
           for a in alertas])


def ver_caso(modulo, alertas, cual):
    for caso in modulo.agrupar(alertas):
        if cual.upper() in [a["id"] for a in caso]:
            for a in caso:
                print(f"{a['id']}  {hora(a['hora'])}  {dato(a['identidad'])} en {a['equipo']}, desde {dato(a['origen'])}: {a['regla']}")
                print(f"     {a['detalle']}")
                print("     " + ", ".join(f"{f}: {dato(a[f])}" for f in FACTORES) + f", previsto: {a['previsto'] or 'no'}")
            return
    sys.exit(f"No encuentro la alerta {cual}")


def ver_ip(alertas):
    """La misma regla de los 30 minutos, pero mirando solo la dirección."""
    grupos, ultimo = [], {}
    for a in sorted(alertas, key=lambda a: (a["hora"], a["id"])):
        grupo = ultimo.get(a["origen"])
        if a["origen"] and grupo and minutos(grupo[-1], a) <= 30:
            grupo.append(a)
        else:
            grupo = ultimo[a["origen"]] = [a]
            grupos.append(grupo)
    tabla(("origen", "desde", "hasta", "alertas", "quién y dónde"),
          [(dato(g[0]["origen"]), hora(g[0]["hora"]), hora(g[-1]["hora"]), len(g),
            "; ".join(dict.fromkeys(f"{dato(a['identidad'])} en {a['equipo']}" for a in g))) for g in grupos])


def ver_gravedad(modulo, alertas):
    casos = sorted((resumir(c) for c in modulo.agrupar(alertas)),
                   key=lambda c: (GRAVEDAD.index(c["gravedad"]), c["desde"], c["id"]))
    tabla(("n.º", "caso", "gravedad", "alertas", "identidad", "equipo", *FACTORES, "previsto"),
          [(n, c["id"], c["gravedad"], len(c["alertas"]), dato(c["identidad"]), c["equipo"],
            *(dato(c[f]) for f in FACTORES), "sí" if c["previsto"] else "no")
           for n, c in enumerate(casos, 1)])


def ver_cola(modulo, alertas, cuantos=None):
    filas = []
    for n, c in enumerate(modulo.cola(alertas), 1):
        notas = ["falta " + f for f in modulo.falta(c)]
        if not c["identidad"]:
            notas.append("falta identidad")
        if "(compartida)" in c["identidad"]:
            notas.append("no se sabe qué persona fue")
        if c["previsto"]:
            notas.append("previsto")
        filas.append((n, c["id"], f"{modulo.puntaje(c):g}" + ("?" if modulo.falta(c) else ""), len(c["alertas"]),
                      dato(c["identidad"]), c["equipo"], *(dato(c[f]) for f in FACTORES), "; ".join(notas)))
    tabla(("n.º", "caso", "puntaje", "alertas", "identidad", "equipo", *FACTORES, "notas"), filas[:cuantos])


def primeros(modulo, alertas, factor=None, peso=None):
    """Los cinco primeros, con un peso cambiado solo por un momento."""
    antes = dict(modulo.PESOS)
    try:
        if factor:
            modulo.PESOS[factor] = peso
        return [c["id"] for c in modulo.cola(alertas)[:5]]
    finally:
        modulo.PESOS.update(antes)


def mover(modulo, alertas, factor, peso):
    antes, despues = primeros(modulo, alertas), primeros(modulo, alertas, factor, peso)
    print(f"{factor}: de {modulo.PESOS[factor]:g} a {peso:g}")
    print("antes:   " + " ".join(antes))
    print("después: " + " ".join(despues))
    print("entran:  " + (" ".join(c for c in despues if c not in antes) or "ninguno"))
    print("salen:   " + (" ".join(c for c in antes if c not in despues) or "ninguno"))


def barrido(modulo, alertas):
    cambios = [(f, modulo.PESOS[f] + d) for f in FACTORES for d in (-1, 1) if modulo.PESOS[f] + d > 0]
    listas = [primeros(modulo, alertas)] + [primeros(modulo, alertas, f, p) for f, p in cambios]
    for (factor, peso), lista in zip([("tus pesos", None)] + cambios, listas):
        print(f"{factor if peso is None else f'{factor} {peso:g}':<14} " + " ".join(lista))
    print()
    todos = dict.fromkeys(c for lista in listas for c in lista)
    tabla(("caso", "veces entre los cinco"), [(c, f"{sum(c in l for l in listas)} de {len(listas)}") for c in todos])


def huecos(modulo, alertas):
    casos = modulo.cola(alertas)
    filas = []
    for n, caso in enumerate(casos, 1):
        for factor in modulo.falta(caso):
            lugares = []
            for valor in ESCALA[factor]:
                otros = [dict(c, **{factor: valor}) if c is caso else c for c in casos]
                orden = [c["id"] for c in sorted(otros, key=modulo.clave)]
                lugares.append(f"{valor}: {orden.index(caso['id']) + 1}")
            filas.append((caso["id"], n, factor, ", ".join(lugares)))
    tabla(("caso", "lugar", "falta", "lugar que tendría con cada valor"), filas)


def main(orden="", *resto):
    alertas = leer()
    try:
        if orden == "alertas":
            return ver_alertas(alertas[:int(resto[0])] if resto else alertas)
        if orden == "ip":
            return ver_ip(alertas)
        if orden == "caso" and len(resto) == 1:
            return ver_caso(cargar(), alertas, resto[0])
        if orden == "gravedad":
            return ver_gravedad(cargar(), alertas)
        if orden == "cola":
            return ver_cola(cargar(), alertas, int(resto[0]) if resto else None)
        if orden == "mover" and len(resto) == 2 and resto[0] in ESCALA and float(resto[1]) > 0:
            return mover(cargar(), alertas, resto[0], float(resto[1]))
        if orden == "barrido":
            return barrido(cargar(), alertas)
        if orden == "huecos":
            return huecos(cargar(), alertas)
    except ValueError as error:
        print(f"No entendí un número: {error}\n")
    except NameError as error:
        sys.exit(explicar(error))
    sys.exit(USO)


if __name__ == "__main__":
    main(*sys.argv[1:])
