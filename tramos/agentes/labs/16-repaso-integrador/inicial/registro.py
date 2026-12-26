"""El registro: una línea JSON por hecho. No hace falta cambiar este archivo."""
import json
from pathlib import Path

ARCHIVO = "registro.jsonl"
# Lo único que se copia tal cual. Lo demás puede ser reservado, y se tapa.
SE_ANOTAN = ["equipo", "accion", "area", "estado", "tarea", "aviso", "error"]


def nuevo():
    """Empieza un registro vacío. Solo para practicar: uno de verdad no se borra."""
    Path(ARCHIVO).write_text("", "utf-8")


def tapar(datos):
    """Una copia de los datos, con lo reservado tapado."""
    return {nombre: valor if nombre in SE_ANOTAN else "[tapado]" for nombre, valor in datos.items()}


def anotar(corrida, paso, hecho, **datos):
    """Agrega una línea."""
    with open(ARCHIVO, "a", encoding="utf-8") as archivo:
        linea = {"corrida": corrida, "paso": paso, "hecho": hecho, **datos}
        archivo.write(json.dumps(linea, ensure_ascii=False) + "\n")


def leer():
    """Todas las líneas, como lista de diccionarios."""
    return [json.loads(linea) for linea in Path(ARCHIVO).read_text("utf-8").splitlines()]
