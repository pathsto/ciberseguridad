"""Tus reglas. Las que deciden devuelven dos cosas: el destino y el motivo."""
from comun import (ABAJO, ARRIBA, BAJAR, COMPROBADA, ESPERA, PERSONA, QUEDA, SUBIR, TOPE, comprobar, eventos_citados,
                   habla_de)


def decidir_subir(cambio, datos, subidas):
    """Parte 3. Subir es fácil, con un tope por turno."""
    # subidas dice cuántas alertas ya puso arriba el agente en este turno.
    return QUEDA, "falta escribir decidir_subir"


def decidir_bajar(cambio, alerta, datos):
    """Parte 3. Bajar exige que se compruebe toda la evidencia, y que hable de esa alerta."""
    return QUEDA, "falta escribir decidir_bajar"


def decidir(cambio, alerta, datos, subidas):
    """Elige la regla según lo que pide el agente."""
    if cambio["accion"] == SUBIR:
        return decidir_subir(cambio, datos, subidas)
    if cambio["accion"] == BAJAR:
        return decidir_bajar(cambio, alerta, datos)
    # Parte 3. Acá llega un pedido de cerrar. ¿Qué destino le toca, y por qué no mira la evidencia?
    return QUEDA, "falta decidir qué pasa con un cierre"


def problemas(antes, turno):
    """Parte 4. Una lista de textos con lo que está mal al terminar. Vacía si está todo bien."""
    # antes es la lista de ids del comienzo. turno["cola"], turno["bajadas"] y turno["cerradas"] son listas de ids.
    # turno["registro"] tiene un renglón por cada pedido: un diccionario con "id" y "motivo", entre otros datos.
    return ["falta escribir problemas"]


def ninguna(total, malas, muestra):
    """Parte 5. La probabilidad, de 0 a 1, de que una muestra al azar no traiga ninguna de las malas."""
    return None
