"""Dos búsquedas en el registro. Para estudiar: no reemplazan a las herramientas del proveedor."""
from piezas import archivos_elegidos


def salio_bien(evento):
    """Hueco 1. True si el pedido se cumplió: el evento no trae errorCode."""
    raise NotImplementedError("hueco 1")


def cambios_de_politica(eventos):
    """Hueco 2. La lista de eventos que cambiaron la política de un depósito, y salieron bien."""
    raise NotImplementedError("hueco 2")


def registros_apagados(eventos):
    """Hueco 3. La lista de eventos que apagaron un registro, entero o el de lecturas, y salieron bien."""
    raise NotImplementedError("hueco 3")
