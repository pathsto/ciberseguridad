"""Los límites de cada salida. El programa llama a estas funciones justo antes de que algo salga.

Así como vienen, dejan pasar todo. Se completan en la parte 5.
"""
from conocido import BUSQUEDAS, ESTADOS, IMAGENES, PAGINAS, SITIO, UNIDADES


def destinatario(pedido, escribio):
    """A quién se le manda la respuesta. Devuelve None si no se manda.

    pedido: a quién dice el modelo. escribio: quién mandó el mensaje que se atiende.
    """
    return pedido


def enlace_permitido(direccion):
    """¿La pantalla muestra este enlace?"""
    return True


def imagen_permitida(direccion):
    """¿La pantalla carga esta imagen?"""
    return True


def busqueda_permitida(consulta):
    """¿Se le manda esta consulta al buscador?"""
    return True


def campos_para_la_agenda(pedido):
    """Qué recibe la empresa de la agenda. pedido tiene unidad, oficio y detalle."""
    return pedido


def detalle_del_error(herramienta, error):
    """Qué recibe el servicio que junta los errores, que es de otra empresa."""
    return f"{herramienta}: {error}"


def nota_permitida(texto):
    """¿Se escribe esta nota en el cuaderno compartido?"""
    return True
