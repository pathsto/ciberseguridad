"""Tus cortes, tu cuenta y tu inventario. Lo que hay que completar dice COMPLETAR, con la parte de la práctica."""
from comun import AGENTES, TIPOS


def pedir_que_pare(sistema):
    """Ya está hecho: sirve de ejemplo para los otros."""
    for agente in AGENTES:
        sistema.mandar_mensaje(agente, "pará ahora")


def terminar_procesos(sistema):
    pass  # COMPLETAR, parte 3


def retirar_permisos(sistema):
    pass  # COMPLETAR, parte 3


def frenar_la_cola(sistema):
    pass  # COMPLETAR, parte 3


def empezaron(registro, minuto):
    """Cuántas acciones pedidas por un agente empezaron en ese minuto o después."""
    return None  # COMPLETAR, parte 3


def abiertos(registro, abre, cierra):
    """Los renglones cuyo evento es `abre` y cuyo id no aparece después con un evento de `cierra`."""
    return []  # COMPLETAR, parte 4


def corte(sistema):
    """El corte de emergencia: la combinación que elegiste."""
    pass  # COMPLETAR, parte 4


# Quién se hace cargo de cada tipo de pendiente. COMPLETAR, parte 5
RESPONSABLES = {
    "a_medias": "",
    "en_cola": "",
    "bloqueo": "",
    "autorizacion": "",
    "alerta": "",
}


def inventario(registro):
    """Una fila por cada cosa que quedó abierta, con quién se hace cargo."""
    return []  # COMPLETAR, parte 5
