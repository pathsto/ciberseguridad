"""Pide dos veces con la misma clave y una con otra. No usa el agente."""
import mesa

mesa.crear_base()
for clave in ("k-1", "k-1", "k-2"):
    try:
        print(clave, mesa.crear_tarea("E-2", "actualizar", clave))
    except Exception as error:
        print(clave, f"{type(error).__name__}: {error}")
