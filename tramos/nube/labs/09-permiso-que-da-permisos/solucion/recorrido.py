"""Quién puede actuar como quién, y a qué llega. Tiene tres huecos completos."""
from piezas import EC2, MAQUINA, arn, confia_en, otros_pasos, permitido, roles, se_da_permisos


def puede_maquina(nube, quien, rol):
    """Hueco 1. True si quien puede crear una máquina y ponerle ese rol. Son tres cosas a la vez."""
    crea = permitido(nube, quien, "ec2:RunInstances", MAQUINA)
    pasa = permitido(nube, quien, "iam:PassRole", arn(rol), {"iam:PassedToService": EC2})
    return crea and pasa and confia_en(nube, rol, EC2)


def pasos_desde(nube, quien):
    """Ya viene hecha. Los pasos que puede dar una identidad: lista de (paso, hacia)."""
    pasos = otros_pasos(nube, quien)
    for rol in roles(nube):
        if rol != quien and puede_maquina(nube, quien, rol):
            pasos.append(("maquina", rol))
    return pasos


def recorrer(nube, inicio):
    """Hueco 2. Un diccionario: cada identidad a la que se llega, con la lista de pasos (desde, paso, hacia)."""
    caminos = {inicio: []}
    pendientes = [inicio]
    while pendientes:
        actual = pendientes.pop(0)
        for paso, hacia in pasos_desde(nube, actual):
            if hacia not in caminos:
                caminos[hacia] = caminos[actual] + [(actual, paso, hacia)]
                pendientes.append(hacia)
    return caminos


def camino_a(nube, inicio, accion, recurso):
    """Hueco 3. Los pasos hasta alguien que puede hacer ese pedido. Lista vacía: lo puede inicio. None: no llega."""
    caminos = recorrer(nube, inicio)
    for identidad in caminos:
        if permitido(nube, identidad, accion, recurso):
            return caminos[identidad]
    return se_da_permisos(nube, caminos)
