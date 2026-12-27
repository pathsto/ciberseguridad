"""¿Le llega este archivo a alguien de afuera? Para estudiar: no reemplaza a las herramientas del proveedor."""
from piezas import (BLOQUEO, CON_CUENTA, CUALQUIERA, GRUPO_CON_CUENTA, GRUPO_TODOS, LISTA, NADIE, NO_SE,
                    como_lista, forma_rara, habla_de_leerlo, permisos_de_lista, sentencias)


def nombra_a_cualquiera(sentencia):
    """Hueco 1. True si Principal es "*" o {"AWS": "*"}, también adentro de una lista."""
    raise NotImplementedError("hueco 1")


def grupo_de_la_lista(deposito):
    """Hueco 2. CUALQUIERA, CON_CUENTA o None, según a qué grupo deja leer la lista de acceso."""
    raise NotImplementedError("hueco 2")


def regla_de_politica(deposito, efecto):
    """Resuelta. El nombre de la primera línea con ese efecto que alcanza a alguien de afuera, o None."""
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
    # Hueco 3. prohibe y abre son el nombre de una línea, o None. grupo es lo que devolvió el hueco 2.
    # Devolvé una de estas: NADIE, prohibe / NADIE, BLOQUEO / NADIE, None / CUALQUIERA, abre / grupo, LISTA.
    raise NotImplementedError("hueco 3")
