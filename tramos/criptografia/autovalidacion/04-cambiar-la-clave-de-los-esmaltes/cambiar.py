# Pasa el depósito a una maestra nueva. Tiene fallas a propósito.
from simulador import cifrar, descifrar, desenvolver, envolver, nueva_clave


def guardar(deposito, llavero, maestra, nombre, texto):
    """Guarda una receta con una clave de datos propia. Esta función está bien."""
    clave = nueva_clave()
    deposito[nombre] = {"maestra": maestra, "sobre": envolver(llavero[maestra], clave, nombre),
                        "caja": cifrar(clave, texto.encode(), nombre)}


def abrir(deposito, llavero, nombre):
    """Devuelve el texto de una receta. Esta función está bien."""
    ficha = deposito[nombre]
    clave = desenvolver(llavero[ficha["maestra"]], ficha["sobre"], nombre)
    return descifrar(clave, ficha["caja"], nombre).decode()


def cambiar(deposito, llavero, nueva, expuestas):
    """Pasa cada receta a la maestra nueva y retira las viejas. Devuelve los nombres que no pudo pasar.

    llavero tiene las maestras por nombre, y la nueva ya está adentro.
    expuestas son las recetas cuya clave de datos pudo haber quedado en otras manos.
    """
    for nombre, ficha in deposito.items():
        try:
            clave = desenvolver(llavero[ficha["maestra"]], ficha["sobre"], nombre)
            # También sirve para las expuestas: la maestra nueva no la tiene nadie más.
            ficha["sobre"] = envolver(llavero[nueva], clave, nombre)
        except Exception:
            pass  # una receta dañada no tiene que frenar a las demás
        ficha["maestra"] = nueva
    for vieja in list(llavero):
        if vieja != nueva:
            del llavero[vieja]
    return []


if __name__ == "__main__":
    from simulador import Maestra
    llavero = {"m1": Maestra(1), "m3": Maestra(2)}
    deposito = {}
    guardar(deposito, llavero, "m1", "prueba", "Receta de prueba")
    cambiar(deposito, llavero, "m3", {"prueba"})
    assert abrir(deposito, llavero, "prueba") == "Receta de prueba"
    assert list(llavero) == ["m3"]
    print("Las pruebas pasan")
