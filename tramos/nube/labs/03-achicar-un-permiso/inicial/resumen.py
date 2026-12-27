"""Cuenta qué usó un programa según el registro. Uso: python3 resumen.py registro.json"""
import sys

from evaluador import leer


def main():
    if len(sys.argv) != 2:
        sys.exit("Uso: python3 resumen.py registro.json")
    pedidos = leer(sys.argv[1])
    dias = [pedido["fecha"][:10] for pedido in pedidos]
    print(f"{len(pedidos)} pedidos, del {min(dias)} al {max(dias)}")
    grupos = {}
    for pedido in pedidos:
        lugar = pedido["recurso"][len("arn:aws:s3:::"):]
        if "/" in lugar:
            lugar = lugar[:lugar.rindex("/") + 1]
        prefijo = pedido.get("datos", {}).get("s3:prefix")
        if prefijo is not None:
            lugar += f", prefijo {prefijo}"
        grupos.setdefault((pedido["accion"], lugar), []).append(pedido["fecha"][:10])
    for (accion, lugar), fechas in sorted(grupos.items(), key=lambda grupo: -len(grupo[1])):
        cuando = fechas[0] if len(fechas) == 1 else f"{min(fechas)} a {max(fechas)}"
        print(f"{len(fechas):>4}  {accion:<16} {lugar}  ({cuando})")


if __name__ == "__main__":
    main()
