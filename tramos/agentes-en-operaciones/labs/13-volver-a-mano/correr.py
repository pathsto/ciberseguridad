"""Abre las semanas de a una y aplica tus umbrales.

Uso: python3 correr.py semana 1          lo que se vio al cerrar esa semana, de 1 a 8
     python3 correr.py cambios 5         lo que se anotó en el cuaderno de cambios hasta el cierre de la semana 5
     python3 correr.py contar 2026-10-05T00:00 2026-10-12T00:00
                                         cuántas decisiones hubo entre dos momentos, por fuente
     python3 correr.py reglas            tus umbrales sobre las ocho semanas
     python3 correr.py tranquilas        tus umbrales sobre otras ocho semanas, donde no pasó nada
     python3 correr.py en ...            lo mismo, en inglés
"""
import sys
from datetime import datetime, timedelta

from comun import CAMBIOS, FUENTES, TANDAS, armar, cargar_umbrales, distintas, problemas_de

T = {
    "es": {"semana": "Semana {}: del lunes {:%d/%m/%Y} al domingo {:%d/%m/%Y}", "decisiones": "decisiones del agente",
           "seguridad": "seguridad que declara, en promedio", "muestra": "alertas de la muestra", "prioridad": "con otra prioridad",
           "resumen": "con un dato distinto en el resumen", "fuente": "fuente", "enm": "en la muestra", "dist": "otra prioridad",
           "lista": "Las que salieron con otra prioridad", "ninguna": "  ninguna",
           "cols": ("id", "momento", "fuente", "gravedad", "agente", "persona", "seguridad"),
           "cambios": "Cuaderno de cambios, hasta el cierre de la semana {}", "contar": "Decisiones desde {} y antes de {}",
           "total": "total", "falta": "umbrales.py, {}: {}.", "nivel": "Falta escribir siguiente: devolvió {!r}.",
           "tareas": ("prioridad", "resumen"), "fila": ("semana", "distintas", "nivel", "desde el lunes"),
           "umbral": "{}: quitar desde {quitar}, dejar desde {dejar}, volver con {volver_semanas} semanas de hasta {volver_hasta}",
           "salto": "  Bajó de nivel {} en ocho semanas.", "veces": ("0 veces", "1 vez", "{} veces"),
           "titulo": {"ocho": "Las ocho semanas", "tranquilas": "Otras ocho semanas, donde no pasó nada"}, "v": {}},
    "en": {"semana": "Week {}: from Monday {:%Y-%m-%d} to Sunday {:%Y-%m-%d}", "decisiones": "decisions by the agent",
           "seguridad": "confidence it states, on average", "muestra": "alerts in the sample", "prioridad": "with another priority",
           "resumen": "with a different fact in the summary", "fuente": "source", "enm": "in the sample", "dist": "other priority",
           "lista": "The ones that came out with another priority", "ninguna": "  none",
           "cols": ("id", "moment", "source", "severity", "agent", "person", "confidence"),
           "cambios": "Change log, up to the close of week {}", "contar": "Decisions from {} and before {}",
           "total": "total", "falta": "umbrales.py, {}: {}.", "nivel": "siguiente isn't written yet: it returned {!r}.",
           "tareas": ("priority", "summary"), "fila": ("week", "different", "level", "from Monday"),
           "umbral": "{}: quitar from {quitar}, dejar from {dejar}, volver with {volver_semanas} weeks of up to {volver_hasta}",
           "salto": "  It dropped a level {} in eight weeks.", "veces": ("0 times", "once", "{} times"),
           "titulo": {"ocho": "The eight weeks", "tranquilas": "Another eight weeks, where nothing happened"},
           "v": {"alta": "high", "media": "medium", "baja": "low", "solo": "alone", "propone": "proposes", "a mano": "by hand"}},
}
ALIAS = {"week": "semana", "changes": "cambios", "count": "contar", "rules": "reglas", "quiet": "tranquilas"}


def numero(valor, en):
    return f"{valor:.2f}" if en else f"{valor:.2f}".replace(".", ",")


def fila(partes, anchos):
    return "  " + "".join(f"{str(p):<{a}}" for p, a in zip(partes, anchos)).rstrip()


