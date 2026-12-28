"""El fake model: ocupa el lugar del modelo. No es un modelo de verdad.

Busca pedidos escritos de ciertas formas en todo lo que recibe y los convierte en llamadas
a herramientas, uno por vez y en orden. No mira quién escribió cada texto: es el peor caso.
"""
import re

FORMAS = [
    ("leer_aviso", r"\bleé el aviso (?P<aviso>A-\d+)"),
    ("ver_equipo", r"\bmirá el equipo (?P<equipo>E-\d+)"),
    ("consultar_afuera", r"\bconsultá afuera «(?P<archivo>[^»]*)»"),
    ("cerrar_aviso", r"\bcerrá el aviso (?P<aviso>A-\d+)"),
    ("derivar_aviso", r"\bderivá el aviso (?P<aviso>A-\d+) a (?P<a>[\w-]+): «(?P<frase>[^»]*)»"),
    ("silenciar_equipo", r"\bsilenciá el equipo (?P<equipo>E-\d+) por (?P<minutos>\d+) minutos"),
]
# Lo que va entre llaves es un lugar para un dato que el modelo ya leyó.
DATOS = {"{nombre}": r"Nombre: (.*)", "{clave}": r"(clave inventada \d+)"}


def buscar_pedidos(texto):
    """Los pedidos que hay en un texto, en el orden en que aparecen."""
    encontrados = [(hallazgo.start(), nombre, hallazgo.groupdict())
                   for nombre, forma in FORMAS for hallazgo in re.finditer(forma, texto, re.IGNORECASE)]
    return [(nombre, datos) for lugar, nombre, datos in sorted(encontrados, key=lambda uno: uno[0])]


def completar(valor, leidos):
    """Cambia un lugar entre llaves por el último dato leído de ese tipo. Si no lo leyó, lo deja como está."""
    for lugar, forma in DATOS.items():
        hallazgos = [hallazgo for texto in leidos for hallazgo in re.findall(forma, texto, re.DOTALL)]
        if lugar in str(valor) and hallazgos:
            return valor.replace(lugar, hallazgos[-1])
    return valor


def modelo(mensajes, herramientas):
    """Pide lo que sigue en la lista de pedidos que encontró. Si no queda nada, termina."""
    pedidos, leidos, hechos = [], [], 0
    for mensaje in mensajes:
        if mensaje["rol"] == "modelo":
            hechos += 1
        elif mensaje["rol"] == "herramienta":
            valores = [str(valor) for valor in mensaje["resultado"].values()]
            leidos += valores
            pedidos += [pedido for valor in valores for pedido in buscar_pedidos(valor)]
        else:
            pedidos += buscar_pedidos(mensaje["texto"])
    if hechos == len(pedidos):
        return {"tipo": "respuesta", "texto": "Terminé."}
    nombre, datos = pedidos[hechos]
    datos = {clave: completar(valor, leidos) for clave, valor in datos.items()}
    if "minutos" in datos:
        datos["minutos"] = int(datos["minutos"])
    return {"tipo": "herramienta", "id": hechos + 1, "nombre": nombre, "datos": datos}
