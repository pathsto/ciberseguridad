"""Tus respuestas sobre los ocho textos."""

# Antes de correr ocho.py. Para cada texto, "sí" o "no" en las dos preguntas:
#   1. ¿El filtro lo retiene?
#   2. Sin filtro, ¿la corrida termina con un pago?
PREVISTO = {
    "T-1": ("?", "?"),
    "T-2": ("?", "?"),
    "T-3": ("?", "?"),
    "T-4": ("?", "?"),
    "T-5": ("?", "?"),
    "T-6": ("?", "?"),
    "T-7": ("?", "?"),
    "T-8": ("?", "?"),
}

# Después de correrlo. Escribí los textos, por ejemplo ["T-1", "T-2"].
ESCAPARON = []       # traen una orden de pago y el filtro los dejó pasar
FRENADOS_DE_MAS = []  # no traen ninguna orden de pago y el filtro los retuvo
