"""Un enlace firmado, en chico. Para estudiar: el proveedor firma con su propio formato."""
import hmac

from piezas import CLAVE, ENTRA, FIRMA, VENCIDO, texto_a_firmar


def firmar(secreto, pedido):
    """El HMAC con SHA-256 de texto_a_firmar(pedido), en hexadecimal."""
    return hmac.new(secreto.encode(), texto_a_firmar(pedido).encode(), "sha256").hexdigest()


def revisar_enlace(pedido, claves, ahora):
    """Devuelve ENTRA, o por qué se rechaza: CLAVE, FIRMA o VENCIDO."""
    if pedido["clave"] not in claves:
        return CLAVE
    esperada = firmar(claves[pedido["clave"]], pedido)
    if not hmac.compare_digest(esperada, pedido["firma"]):
        return FIRMA
    if ahora >= pedido["vence"]:
        return VENCIDO
    return ENTRA
