"""¿Le llega este archivo a alguien de afuera? Para estudiar: no reemplaza a las herramientas del proveedor."""
from piezas import (BLOQUEO, CON_CUENTA, CUALQUIERA, GRUPO_CON_CUENTA, GRUPO_TODOS, LISTA, NADIE, NO_SE,
                    como_lista, forma_rara, habla_de_leerlo, permisos_de_lista, sentencias)


def nombra_a_cualquiera(sentencia):
    """True si Principal es "*" o {"AWS": "*"}, también adentro de una lista."""
    principal = sentencia["Principal"]
    if isinstance(principal, dict):
        principal = principal["AWS"]
    return "*" in como_lista(principal)


def grupo_de_la_lista(deposito):
    """CUALQUIERA, CON_CUENTA o None, según a qué grupo deja leer la lista de acceso."""
    grupo = None
    for quien, permiso in permisos_de_lista(deposito):
        if permiso in ("READ", "FULL_CONTROL"):
            if quien == GRUPO_TODOS:
                return CUALQUIERA
            if quien == GRUPO_CON_CUENTA:
                grupo = CON_CUENTA
    return grupo


def regla_de_politica(deposito, efecto):
    """El nombre de la primera línea con ese efecto que alcanza a alguien de afuera, o None."""
    for sid, sentencia in sentencias(deposito):
        if sentencia["Effect"] == efecto and nombra_a_cualquiera(sentencia) and habla_de_leerlo(sentencia, deposito):
            return sid
    return None


def decidir(deposito, bloqueo):
    """Devuelve dos cosas: a quién le llega y qué regla lo decidió. bloqueo es True si está prendido."""
    raro = forma_rara(deposito)
    if raro:
        return NO_SE, raro
    prohibe = regla_de_politica(deposito, "Deny")
    abre = regla_de_politica(deposito, "Allow")
    grupo = grupo_de_la_lista(deposito)
    if prohibe:
        return NADIE, prohibe
    if not abre and not grupo:
        return NADIE, None
    if bloqueo:
        return NADIE, BLOQUEO
    if abre:
        return CUALQUIERA, abre
    return grupo, LISTA
