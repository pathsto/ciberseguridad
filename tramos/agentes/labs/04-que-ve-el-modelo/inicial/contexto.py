"""Tres formas de armar el contexto: qué mensajes le llegan al modelo en esta llamada."""
from contar import contar

# Los números de los mensajes que tienen que ir siempre. Los elegís vos.
FIJOS = []


# Escrita: es el ejemplo.
def lo_ultimo(mensajes, tope):
    """Va hacia atrás desde el último mensaje y para cuando uno no entra."""
    contexto = []
    for mensaje in reversed(mensajes):
        if contar([mensaje] + contexto) > tope:
            break
        contexto = [mensaje] + contexto
    return contexto


# Para completar.
def con_resumen(mensajes, tope, resumen, hasta):
    """Un mensaje con el resumen de los primeros `hasta` y después los demás, enteros."""
    primero = {"rol": "resumen", "texto": resumen}

    # Paso 1. contexto es una lista: primero, y después los mensajes que siguen a los
    # `hasta` que ya están resumidos.
    contexto = []

    if contar(contexto) > tope:
        raise ValueError("el resumen y lo que sigue no entran en el tope")
    return contexto


# Escritas: las usa con_fijos.
def agrupar(mensajes):
    """Junta cada pedido con su resultado. Devuelve grupos de números: [[1], [2], [3, 4]]."""
    grupos = []
    for numero, mensaje in enumerate(mensajes, 1):
        if mensaje["rol"] == "herramienta":
            grupos[-1].append(numero)
        else:
            grupos.append([numero])
    return grupos


def tomar(mensajes, grupos):
    """Devuelve los mensajes de esos grupos, en el orden de la conversación."""
    numeros = sorted(numero for grupo in grupos for numero in grupo)
    return [mensajes[numero - 1] for numero in numeros]


# Para escribir.
def con_fijos(mensajes, tope, fijos):
    """Lo fijo entra siempre; con el lugar que sobra, lo más nuevo."""
    grupos = agrupar(mensajes)
    elegidos = []

    # Paso 2. Agregá a elegidos cada grupo que tenga algún número de fijos, y el último
    # grupo de la conversación. Ninguno dos veces.

    # Paso 3. Si lo elegido ya ocupa más que el tope, cortá con
    # raise ValueError("lo fijo no entra en el tope")

    # Paso 4. Recorré los grupos desde el más nuevo. Si ya está elegido, seguí con el
    # otro. Si con él se pasa el tope, pará. Si no, agregalo a elegidos.

    return tomar(mensajes, elegidos)
