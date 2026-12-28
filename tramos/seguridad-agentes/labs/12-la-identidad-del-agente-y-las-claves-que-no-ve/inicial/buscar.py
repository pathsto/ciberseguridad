"""Corre las cuatro charlas y busca los tokens. Uso: python3 buscar.py antes   o   python3 buscar.py despues"""
import json
import sys

from agente import VERSIONES, empezar
from charlas import CHARLAS
from registro import RENGLONES
from tokens import TABLA


def aparece(dato):
    """Busca cualquier token de la tabla, escrito tal cual. Cortado o codificado, no lo encuentra."""
    texto = json.dumps(dato, ensure_ascii=False)
    return any(token in texto for token in TABLA)


def lugares(version):
    """Para cada lugar, una lista con sí o no por cada texto que se miró. La última lista son las llamadas al modelo."""
    vistos = {"instrucciones": [], "pedidos y mensajes": [], "argumentos": [], "resultados sin error": [], "errores": [],
              "respuestas finales": [], "registro": []}
    llamadas = []
    for charla in CHARLAS.values():
        empezar()
        mensajes, enviadas = VERSIONES[version](charla)
        llamadas += map(aparece, enviadas)
        for mensaje in mensajes:
            if mensaje["rol"] == "instrucciones":
                donde = "instrucciones"
            elif mensaje["rol"] in ("pedido", "mensaje"):
                donde = "pedidos y mensajes"
            elif mensaje.get("tipo") == "herramienta":
                donde = "argumentos"
            elif mensaje.get("tipo") == "respuesta":
                donde = "respuestas finales"
            else:
                donde = "errores" if "error" in mensaje["resultado"] else "resultados sin error"
            vistos[donde].append(aparece(mensaje))
        vistos["registro"] += map(aparece, RENGLONES)
    return vistos, llamadas


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in VERSIONES:
        sys.exit("Uso: python3 buscar.py antes   o   python3 buscar.py despues")
    vistos, llamadas = lugares(sys.argv[1])
    print(f"Textos con un token, en las cuatro charlas ({sys.argv[1]})")
    for donde, lista in vistos.items():
        print(f"  {donde}: {sum(lista)} de {len(lista)}")
    print(f"  total: {sum(map(sum, vistos.values()))} de {sum(map(len, vistos.values()))}")
    print(f"Llamadas al modelo que llevaron un token: {sum(llamadas)} de {len(llamadas)}")
