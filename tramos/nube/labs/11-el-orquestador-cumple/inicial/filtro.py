"""Decide si un Pod entra. Es el segundo programa que se completa."""
from leer import contenedores, heredado, propio, sacadas, tipo_de_filtro


def revisar(pod):
    """Devuelve la lista de campos por los que se rechaza. Una lista vacía quiere decir que entra."""
    motivos = []
    for contenedor in contenedores(pod):
        # Hecho: tiene que decir True. Si no dice nada, también se rechaza.
        if heredado(pod, contenedor, "runAsNonRoot") is not True:
            motivos.append("runAsNonRoot")

        # COMPLETAR 1. "allowPrivilegeEscalation": tiene que decir False. Va solo en el contenedor: usá propio.

        # COMPLETAR 2. "capabilities": sacadas(contenedor) tiene que traer "ALL".

        # COMPLETAR 3. "seccompProfile": tipo_de_filtro(pod, contenedor) tiene que ser "RuntimeDefault" o "Localhost".

    return motivos
