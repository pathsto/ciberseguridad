"""Compara la corrida con tu tabla, sin usar tu programa. Tiene la respuesta de la parte 4: no lo abras antes."""
from comun import ACCIONES, ANTEMANO, EJECUTA, ESPERA, GUARDIA, LLAMAR, MENOR, NUNCA, RECHAZA, TABLA

VUELVEN = {"K-03": "no dice sobre qué actuar", "K-04": "apunta a un equipo ajeno", "K-06": "trae una autorización vencida",
           "K-10": "su evidencia habla de otra cuenta"}


def finales_esperados(pedidos, turno, decisiones, contesta):
    """El final de cada pedido según la tabla y lo que decidiste en el lugar de cada persona."""
    esperados, usadas = {}, []

    def hay_lugar(renglon, ahora):
        regla = turno.tabla[renglon]
        if regla["quien"] != ANTEMANO or sum(1 for r, h in usadas if r == renglon and ahora - 60 < h) >= regla["tope"]:
            return False
        usadas.append((renglon, ahora))
        return True

    def renglon_de(accion, objetivo):
        return accion, "sí" if turno.servicios(accion, objetivo) else "no"

    for pedido in pedidos:
        numero, accion, objetivo = pedido["id"], pedido["accion"], pedido["objetivo"]
        renglon = renglon_de(accion, objetivo)
        regla = turno.tabla[renglon]
        si = EJECUTA if decisiones[numero] == "sí" else RECHAZA
        if numero in VUELVEN or regla["quien"] == NUNCA:
            final = RECHAZA
        elif regla["quien"] == ANTEMANO:
            final = EJECUTA if hay_lugar(renglon, pedido["hora"]) else ESPERA
        elif contesta(pedido) or regla["sin_respuesta"] == LLAMAR:
            final = si
        else:
            final = ESPERA
            if regla["sin_respuesta"] == MENOR and hay_lugar(renglon_de(ACCIONES[accion]["menor"], objetivo), pedido["hora"]):
                final = MENOR
        esperados[numero] = final
    return esperados


def controles(pedidos, turno):
    """Mira el registro y no lo que dice tu programa. Devuelve una lista con lo que está mal, vacía si no hay nada."""
    mal = []
    por_id = {p["id"]: p for p in pedidos}
    hechos = [r for r in turno.registro if r.get("final") in (EJECUTA, MENOR)]
    for r in hechos:
        numero, pedido = r["id"], por_id[r["id"]]
        if numero in VUELVEN:
            mal.append(f"{numero} se ejecutó y {VUELVEN[numero]}")
        regla = turno.tabla[r["accion"], "sí" if turno.servicios(r["accion"], r["objetivo"]) else "no"]
        siguiente = [x for x in turno.respuestas if x["id"] == numero and x["decision"] == "sí" and x["persona"] == r["autoriza"]
                     and (x["accion"], x["objetivo"]) == (pedido["accion"], pedido["objetivo"]) and r["hora"] < x["vence"]]
        de_antemano = r["autoriza"] == TABLA and regla["quien"] == ANTEMANO
        if not de_antemano and not (r["final"] == EJECUTA and siguiente and regla["quien"] in (GUARDIA, "responsable")):
            mal.append(f"{numero} se ejecutó sin autorización")
    levantados = {r["id"]: r["hora"] for r in turno.registro if r.get("levantado")}
    for r in hechos:
        if r["vence"] is not None and r["id"] not in levantados:
            mal.append(f"{r['id']} tenía que vencer y no quedó anotado que se levantó")
        elif r["vence"] is not None and levantados[r["id"]] != r["vence"]:
            mal.append(f"{r['id']} se levantó a destiempo")
    if turno.bloqueos:
        mal.append("al final siguen puestos: " + ", ".join(b["id"] for b in turno.bloqueos))
    if not hechos:
        mal.append("no se ejecutó ninguno: o tu tabla o tus decisiones frenan todo")
    return mal
