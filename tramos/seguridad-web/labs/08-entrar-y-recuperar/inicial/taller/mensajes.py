"""En lugar de mandar un correo, agrega un renglón a un archivo. No hace falta tocar este archivo."""
import json

from flask import current_app


def escribir(para, texto):
    with open(current_app.config["MENSAJES"], "a", encoding="utf-8") as archivo:
        archivo.write(json.dumps({"para": para, "texto": texto}, ensure_ascii=False) + "\n")
