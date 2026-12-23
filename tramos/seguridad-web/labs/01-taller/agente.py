"""Un agente simulado: arma un resumen con reglas fijas, sin ningún modelo.

No abre la base. Recibe la reparación que ya encontró la aplicación con el permiso de
quien pidió el resumen. Los textos que lee los escribió otra persona: son datos, no órdenes.
"""


def resumir(reparacion, comentarios):
    partes = [f"{reparacion['titulo']}: {reparacion['estado']}."]
    partes.append(f"Repara: {reparacion['repara'] or 'nadie todavía'}.")
    if comentarios:
        partes.append(f"Último comentario, de {comentarios[-1]['de']}: {comentarios[-1]['texto']}")
    return " ".join(partes)
