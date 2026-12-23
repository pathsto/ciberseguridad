"""El registro de las corridas. Faltan los pasos 1 y 2."""
import hashlib
import json
import secrets
from datetime import datetime, timezone

ARCHIVO = "registro.jsonl"

# Lo único que se copia tal cual. Todo lo demás se tapa.
SE_ANOTAN = ["equipo", "accion", "area", "estado", "tarea", "aviso", "error"]


def nueva_corrida(modelo, instrucciones):
    """Lo que se repite en todas las líneas de una corrida, y por qué paso va."""
    return {
        "corrida": "R-" + secrets.token_hex(3),
        "modelo": modelo,
        # Una huella del texto: si las instrucciones cambian, cambia sola.
        "prompt": hashlib.sha256(instrucciones.encode("utf-8")).hexdigest()[:12],
        "paso": 0,
    }


def ahora():
    """La hora del reloj de esta computadora, en UTC."""
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


def tapar(datos):
    """Devuelve una copia de datos, con "[tapado]" donde no se puede copiar el valor."""
    # Paso 1. Recorré datos. Si el nombre está en SE_ANOTAN, copiá el valor.
    # Si no está, poné "[tapado]". No cambies datos: lo van a usar la herramienta y el modelo.
    return {}


def anotar(corrida, hecho, detalle):
    """Agrega una línea a ARCHIVO con un hecho de esta corrida."""
    # Paso 2. Sumá 1 a corrida["paso"]. Armá un diccionario con corrida, paso, hora, modelo,
    # prompt, hecho y todo lo que trae detalle. Agregalo al final de ARCHIVO, como una sola
    # línea de JSON.
