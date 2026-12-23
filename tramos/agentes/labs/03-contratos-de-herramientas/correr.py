# Pasa los pedidos guardados por tu validador y ejecuta los que tienen la forma correcta.
#   python3 correr.py               los diez de pedidos.json
#   python3 correr.py mios.json     los tuyos, escritos de la misma manera
import sys

from comun import atender, leer_json, mostrar
from herramientas import base_nueva
from validador import revisar

base = base_nueva()
contratos = leer_json("contratos.json")
for caso in leer_json(sys.argv[1] if len(sys.argv) > 1 else "pedidos.json"):
    pedido = caso["pedido"]
    print(pedido.get("id"), "·", caso["caso"])
    print("   pide      ", pedido.get("nombre"), pedido.get("argumentos"))
    problemas = revisar(pedido, contratos)
    print("   validador ", "; ".join(problemas) if problemas else "la forma está bien")
    if problemas:
        print("   ejecución  no se ejecutó")
        continue
    try:
        respuesta = atender(base, pedido, contratos, revisar)
    except Exception as error:  # la herramienta se cortó: acá habría caído el programa entero
        print("   ejecución  SE CORTÓ:", f"{type(error).__name__}: {error}")
        continue
    print("   ejecución ", "la herramienta contestó un error:" if respuesta["error"] else "hecho:", respuesta["contenido"])
print()
mostrar(base)
