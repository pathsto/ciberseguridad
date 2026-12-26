"""La configuración: lo que cambia entre una instalación y otra.
The configuration: what changes from one installation to another."""
from pathlib import Path


def leer(entorno):
    """Recibe las variables de entorno y devuelve la configuración, un diccionario.
    Takes the environment variables and returns the configuration, a dictionary."""
    # Parte 2: hoy devuelve valores fijos y no mira `entorno`.
    # Part 2: today it returns fixed values and doesn't look at `entorno`.
    return {
        "DATABASE": str(Path(__file__).resolve().with_name("arreglos.db")),
        "PUERTO": 8141,
        "MINUTOS_DE_SESION": 480,
        "COOKIE_SECURE": False,
    }
