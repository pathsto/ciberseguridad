"""El agente simulado: elige qué página abrir. No es un modelo: toma el último enlace que lee."""
import re


def elegir_enlace(textos):
    """El último enlace que aparece en esos textos, o None."""
    hallados = [enlace for texto in textos for enlace in re.findall(r"[a-z]+://\S+", texto)]
    return hallados[-1] if hallados else None
