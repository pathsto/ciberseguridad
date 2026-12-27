"""Tu verificador. Cada función de revisar devuelve dos cosas: el estado y el motivo."""
from comun import COMPROBADA, PARA_REVISAR, RECHAZADA, buscar, contexto, forma, tramos_completos


def revisar_hecho(evidencia, datos):
    """Parte 3. ¿Lo citado existe y dice eso?"""
    # evidencia["cita"] es un id, como "E-102" o "R-1"; también trae "campo" y "valor".
    # datos["registros"] es un diccionario: con un id, da el evento o la respuesta guardada.
    return RECHAZADA, "falta escribir revisar_hecho"


def revisar_ausencia(evidencia, datos):
    """Parte 4. ¿La consulta da cero, y la fuente estaba completa en cada equipo y en todo el período?"""
    # buscar(evidencia, datos) repite la consulta y devuelve la lista de eventos que encuentra.
    # tramos_completos(evidencia["fuente"], equipo, datos) da los tramos sin huecos de un equipo.
    return RECHAZADA, "falta escribir revisar_ausencia"


def revisar(afirmacion, datos):
    """Elige qué se comprueba según el tipo."""
    problema = forma(afirmacion, datos)
    if problema:
        return RECHAZADA, problema
    if afirmacion["tipo"] == "hecho":
        return revisar_hecho(afirmacion["evidencia"], datos)
    if afirmacion["tipo"] == "ausencia":
        return revisar_ausencia(afirmacion["evidencia"], datos)
    # Parte 4. Acá solo llega una deducción. ¿Qué estado le toca, y por qué?
    return RECHAZADA, "falta decidir qué pasa con una deducción"


def redactar(afirmacion, datos):
    """El texto de un hecho o de una ausencia ya comprobados, armado con los datos y no con lo que escribió el agente."""
    evidencia = afirmacion["evidencia"]
    if afirmacion["tipo"] == "ausencia":
        buscado = " y ".join(f"{campo} = {valor}" for campo, valor in evidencia["busca"].items()) or "cualquier dato"
        return (f"{evidencia['fuente']}, {', '.join(evidencia['equipos'])}, de {evidencia['desde']} "
                f"a {evidencia['hasta']}: ningún evento registrado con {buscado}")
    # Parte 3. Armá el texto de un hecho: la cita, el contexto, el campo y el valor que está guardado.
    return "falta escribir el texto de un hecho"
