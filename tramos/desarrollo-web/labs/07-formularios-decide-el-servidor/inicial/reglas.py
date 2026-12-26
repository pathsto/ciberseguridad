"""Las reglas de un arreglo, separadas de la ruta. / The rules for a repair, separate from the route.

    python reglas.py      pasa tus diez envíos por tus reglas, sin servidor
                          runs your ten submissions through your rules, without a server
"""
SECTORES = ["Ascensor", "Entrada", "Garaje", "Pasillo", "Patio"]


def limpiar(formulario):
    """Toma los tres campos y nada más. Si falta uno, queda vacío. Saca los espacios de las puntas.
    Takes the three fields and nothing else. A missing one becomes empty. Trims both ends."""
    return {
        campo: formulario.get(campo, "").replace("\r\n", "\n").strip()
        for campo in ("titulo", "detalle", "sector")
    }


def revisar(datos):
    """Recibe lo que devuelve limpiar. Devuelve {campo: motivo}; si está todo bien, {}.
    Receives what limpiar returns. Returns {field: reason}; if everything is fine, {}."""
    errores = {}
    # Escribí acá tus reglas. / Write your rules here.
    return errores


if __name__ == "__main__":
    from envios import ENVIOS

    for numero, campos in ENVIOS.items():
        print(numero, revisar(limpiar(campos)) or "{}")
