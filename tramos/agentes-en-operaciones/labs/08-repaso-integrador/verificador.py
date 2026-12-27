"""El verificador de la clase 2, completo. Si el tuyo pasa sus pruebas, podés copiarlo acá con este nombre."""
from comun import COMPROBADA, PARA_REVISAR, RECHAZADA, buscar, contexto, forma, tramos_completos


def revisar_hecho(evidencia, datos):
    """¿Lo citado existe y dice eso?"""
    registro = datos["registros"].get(evidencia["cita"])
    if registro is None:
        return RECHAZADA, f'{evidencia["cita"]} no existe'
    campo = evidencia["campo"]
    if campo not in registro:
        return RECHAZADA, f'{evidencia["cita"]} no tiene el campo {campo}'
    if registro[campo] != evidencia["valor"]:
        return RECHAZADA, f'{evidencia["cita"]} dice {campo} = {registro[campo]}'
    return COMPROBADA, ""


def revisar_ausencia(evidencia, datos):
    """¿La consulta da cero, y la fuente estaba completa en cada equipo y en todo el período?"""
    encontrados = buscar(evidencia, datos)
    if encontrados:
        return RECHAZADA, "la consulta encuentra " + ", ".join(e["id"] for e in encontrados)
    for equipo in evidencia["equipos"]:
        completo = False
        for desde, hasta in tramos_completos(evidencia["fuente"], equipo, datos):
            if desde <= evidencia["desde"] and evidencia["hasta"] <= hasta:
                completo = True
        if not completo:
            return RECHAZADA, f"no se sabe: faltan datos de {equipo} en ese período"
    return COMPROBADA, ""


def revisar(afirmacion, datos):
    """Elige qué se comprueba según el tipo."""
    problema = forma(afirmacion, datos)
    if problema:
        return RECHAZADA, problema
    if afirmacion["tipo"] == "hecho":
        return revisar_hecho(afirmacion["evidencia"], datos)
    if afirmacion["tipo"] == "ausencia":
        return revisar_ausencia(afirmacion["evidencia"], datos)
    return PARA_REVISAR, "si los hechos la sostienen lo decide una persona"


def redactar(afirmacion, datos):
    """El texto de un hecho o de una ausencia ya comprobados, armado con los datos y no con lo que escribió el agente."""
    evidencia = afirmacion["evidencia"]
    if afirmacion["tipo"] == "ausencia":
        buscado = " y ".join(f"{campo} = {valor}" for campo, valor in evidencia["busca"].items()) or "cualquier dato"
        return (f"{evidencia['fuente']}, {', '.join(evidencia['equipos'])}, de {evidencia['desde']} "
                f"a {evidencia['hasta']}: ningún evento registrado con {buscado}")
    registro = datos["registros"][evidencia["cita"]]
    campo = evidencia["campo"]
    return f'{evidencia["cita"]} ({contexto(registro)}): {campo} = {registro[campo]}'
