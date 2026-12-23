"""El agente simulado: convierte un pedido en un filtro. No es un modelo: son respuestas fijas."""

RESPUESTAS = {
    "las baratas": {"campo": "costo", "operador": "<", "valor": "10000"},
    "las de Rivas": {"campo": "apellido", "operador": "=", "valor": "Rivas"},
}


def proponer(pedido):
    return RESPUESTAS.get(pedido, {"campo": "costo", "operador": ">", "valor": "0"})
