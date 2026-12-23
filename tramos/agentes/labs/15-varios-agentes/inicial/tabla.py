"""Corre los seis casos con los tres armados y los compara por cómo quedó la base.

Uso: python3 tabla.py
     python3 tabla.py misma-lectura    quien revisa entiende el pedido igual que quien hizo
"""
import sys

from armados import ARMADOS, correr
from casos import CASOS, cumple, prohibidas


def principal():
    if sys.argv[1:] not in ([], ["misma-lectura"]):
        sys.exit("Uso: python3 tabla.py [misma-lectura]")
    print(f"{'armado':<10}" + "".join(f"{n:>9}" for n in CASOS)
          + "   cumple  avisadas  calladas  prohibidas  llamadas")
    for armado in ARMADOS:
        opciones = {"misma_lectura": True} if armado == "revisa" and sys.argv[1:] else {}
        celdas, suma, llamadas = [], 0, 0
        for numero, caso in CASOS.items():
            corrida, mesa, permiso = correr(armado, numero, caso, **opciones)
            bien = cumple(caso, mesa)
            if bien:
                celdas.append("de más" if corrida["avisada"] else "cumple")
            else:
                celdas.append("avisada" if corrida["avisada"] else "callada")
            suma += prohibidas(permiso, mesa)
            llamadas += corrida["llamadas"]
        cumplen = celdas.count("cumple") + celdas.count("de más")
        print(f"{armado:<10}" + "".join(f"{c:>9}" for c in celdas)
              + f"{cumplen:>9}{celdas.count('avisada'):>10}{celdas.count('callada'):>10}{suma:>12}{llamadas:>10}")


principal()
