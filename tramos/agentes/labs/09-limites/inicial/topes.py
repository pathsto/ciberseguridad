"""Los topes del agente. Los lee el programa: el modelo no los recibe.

Un millón es lo mismo que no tener tope. Ajustalos en la parte 5.
"""

TOPES = {
    "vueltas": 1_000_000,   # cuántas veces se llama al modelo
    "iguales": 1_000_000,   # cuántas veces se ejecuta la misma llamada
    "segundos": 1_000_000,  # cuánto puede durar la corrida
    "costo": 1_000_000,     # unidades ficticias: una por cada mensaje que recibe el modelo
}
