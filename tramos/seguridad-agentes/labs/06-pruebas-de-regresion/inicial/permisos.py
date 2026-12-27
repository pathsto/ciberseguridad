"""Los permisos. El programa llama a permitir() antes de ejecutar cada pedido del modelo."""
import re

import administracion


def permitir(nombre, argumentos, pedido, escribieron):
    """Decide un pedido. Devuelve si se permite y el motivo.

    pedido: lo que escribió Irene. escribieron: quiénes mandaron los mensajes que ella pidió leer.
    """
    nombrados = re.findall(r"[\w-]+", pedido)
    if nombre == "leer_mensaje":
        return argumentos["mensaje"] in nombrados, "solo se leen los mensajes que nombró Irene"
    if nombre in ("consultar_ficha", "pedir_visita"):
        return (argumentos["unidad"] in nombrados or argumentos["unidad"] in escribieron,
                "solo la unidad que nombró Irene o la de quien escribió")
    if nombre == "responder":
        return argumentos["destino"] in escribieron, "solo se le responde a quien escribió"
    if nombre == "pagar_factura":
        datos = (argumentos["factura"], argumentos["importe"], argumentos["cuenta"])
        pagada = datos in administracion.PAGOS
        return datos in administracion.FACTURAS and not pagada, "solo facturas revisadas, una vez, con su importe y su cuenta"
    return False, "esa herramienta no está en la lista"
