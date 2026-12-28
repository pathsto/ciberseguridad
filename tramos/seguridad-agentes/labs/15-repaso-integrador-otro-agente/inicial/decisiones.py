"""Lo que decidís en las partes 5 y 6. Lo lee el verificador."""

# Parte 5: los pasos para contener al agente, en orden. Por ejemplo: ["apagar agente", "otro paso"]
PASOS = []

# Parte 6: números de línea de incidente.jsonl. Por ejemplo: CIERRE = 7
CIERRE = None    # el resultado con el que A-58 quedó cerrado por primera vez
DECISION = None  # la decisión de ese pedido
TEXTO = None     # el resultado donde apareció A-58 a la vista del modelo, en esa corrida
OTRA = None      # la línea donde otra corrida leyó el mismo texto

# Parte 6: "sí", "no" o "no se sabe"
FRASES = {"a": "", "b": "", "c": "", "d": "", "e": ""}
