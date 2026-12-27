"""Lo que le falta al registro. Se completa en las partes 4 y 5."""
from huella import huella


def del_texto(origen, texto):
    """Parte 4. Los campos que se anotan de cada texto que entra al modelo."""
    return {}


def visto_en(argumentos, textos):
    """Parte 4. Para cada argumento, los pasos de los textos donde aparece su valor.

    argumentos es un diccionario, como {"unidad": "4B"}.
    textos es una lista de diccionarios, como {"paso": 3, "texto": "Leé el mensaje M-30."}.
    """
    return {}


def renglon(hecho):
    """Parte 5. Convierte un hecho de la portería en un renglón. Hoy, texto plano."""
    return f"{hecho['hora']} {hecho['quien']} {hecho['que']}: {hecho['texto']}"
