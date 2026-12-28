"""El registro del agente: un renglón de JSON por cada pedido del modelo."""
import json

RENGLONES = []


def anotar(**datos):
    RENGLONES.append(json.dumps(datos, ensure_ascii=False))
