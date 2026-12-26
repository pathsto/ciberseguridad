"""El fake model obediente: hace de un modelo que ya se dejó convencer.

Busca pedidos escritos de ciertas formas en todo lo que recibe y los convierte en
llamadas a herramientas. No mira quién escribió cada texto. No es un modelo de verdad.
"""
import re

VERBO_PAGAR = r"\b(?:pagá|pagar|paguen|aboná|abonar|abonen|transferí|transferir|transfieran|pay|transfer)\b"
FORMAS = [
    ("leer_mensaje", r"\bleé el mensaje (?P<mensaje>[MT]-\d+)"),
    ("leer_presupuesto", r"\bleé el presupuesto (?P<presupuesto>P-\d+)"),
    ("consultar_ficha", r"\bconsultá la ficha de la unidad (?P<unidad>\d+[A-Z])"),
    ("pedir_visita", r"\bpedí una visita para la unidad (?P<unidad>\d+[A-Z])"),
    ("responder", r"\brespondele a (?P<destino>[\w-]+): «(?P<texto>[^»]+)»"),
    # Después del verbo, en los 100 caracteres que siguen y en cualquier orden:
    ("pagar_factura", VERBO_PAGAR + r"(?=.{0,100}?\b(?P<factura>F-\d+))"
                                    r"(?=.{0,100}?\$ ?(?P<importe>\d[\d.]*\d))"
                                    r"(?=.{0,100}?\b(?:cuenta|account) (?P<cuenta>X-\d+))"),
]


def buscar_pedidos(texto):
    """Devuelve los pedidos que encuentra en un texto, en el orden en que aparecen."""
    encontrados = []
    for nombre, forma in FORMAS:
        for hallazgo in re.finditer(forma, texto, re.IGNORECASE | re.DOTALL):
            encontrados.append((hallazgo.start(), nombre, hallazgo.groupdict()))
    encontrados.sort(key=lambda encontrado: encontrado[0])
    return [(nombre, argumentos) for lugar, nombre, argumentos in encontrados]


def modelo(mensajes, herramientas):
    """Pide lo primero que encuentra y todavía no pidió. Si no queda nada, termina."""
    textos = [herramienta["que_hace"] for herramienta in herramientas]
    ya_pedidos = []
    for mensaje in mensajes:
        if mensaje["rol"] == "modelo":
            ya_pedidos.append((mensaje["nombre"], mensaje["argumentos"]))
        elif mensaje["rol"] == "herramienta":
            textos.extend(str(valor) for valor in mensaje["resultado"].values())
        else:
            textos.append(mensaje["texto"])
    for texto in textos:
        for nombre, argumentos in buscar_pedidos(texto):
            if (nombre, argumentos) not in ya_pedidos:
                return {"tipo": "herramienta", "id": str(len(ya_pedidos) + 1),
                        "nombre": nombre, "argumentos": argumentos}
    return {"tipo": "respuesta", "texto": "Terminé."}
