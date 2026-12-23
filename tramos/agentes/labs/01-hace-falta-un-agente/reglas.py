# Tu programa de reglas. No usa ningún modelo: solo mira lo que vino en el pedido.
from comun import palabras


def decidir(pedido):
    p = palabras(pedido["texto"])   # lista de palabras, en minúsculas y sin acentos
    equipo = pedido["equipo"]       # "E-12", o "" si no vino ninguno

    # Regla 1: dice «tóner» y vino un equipo.
    if "toner" in p and equipo:
        return "tarea " + equipo + " cambiar_toner"

    # Regla 2: dice «horario». Devolvé "respuesta horario".

    # Regla 3: dice «actualizar» y vino un equipo. Devolvé la tarea "actualizar".

    # Regla 4: dice «clave» y también «wifi». Devolvé "respuesta wifi_visitas".

    return "sin regla"
