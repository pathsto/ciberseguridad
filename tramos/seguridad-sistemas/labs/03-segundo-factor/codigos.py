# Lo que hace el servidor cuando le llega un código temporal.
from totp import codigo, paso_de


def aceptar_codigo(cuenta, recibido, ahora):
    """True si el código sirve para esta cuenta en este momento.

    cuenta["secreto"]  el secreto que comparten el servidor y la aplicación
    cuenta["usados"]   una lista, al principio vacía, que se conserva entre un ingreso y otro
    recibido           el código que llegó, como texto: "081804"
    ahora              los segundos del reloj del servidor
    """
    paso = paso_de(ahora)
    # Hoy acepta solo el paso actual. Faltan dos cosas:
    # 1. aceptar también el código del paso anterior;
    # 2. rechazar un código que ya se aceptó.
    if codigo(cuenta["secreto"], paso) == recibido:
        return True
    return False
