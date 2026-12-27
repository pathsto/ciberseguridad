# Tus pruebas. Corren contra archivo.py, el de esta misma carpeta.
from cryptography.exceptions import InvalidTag

import archivo

FRASE = "una frase de prueba"


def se_rechaza(funcion, *datos):
    """True si la biblioteca rechaza lo cifrado. Cualquier otro error corta la prueba."""
    try:
        funcion(*datos)
    except InvalidTag:
        return True
    return False


def prueba_ida_y_vuelta():
    datos = archivo.nuevo()
    clave = archivo.clave_para(datos, FRASE, "cuotas")
    archivo.guardar(datos, clave, "cuotas", 1, "Cuota de prueba")
    assert archivo.leer(datos, clave, "cuotas", 1) == "Cuota de prueba"


# Escribí las tuyas acá. El nombre de cada una tiene que empezar con prueba_.


for nombre, prueba in list(globals().items()):
    if nombre.startswith("prueba_"):
        try:
            prueba()
            print("pasa ", nombre)
        except Exception as error:
            print("FALLA", nombre, "-", type(error).__name__)
