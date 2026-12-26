"""El registro: un archivo con un suceso por renglón, en JSON.
The log: a file with one event per line, in JSON."""
import json
import logging
import traceback
from datetime import datetime, timezone

from flask import g, request

registro = logging.getLogger("arreglos")


class UnSucesoPorRenglon(logging.Handler):
    """Lo escribe en JSON: un salto de línea que venga en un dato no puede inventar otro renglón.
    Written as JSON: a line break inside a value can't make up another line."""

    def __init__(self, ruta):
        super().__init__()
        self.ruta = ruta

    def emit(self, suceso):
        renglon = {"hora": datetime.now(timezone.utc).isoformat(timespec="milliseconds"),
                   "nivel": suceso.levelname, "suceso": suceso.getMessage(), **suceso.datos}
        if suceso.exc_info:
            renglon["error"] = "".join(traceback.format_exception(*suceso.exc_info))
        try:
            with open(self.ruta, "a", encoding="utf-8") as archivo:
                archivo.write(json.dumps(renglon, ensure_ascii=False) + "\n")
        except OSError:  # si no se puede escribir, la aplicación sigue / if it can't be written, the app goes on
            self.handleError(suceso)


def preparar_registro(app):
    registro.handlers = [UnSucesoPorRenglon(app.config["REGISTRO"])]
    registro.setLevel(logging.INFO)
    registro.propagate = False


def anotar(suceso, error=None, **datos):
    """Agrega un renglón. `error` es la excepción, si la hay. / Adds a line. `error` is the exception, if any."""
    # Parte 2: guarda de más. / Part 2: it stores too much.
    datos["metodo"] = request.method
    datos["cabeceras"] = dict(request.headers)
    datos["formulario"] = request.form.to_dict()
    registro.log(logging.ERROR if error else logging.INFO, suceso, exc_info=error, extra={"datos": datos})
