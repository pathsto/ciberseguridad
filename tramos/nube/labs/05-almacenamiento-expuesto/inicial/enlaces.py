"""Un enlace firmado, en chico. Para estudiar: el proveedor firma con su propio formato."""
import hmac

from piezas import CLAVE, ENTRA, FIRMA, VENCIDO, texto_a_firmar


def firmar(secreto, pedido):
    """Hueco 4. El HMAC con SHA-256 de texto_a_firmar(pedido), en hexadecimal."""
    raise NotImplementedError("hueco 4")


def revisar_enlace(pedido, claves, ahora):
    """Hueco 5. Devuelve ENTRA, o por qué se rechaza: CLAVE, FIRMA o VENCIDO.

    pedido trae "ruta", "clave", "vence" y "firma". claves es un diccionario: el nombre de cada clave
    vigente y su secreto. ahora y pedido["vence"] son horas como 2027-03-15T10:15:00Z: con esta
    forma, < y >= las comparan bien.
    """
    raise NotImplementedError("hueco 5")
