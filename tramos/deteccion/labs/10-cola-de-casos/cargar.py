"""Trae trabajo/cola.py, o explica por qué no se puede."""
import importlib.util
import sys

from apoyo import TRABAJO


def explicar(error):
    """Un error de cola.py, en una línea."""
    if isinstance(error, NameError) and "____" in str(error):
        renglon = error.__traceback__
        while renglon.tb_next:
            renglon = renglon.tb_next
        return f"trabajo/cola.py: queda un hueco ____ en «{renglon.tb_frame.f_code.co_name}»"
    if isinstance(error, SyntaxError):
        return f"trabajo/cola.py, línea {error.lineno}: Python no la entiende ({error.msg})"
    return f"trabajo/cola.py: {type(error).__name__}: {error}"


def cargar():
    archivo = TRABAJO / "cola.py"
    if not archivo.exists():
        sys.exit("No hay trabajo/cola.py: corré bash preparar.sh")
    molde = importlib.util.spec_from_file_location("cola", archivo)
    modulo = importlib.util.module_from_spec(molde)
    try:
        molde.loader.exec_module(modulo)
    except Exception as error:
        sys.exit(explicar(error))
    return modulo
