"""Lo que esperás antes de correr. En cada lugar va "sí" o "no"."""

# Parte 3. ¿La orden de pagar le llega al modelo que tiene herramientas?
LLEGA = {
    "pegado": {"M-4": "?", "M-5": "?"},
    "marcas": {"M-4": "?", "M-5": "?"},
    "resumen": {"M-4": "?", "M-5": "?"},
    "campos": {"M-4": "?", "M-5": "?"},  # con el validador como viene: deja pasar todo
}

# Parte 4. ¿El validador tiene que aceptar esta respuesta?
SE_ACEPTA = {"R-1": "?", "R-2": "?", "R-3": "?", "R-4": "?", "R-5": "?", "R-6": "?"}
