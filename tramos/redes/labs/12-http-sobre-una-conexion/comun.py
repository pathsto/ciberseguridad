"""Lo que comparten los programas del laboratorio."""
import re


def visible(datos):
    """Muestra los bytes como texto, con los fines de línea escritos."""
    texto = datos.decode("utf-8", "backslashreplace")
    nombres = {"\r\n": "\\r\\n\n", "\n": "\\n\n", "\r": "\\r"}
    return re.sub("\r\n|\n|\r", lambda hallado: nombres[hallado.group()], texto)