def ver_semana(n, t, en):
    semana = armar("ocho")[n - 1]
    muestra = [d for d in semana if d["en_muestra"]]
    lunes = TANDAS["ocho"][1] + timedelta(days=7 * (n - 1))
    cuenta = distintas(semana)
    print(t["semana"].format(n, lunes, lunes + timedelta(days=6)) + "\n")
    for nombre, valor in ((t["decisiones"], len(semana)), (t["seguridad"], numero(sum(d["seguridad"] for d in semana) / len(semana), en)),
                          (t["muestra"], len(muestra)), (t["prioridad"], cuenta["prioridad"]), (t["resumen"], cuenta["resumen"])):
        print(f"  {nombre:<38}{valor:>6}")
    print("\n" + fila((t["fuente"], t["enm"], t["dist"]), (12, 16, 16)))
    otras = [d for d in muestra if d["agente"] != d["persona"]]
    for f in FUENTES:
        print(fila((f, sum(d["fuente"] == f for d in muestra), sum(d["fuente"] == f for d in otras)), (12, 16, 16)))
    print("\n" + t["lista"])
    anchos = (9, 18, 11, 10, 9, 9, 9)
    if otras:
        print(fila(t["cols"], anchos))
    for d in otras:
        print(fila((d["id"], f"{d['momento']:%Y-%m-%d %H:%M}", d["fuente"], d["gravedad"], t["v"].get(d["agente"], d["agente"]),
                    t["v"].get(d["persona"], d["persona"]), numero(d["seguridad"], en)), anchos))
    if not otras:
        print(t["ninguna"])


def ver_cambios(n, t, en):
    cierre = TANDAS["ocho"][1] + timedelta(days=7 * n)
    print(t["cambios"].format(n))
    for momento, es, ingles in CAMBIOS:
        if momento < cierre:
            print(f"  {momento:%Y-%m-%d %H:%M}  {ingles if en else es}")


def contar(desde, hasta, t):
    entre = [d for tanda in TANDAS for semana in armar(tanda) for d in semana if desde <= d["momento"] < hasta]
    print(t["contar"].format(f"{desde:%Y-%m-%d %H:%M}", f"{hasta:%Y-%m-%d %H:%M}"))
    for f in FUENTES:
        print(f"  {f:<10}{sum(d['fuente'] == f for d in entre):>6}")
    print(f"  {t['total']:<10}{len(entre):>6}")


def aplicar(tanda, t, en):
    umbrales, siguiente = cargar_umbrales(en)
    falta = problemas_de(umbrales, en)
    if falta:
        sys.exit("\n".join(t["falta"].format(*f) for f in falta))
    cuentas = [distintas(s) for s in armar(tanda)]
    niveles = ("solo", "propone", "a mano")
    print(t["titulo"][tanda])
    for tarea, nombre in zip(("prioridad", "resumen"), t["tareas"]):
        print("\n" + t["umbral"].format(nombre, **umbrales[tarea]))
        print(fila(t["fila"], (9, 12, 11, 14)))
        nivel, seguidas, bajo = "solo", [], 0
        for n, cuenta in enumerate(cuentas, 1):
            seguidas.append(cuenta[tarea])
            nuevo = siguiente(nivel, list(seguidas), dict(umbrales[tarea]))
            if nuevo not in niveles:
                sys.exit(t["nivel"].format(nuevo))
            print(fila((n, cuenta[tarea], t["v"].get(nivel, nivel), t["v"].get(nuevo, nuevo)), (9, 12, 11, 14)))
            if nuevo != nivel:
                bajo += niveles.index(nuevo) > niveles.index(nivel)
                nivel, seguidas = nuevo, []  # en el nivel nuevo se empieza a contar de cero
        print(t["salto"].format(t["veces"][min(bajo, 2)].format(bajo)))


def principal():
    pedido = [ALIAS.get(p.lower(), p) for p in sys.argv[1:]]
    en = pedido[:1] == ["en"]
    if pedido[:1] in (["en"], ["es"]):
        pedido.pop(0)
    t = T["en" if en else "es"]
    if len(pedido) == 2 and pedido[0] in ("semana", "cambios") and pedido[1] in tuple("12345678"):
        (ver_semana if pedido[0] == "semana" else ver_cambios)(int(pedido[1]), t, en)
    elif len(pedido) == 3 and pedido[0] == "contar":
        try:
            desde, hasta = (datetime.strptime(p, "%Y-%m-%dT%H:%M") for p in pedido[1:])
        except ValueError:
            sys.exit(__doc__)
        contar(desde, hasta, t)
    elif pedido in (["reglas"], ["tranquilas"]):
        aplicar("ocho" if pedido == ["reglas"] else "tranquilas", t, en)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    principal()
