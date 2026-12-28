"""Decides whether a Pod gets in. It is the second program you complete."""
from leer import contenedores, heredado, propio, sacadas, tipo_de_filtro


def revisar(pod):
    """Returns the list of fields it is rejected for. An empty list means it gets in."""
    motivos = []  # reasons
    for contenedor in contenedores(pod):  # each container
        # Done: it has to say True. If it says nothing, it is rejected too. heredado: the container's value or, if none, the Pod's.
        if heredado(pod, contenedor, "runAsNonRoot") is not True:
            motivos.append("runAsNonRoot")

        # COMPLETE 1. "allowPrivilegeEscalation": it has to say False. It goes only in the container: use propio.

        # COMPLETE 2. "capabilities": sacadas(contenedor), the dropped ones, has to include "ALL".

        # COMPLETE 3. "seccompProfile": tipo_de_filtro(pod, contenedor), the filter's type, has to be "RuntimeDefault" or "Localhost".

    return motivos
