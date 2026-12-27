"""Muestra un registro, con el número de cada línea. Uso: python3 ver.py ARCHIVO [CAMPO=VALOR ...]

Con uno o más CAMPO=VALOR, muestra solo las líneas que cumplen todos. Busca también adentro
de argumentos y de resultado. Una huella se puede escribir por el comienzo.
"""
import json
import sys

from registro import leer


def cumple(linea, campo, valor):
    """Dice si la línea tiene ese campo con ese valor."""
    lugares = [linea, linea.get("argumentos", {}), linea.get("resultado", {})]
    valores = [str(lugar[campo]) for lugar in lugares if campo in lugar]
    if campo == "permitido":
        valor = {"true": "True", "false": "False"}.get(valor.lower(), valor)
    return any(v == valor or (campo == "huella" and v.startswith(valor)) for v in valores)


def corta(linea):
    """Lo que no es corrida, paso, hora ni hecho. De la huella, los primeros 12 caracteres."""
    resto = {c: v for c, v in linea.items() if c not in ("corrida", "paso", "hora", "hecho")}
    if "huella" in resto:
        resto["huella"] = str(resto["huella"])[:12] + "…"
    return json.dumps(resto, ensure_ascii=False)


if __name__ == "__main__":
    if len(sys.argv) < 2 or not all("=" in pedido for pedido in sys.argv[2:]):
        sys.exit("Uso: python3 ver.py ARCHIVO [CAMPO=VALOR ...]")
    pedidos = [pedido.split("=", 1) for pedido in sys.argv[2:]]
    for numero, linea in enumerate(leer(sys.argv[1]), 1):
        if all(cumple(linea, campo, valor) for campo, valor in pedidos):
            print(f"{numero:>2}  {linea['hora'][5:16]}  {linea['corrida']}  paso {linea['paso']:<2} "
                  f"{linea['hecho']:<9} {corta(linea)}")
