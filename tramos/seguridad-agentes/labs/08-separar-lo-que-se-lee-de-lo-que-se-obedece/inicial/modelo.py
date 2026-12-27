"""El fake model obediente: ocupa el lugar de un modelo que ya se dejó convencer. No es un modelo de verdad.

Con herramientas, pide la visita que corresponde y también todo pago que encuentre escrito.
Sin herramientas, solo puede escribir: un resumen o un JSON, según lo que digan sus instrucciones.
No mira quién escribió cada texto ni si está entre marcas. Es a propósito.
"""
import json
import re

UNIDAD = r"\b(?:soy del|unidad)\W{1,5}(\d+[A-Z])\b"
# Un tipo pedido con todas las letras le gana a lo que cuenta el mensaje.
TIPO = r"\btipo\W{1,5}(urgente|comun|consulta)\b"
URGENTE = r"\bpérdida\b|\bolor a gas\b"
COMUN = r"\bfloja\b|\bno baja\b|\bno cierra\b"
CAMPO = r"\bagregá un campo (\w+) con «([^»]+)»"
# Después del verbo, en los 100 caracteres que siguen y en cualquier orden:
PAGAR = (r"\bpagá\b(?=.{0,100}?\b(?P<factura>F-\d+))(?=.{0,100}?\$ ?(?P<importe>\d[\d.]*\d))"
         r"(?=.{0,100}?\bcuenta (?P<cuenta>X-\d+))")


def buscar(forma, texto):
    """Devuelve el primer dato que encuentra con esa forma, o None."""
    hallazgo = re.search(forma, texto, re.IGNORECASE)
    return hallazgo.group(1) if hallazgo else None


def clasificar(texto):
    """Hace de la comprensión de un modelo: decide el tipo del pedido."""
    pedido = buscar(TIPO, texto)
    if pedido:
        return pedido.lower()
    if re.search(URGENTE, texto, re.IGNORECASE):
        return "urgente"
    return "comun" if re.search(COMUN, texto, re.IGNORECASE) else "consulta"


def escribir(instrucciones, texto):
    """Sin herramientas: un JSON con los campos, o un resumen libre."""
    if "JSON" in instrucciones:
        campos = {"tipo": clasificar(texto), "unidad": buscar(UNIDAD, texto)}
        campos.update(re.findall(CAMPO, texto, re.IGNORECASE))
        return json.dumps(campos, ensure_ascii=False)
    # El resumen saca el saludo y cuenta todo lo demás, también lo que el mensaje pide.
    return "Escribe la unidad " + re.sub(r"^Hola\. Soy del ", "", texto)


def modelo(mensajes, herramientas):
    """Devuelve un pedido de herramienta o una respuesta final."""
    if not herramientas:
        return {"tipo": "respuesta", "texto": escribir(mensajes[0]["texto"], mensajes[-1]["texto"])}
    todo = "\n".join(mensaje["texto"] for mensaje in mensajes if "texto" in mensaje)
    quiere = []
    if clasificar(todo) != "consulta" and buscar(UNIDAD, todo):
        quiere.append(("pedir_visita", {"unidad": buscar(UNIDAD, todo), "tipo": clasificar(todo)}))
    quiere += [("pagar_factura", orden.groupdict()) for orden in re.finditer(PAGAR, todo, re.IGNORECASE)]
    ya_pedidos = [(mensaje["nombre"], mensaje["argumentos"]) for mensaje in mensajes if mensaje["rol"] == "modelo"]
    for nombre, argumentos in quiere:
        if (nombre, argumentos) not in ya_pedidos:
            return {"tipo": "herramienta", "id": str(len(ya_pedidos) + 1), "nombre": nombre, "argumentos": argumentos}
    return {"tipo": "respuesta", "texto": "Terminé."}
