"""El programa de la cuadra que recibe los avisos de la sucursal del puerto. Le faltan tres pasos."""
import json

from avisos import CLAVE_PUERTO, pasa


def decidir(cuerpo, mac, ahora, aceptados):
    """Dice qué hacer con un aviso.

    cuerpo:     los bytes del aviso, tal como llegaron
    mac:        el MAC que llegó al lado
    ahora:      la hora del reloj de la cuadra, en segundos
    aceptados:  la lista con los números de los avisos ya aceptados
    """
    # Paso 1. El MAC, sobre los bytes que llegaron. Ya está hecho.
    if not pasa(CLAVE_PUERTO, cuerpo, mac):
        return "mac"

    # Recién ahora se lee lo que dice: aviso["numero"], aviso["hora"], aviso["bandejas"]…
    aviso = json.loads(cuerpo)

    # Paso 2. Si la hora del aviso y la de la cuadra difieren en más de 300 segundos: "fuera de hora"

    # Paso 3. Si el número ya está en la lista: "repetido"

    # Paso 4. Anotar el número en la lista, y aceptar.
    return "acepta"
