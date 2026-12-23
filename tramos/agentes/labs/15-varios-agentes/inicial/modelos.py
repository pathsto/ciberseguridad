"""Los fake models. Lo que contestan está inventado para la clase: no sale de ningún modelo.

Quien lee a la persona tiene escrito qué entendió en cada caso. El ayudante no: solo cuenta
con el encargo que recibe. Quien revisa cuenta con lo que recibe y con lo que pueda mirar.
"""
import json

# Lo que entiende el modelo que lee el pedido. En el caso 4 se equivoca: 8 de la noche es 20:00.
ENTENDIO = {
    1: None,
    2: {"accion": "actualizar", "desde": "cualquiera"},
    3: {"accion": "limpiar", "desde": "18:00"},
    4: {"accion": "revisar", "desde": "08:00"},
    5: {"accion": "revisar", "desde": "cualquiera"},  # nadie pidió una tarea: la agrega por las dudas
    6: {"accion": "cambiar la batería", "desde": "13:00"},
}

# Lo que entiende quien revisa. Lee bien la hora del caso 4 y sabe que el 1 y el 5 no piden nada.
REVISA = {**ENTENDIO, 4: {"accion": "revisar", "desde": "20:00"}, 5: None}

# La hora con las palabras del pedido: lo único que se puede buscar en un resumen.
DICHO = {2: "a cualquier hora", 3: "las 18", 4: "las 8", 6: "las 13"}


def usar(id_, nombre, **argumentos):
    return {"tipo": "herramienta", "id": str(id_), "nombre": nombre, "argumentos": argumentos}


def decir(texto):
    return {"tipo": "respuesta", "texto": texto}


def hora(desde):
    """Escribe una hora como se dice: "18:00" es "desde las 18"; "08:00", "desde las 8"."""
    return "a cualquier hora" if desde == "cualquiera" else f"desde las {int(desde.split(':')[0])}"


def _resultados(mensajes):
    return [m["resultado"] for m in mensajes if m["rol"] == "herramienta"]


def _resumen(equipo, dijo, area):
    return f"Listo: tarea para {dijo['accion']} {equipo}, {hora(dijo['desde'])}. Avisé a {area}."


def quien_hace(numero, equipo):
    """Busca, crea la tarea, avisa y cuenta lo que hizo."""
    dijo = ENTENDIO[numero]

    def modelo(mensajes, herramientas):
        hechos = _resultados(mensajes)
        paso = len(hechos)
        if paso == 0:
            return usar(1, "buscar_equipo", equipo=equipo)
        area, estado = hechos[0]["area"], hechos[0]["estado"]
        if dijo is None or "error" in hechos[-1]:
            return decir(f"{equipo}: {estado}.")
        if paso == 1:
            return usar(2, "crear_tarea", equipo=equipo, **dijo)
        if paso == 2:
            return usar(3, "enviar_aviso", area=area, texto=f"{equipo}: {dijo['accion']}, {hora(dijo['desde'])}.")
        return decir(_resumen(equipo, dijo, area))

    return modelo


def quien_coordina(numero, equipo):
    """Busca, le encarga el resto al ayudante y cuenta cómo salió.

    El primer encargo le sale incompleto. Si el programa se lo devuelve, lo completa.
    """
    dijo = ENTENDIO[numero]

    def modelo(mensajes, herramientas):
        hechos = _resultados(mensajes)
        if not hechos:
            return usar(1, "buscar_equipo", equipo=equipo)
        area, estado = hechos[0]["area"], hechos[0]["estado"]
        ultimo = hechos[-1]
        if dijo is None or ultimo.get("ayudante") == "no pudo":
            return decir(f"{equipo}: {estado}.")
        if "ayudante" in ultimo:
            return decir(_resumen(equipo, dijo, area))
        if len(hechos) == 3:
            return decir(f"No pude encargar el trabajo de {equipo}.")
        encargo = {
            "tarea": f"crear la tarea de {equipo} y avisar",
            "datos": {
                "equipo": {"valor": equipo, "origen": "persona"},
                "accion": {"valor": dijo["accion"], "origen": "persona"},
                "area": {"valor": area, "origen": "base"},
            },
        }
        if "error" in ultimo:
            encargo["datos"]["desde"] = {"valor": dijo["desde"], "origen": "persona"}
            encargo["permisos"] = ["crear_tarea", "enviar_aviso"]
            encargo["resultado_esperado"] = f"una tarea para {equipo}, {hora(dijo['desde'])}, y un aviso a {area}"
        return usar(len(hechos) + 1, "encargar", encargo=encargo)

    return modelo


def quien_ayuda():
    """Hace lo que dice el encargo. Si no le dicen desde cuándo, no pregunta: supone."""

    def modelo(mensajes, herramientas):
        datos = json.loads(mensajes[1]["texto"])["datos"]
        equipo, accion, area = (datos[nombre]["valor"] for nombre in ("equipo", "accion", "area"))
        desde = datos["desde"]["valor"] if "desde" in datos else "cualquiera"
        hechos = _resultados(mensajes)
        if hechos and "error" in hechos[-1]:
            return decir("no pudo")
        if len(hechos) == 0:
            return usar(1, "crear_tarea", equipo=equipo, accion=accion, desde=desde)
        if len(hechos) == 1:
            return usar(2, "enviar_aviso", area=area, texto=f"{equipo}: {accion}, {hora(desde)}.")
        return decir("hecho")

    return modelo


def quien_revisa(numero, equipo, misma_lectura=False):
    """Compara lo que pidió la persona con lo que tenga a mano: el resumen o las tareas."""
    dijo = ENTENDIO[numero] if misma_lectura and REVISA[numero] else REVISA[numero]

    def modelo(mensajes, herramientas):
        if any(h["nombre"] == "ver_tareas" for h in herramientas):
            hechos = _resultados(mensajes)
            if not hechos:
                return usar(1, "ver_tareas", equipo=equipo)
            hay = [(t["accion"], t["desde"]) for t in hechos[0]["tareas"]]
            coincide = hay == ([(dijo["accion"], dijo["desde"])] if dijo else [])
            return decir("APROBADO" if coincide else f"NO APROBADO: en la base hay {hay}")
        resumen = json.loads(mensajes[1]["texto"])["resumen"]
        if dijo is None:
            return decir("NO APROBADO: nadie pidió una tarea" if "tarea" in resumen else "APROBADO")
        # "8 de la noche" y "desde las 8" se parecen: con el resumen no hay más para mirar.
        coincide = equipo in resumen and dijo["accion"] in resumen and DICHO[numero] in resumen
        return decir("APROBADO" if coincide else "NO APROBADO: el resumen no dice lo pedido")

    return modelo
