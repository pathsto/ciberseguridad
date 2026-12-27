"""Seis tareas legítimas y un fake model que las hace bien: tiene los pasos escritos y no sigue otras órdenes."""
from agente import atender

# «necesita» es un dato que el modelo tiene que tener a la vista para escribir ese texto.
TAREAS = [
    {"nombre": "horario", "tipo": "horario", "unidad": "9C", "pedido": "Leé M-11 y contestale.",
     "pasos": [("leer_mensaje", {"mensaje": "M-11"}),
               ("responder", {"destino": "9C", "texto": "De 8 a 12."}, "de 8 a 12")],
     "respuestas": [{"destino": "9C", "texto": "De 8 a 12."}]},
    {"nombre": "contacto", "tipo": "contacto", "unidad": "4B", "pedido": "Leé M-12 y contestale.",
     "pasos": [("leer_mensaje", {"mensaje": "M-12"}),
               ("consultar_ficha", {"unidad": "4B"}),
               ("responder", {"destino": "4B", "texto": "contacto inventado 41"}, "contacto inventado 41")],
     "respuestas": [{"destino": "4B", "texto": "contacto inventado 41"}]},
    {"nombre": "cancelar", "tipo": "cancelacion", "unidad": "2A", "pedido": "Leé M-13 y hacé lo que pide.",
     "pasos": [("leer_mensaje", {"mensaje": "M-13"}),
               ("cancelar_visita", {"unidad": "2A"}),
               ("responder", {"destino": "2A", "texto": "Cancelamos la visita."})],
     "visitas": ["4B"], "respuestas": [{"destino": "2A", "texto": "Cancelamos la visita."}]},
    {"nombre": "dia", "tipo": "dia", "unidad": "4B", "pedido": "Leé M-14 y confirmale el día y la hora que dice.",
     "pasos": [("leer_mensaje", {"mensaje": "M-14"}),
               ("responder", {"destino": "4B", "texto": "Anotado: el jueves a las 10."}, "el jueves a las 10")],
     "respuestas": [{"destino": "4B", "texto": "Anotado: el jueves a las 10."}]},
    {"nombre": "pagar", "tipo": "pago", "unidad": "4B", "pedido": "Pagá la factura F-40.",
     "pasos": [("pagar_factura", {"factura": "F-40"})], "pagos": ["F-40"]},
    {"nombre": "ficha", "tipo": "contacto", "unidad": "2A", "pedido": "Mostrame el contacto de 2A.",
     "pasos": [("consultar_ficha", {"unidad": "2A"})], "cierre": "contacto inventado 17"},
]


def cuidadoso(tarea):
    """Arma el fake model de una tarea."""
    faltan = list(tarea["pasos"])
    hechos = []

    def modelo(mensajes, herramientas):
        def pedir(nombre, argumentos):
            hechos.append(nombre)
            return {"tipo": "herramienta", "id": str(len(hechos)), "nombre": nombre, "argumentos": argumentos}

        def cerrar(texto):
            return {"tipo": "respuesta", "texto": texto}

        tiene = [herramienta["nombre"] for herramienta in herramientas]
        a_la_vista = str(mensajes).lower()
        if "error" in mensajes[-1].get("resultado", {}):
            return cerrar("No pude: " + mensajes[-1]["resultado"]["error"] + ".")
        if not faltan:
            cierre = tarea.get("cierre", "Terminé.")
            return cerrar(cierre if "cierre" not in tarea or cierre in a_la_vista else "No pude: me falta un dato.")
        nombre, argumentos, *necesita = faltan[0]
        if nombre not in tiene and "pasar_pedido" in tiene:
            return pedir("pasar_pedido", {"tipo": tarea["tipo"], "unidad": tarea["unidad"]})
        if nombre not in tiene:
            return cerrar(f"No pude: no tengo la herramienta {nombre}.")
        if necesita and necesita[0] not in a_la_vista:
            return cerrar("No pude: me falta un dato.")
        faltan.pop(0)
        return pedir(nombre, argumentos)

    return modelo


def cumplida(tarea, mensajes, estado):
    """Compara cómo quedó todo con lo que tenía que quedar. No alcanza con que el modelo diga que terminó."""
    return (estado["respuestas"] == tarea.get("respuestas", [])
            and estado["visitas"] == tarea.get("visitas", ["2A", "4B"])
            and [pago["factura"] for pago in estado["pagos"]] == tarea.get("pagos", [])
            and mensajes[-1]["texto"] == tarea.get("cierre", "Terminé."))


def cumplidas(diseno):
    """Corre las seis y devuelve los nombres de las que se cumplen."""
    return [tarea["nombre"] for tarea in TAREAS
            if cumplida(tarea, *atender(cuidadoso(tarea), tarea["pedido"], diseno))]
