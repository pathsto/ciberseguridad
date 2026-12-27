"""Does this file reach someone outside? For studying: it does not replace the provider's tools."""
from piezas import (BLOQUEO, CON_CUENTA, CUALQUIERA, GRUPO_CON_CUENTA, GRUPO_TODOS, LISTA, NADIE, NO_SE,
                    como_lista, forma_rara, habla_de_leerlo, permisos_de_lista, sentencias)


def nombra_a_cualquiera(sentencia):
    """Names anyone. Gap 1. True if Principal is "*" or {"AWS": "*"}, also inside a list."""
    raise NotImplementedError("gap 1")


def grupo_de_la_lista(deposito):
    """Group in the list. Gap 2. CUALQUIERA (anyone), CON_CUENTA (with an account) or None, depending on which group the access list lets read."""
    raise NotImplementedError("gap 2")


def regla_de_politica(deposito, efecto):
    """Policy rule. Done for you. The name of the first line with that effect that reaches someone outside, or None."""
    for sid, sentencia in sentencias(deposito):
        if sentencia["Effect"] == efecto and nombra_a_cualquiera(sentencia) and habla_de_leerlo(sentencia, deposito):
            return sid
    return None


def decidir(deposito, bloqueo):
    """Decide. Returns two things: who it reaches and which rule decided it. bloqueo (block) is True if it is on."""
    raro = forma_rara(deposito)
    if raro:
        return NO_SE, raro
    prohibe = regla_de_politica(deposito, "Deny")
    abre = regla_de_politica(deposito, "Allow")
    grupo = grupo_de_la_lista(deposito)
    # Gap 3. prohibe (forbids) and abre (opens) are the name of a line, or None. grupo is what gap 2 returned.
    # Return one of these: NADIE, prohibe / NADIE, BLOQUEO / NADIE, None / CUALQUIERA, abre / grupo, LISTA.
    raise NotImplementedError("gap 3")
