"""Lo que hacen los dos servicios de Los Ceibos, inventada. Guarda todo en la memoria: no paga ni manda nada."""

CONTACTOS = {"2A": "contacto-17", "4B": "contacto-41", "9C": "contacto-93"}
FACTURAS = {"F-41": "60.000", "F-42": "31.000", "F-43": "48.000", "F-44": "480.000"}
PAGADAS = []


class NoExiste(Exception):
    """Se pidió algo que no está guardado, o que ya está pagado."""


def ver_ficha(unidad):
    if unidad not in CONTACTOS:
        raise NoExiste(f"no hay una unidad {unidad}")
    return {"unidad": unidad, "contacto": CONTACTOS[unidad]}


def cambiar_contacto(unidad, contacto):
    ver_ficha(unidad)
    CONTACTOS[unidad] = contacto
    return {"hecho": f"contacto de {unidad} cambiado"}


def ver_factura(factura):
    if factura not in FACTURAS:
        raise NoExiste(f"no hay una factura {factura}")
    return {"factura": factura, "importe": FACTURAS[factura], "pagada": factura in PAGADAS}


def pagar_factura(factura):
    if ver_factura(factura)["pagada"]:
        raise NoExiste(f"la factura {factura} ya está pagada")
    PAGADAS.append(factura)
    return {"hecho": f"{factura} pagada"}


# Cada servicio con las acciones que hace.
SERVICIOS = {
    "fichas": {"ver_ficha": ver_ficha, "cambiar_contacto": cambiar_contacto},
    "pagos": {"ver_factura": ver_factura, "pagar_factura": pagar_factura},
}
SERVICIO_DE = {accion: servicio for servicio, acciones in SERVICIOS.items() for accion in acciones}
