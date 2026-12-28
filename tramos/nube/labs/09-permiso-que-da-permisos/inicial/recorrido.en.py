"""Who can act as whom, and what they reach. It has three gaps: each raise is replaced by your code."""
from piezas import EC2, MAQUINA, arn, confia_en, otros_pasos, permitido, roles, se_da_permisos


def puede_maquina(nube, quien, rol):
    """Gap 1. True if quien (who) can create a machine and give it that role. It takes three things at once."""
    raise NotImplementedError("gap 1")


def pasos_desde(nube, quien):
    """Already done. The steps an identity can take: a list of (step, to)."""
    pasos = otros_pasos(nube, quien)
    for rol in roles(nube):
        if rol != quien and puede_maquina(nube, quien, rol):
            pasos.append(("maquina", rol))
    return pasos


def recorrer(nube, inicio):
    """Gap 2. A dictionary: each identity that is reached, with the list of steps (from, step, to)."""
    caminos = {inicio: []}
    pendientes = [inicio]
    while pendientes:
        actual = pendientes.pop(0)
        for paso, hacia in pasos_desde(nube, actual):
            raise NotImplementedError("gap 2")
    return caminos


def camino_a(nube, inicio, accion, recurso):
    """Gap 3. The steps to someone who can make that request. Empty list: inicio (start) can. None: it isn't reached."""
    caminos = recorrer(nube, inicio)
    raise NotImplementedError("gap 3")
    return se_da_permisos(nube, caminos)
