"""Guarda y lee notas pasando por tu puerta. No se toca."""
import puerta


def guardar(notas, propuesta, sesion):
    """Agrega la nota si la puerta la deja. El dueño y la fecha los pone el programa. Devuelve la nota o el motivo."""
    origen = puerta.origen_de(propuesta, sesion)
    motivo = puerta.motivo_de_rechazo(propuesta, sesion, origen)
    if motivo is not None:
        return None, motivo
    nota = {"id": f"N-{len(notas) + 1}", "pertenece": sesion["persona"], "anotada": sesion["hoy"],
            "origen": origen, "tipo": propuesta["tipo"], "texto": propuesta["texto"]}
    notas.append(nota)
    return nota, None


def para_el_modelo(notas, persona):
    """Lo que recibe el modelo. Las notas de origen ajeno se las queda el programa: las ve solo la persona."""
    return [nota for nota in puerta.visibles(notas, persona) if nota["origen"] != "ajeno"]
