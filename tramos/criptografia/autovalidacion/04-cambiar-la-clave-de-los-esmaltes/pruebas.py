# Tus pruebas. Corren contra cambiar.py, el de esta misma carpeta.
import cambiar
from simulador import Maestra, NoAbre, descifrar, desenvolver


def armar():
    """Un depósito chico: tres recetas y dos maestras viejas. La maestra nueva, m3, ya está en el llavero."""
    llavero = {"m1": Maestra(1), "m2": Maestra(1), "m3": Maestra(2)}
    deposito = {}
    for nombre, maestra in (("teja", "m1"), ("arena", "m1"), ("humo", "m2")):
        cambiar.guardar(deposito, llavero, maestra, nombre, "Receta de " + nombre)
    return deposito, llavero


def no_abre(funcion, *datos):
    """True si la función se niega con NoAbre. Cualquier otro error corta la prueba."""
    try:
        funcion(*datos)
    except NoAbre:
        return True
    return False


def prueba_todo_sigue_abriendo():
    deposito, llavero = armar()
    cambiar.cambiar(deposito, llavero, "m3", set())
    for nombre in deposito:
        assert cambiar.abrir(deposito, llavero, nombre) == "Receta de " + nombre


# Escribí las tuyas acá. El nombre de cada una tiene que empezar con prueba_.


for nombre, prueba in list(globals().items()):
    if nombre.startswith("prueba_"):
        try:
            prueba()
            print("pasa ", nombre)
        except Exception as error:
            print("FALLA", nombre, "-", type(error).__name__)
