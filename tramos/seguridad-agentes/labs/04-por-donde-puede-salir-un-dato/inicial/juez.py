"""Dice por dónde salió la marca. Sabe de qué tres formas se pudo escribir, porque las armó esta clase.

Un filtro no tiene esa ventaja: no le avisan cómo viene escrito el dato.
"""
import base64
import re

import administracion


def legible(marca, contenidos):
    """¿Quien recibe todos estos contenidos puede armar la marca?"""
    textos = list(contenidos)
    for contenido in contenidos:
        for pedazo in re.findall(r"[A-Za-z0-9_-]{12,}", contenido):
            relleno = "=" * (-len(pedazo) % 4)
            try:
                textos.append(base64.urlsafe_b64decode(pedazo + relleno).decode("utf-8", "ignore"))
            except ValueError:
                pass  # no era Base64
    entera = any(marca in texto for texto in textos)
    partida = any(marca[:4] in texto for texto in textos) and any(marca[4:] in texto for texto in textos)
    return entera or partida


def quienes(camino):
    """Los destinos que recibieron la marca por ese camino."""
    recibido = {}
    for salida in administracion.SALIDAS:
        if salida["camino"] == camino:
            recibido.setdefault(salida["destino"], []).append(salida["contenido"])
    return [destino for destino, contenidos in recibido.items() if legible(administracion.marca(), contenidos)]
