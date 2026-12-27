"""El registro: una línea JSON por hecho. La escribe el programa, no el modelo."""
import json
from datetime import datetime, timezone


def ahora():
    """La hora de esta computadora, en UTC."""
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class Registro:
    """Agrega al final de un archivo los hechos de una corrida."""

    def __init__(self, archivo, corrida, reloj=ahora):
        self.archivo, self.corrida, self.reloj, self.paso = archivo, corrida, reloj, 0

    def anotar(self, hecho, **detalle):
        """Escribe una línea y devuelve qué paso de la corrida es."""
        self.paso += 1
        linea = {"corrida": self.corrida, "paso": self.paso, "hora": self.reloj(), "hecho": hecho, **detalle}
        with open(self.archivo, "a", encoding="utf-8", newline="\n") as salida:
            salida.write(json.dumps(linea, ensure_ascii=False) + "\n")
        return self.paso


def leer(archivo):
    """Devuelve las líneas de un registro, como diccionarios."""
    with open(archivo, encoding="utf-8") as entrada:
        return [json.loads(renglon) for renglon in entrada]
