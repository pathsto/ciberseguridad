"""Decide si un Pod entra. Es el segundo programa que se completa."""
from leer import contenedores, heredado, propio, sacadas, tipo_de_filtro


def revisar(pod):
    """Devuelve la lista de campos por los que se rechaza. Una lista vacía quiere decir que entra."""
    motivos = []
    for contenedor in contenedores(pod):
        # Hecho: tiene que decir True. Si no dice nada, también se rechaza.
        if heredado(pod, contenedor, "runAsNonRoot") is not True:
            motivos.append("runAsNonRoot")

        if propio(contenedor, "allowPrivilegeEscalation") is not False:
            motivos.append("allowPrivilegeEscalation")

        if "ALL" not in sacadas(contenedor):
            motivos.append("capabilities")

        if tipo_de_filtro(pod, contenedor) not in ("RuntimeDefault", "Localhost"):
            motivos.append("seccompProfile")

    return motivos
