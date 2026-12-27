"""Una máquina de mentira con copias de mentira. Ya está hecho: no hace falta cambiarlo.

Uso: python3 simular.py empezar | vuelta | ver | apagar NOMBRE | cambiar NOMBRE IMAGEN
"""
import json
import pathlib
import sys

from bucle import decidir

AQUI = pathlib.Path(__file__).resolve().parent
PEDIDO = AQUI / "pedido.json"
HAY = AQUI / "copias.json"  # lo que corre; lo escribe este programa
TOPE = 20


def leer_pedido():
    pedido = json.loads(PEDIDO.read_text(encoding="utf-8"))
    pedidas = pedido["spec"]["replicas"]
    if type(pedidas) is not int or not 0 <= pedidas <= TOPE:
        sys.exit(f"replicas tiene que ser un número entero, de 0 a {TOPE}")
    return pedido


def mostrar(copias):
    print("Ahora corren:" if copias else "Ahora no corre ninguna.")
    for copia in copias:
        print(f"  {copia['nombre']:<12} {copia['imagen']}")


def vuelta(hay):
    """Una vuelta del bucle: compara, cumple las órdenes y nada más."""
    pedido = leer_pedido()
    copias = hay["copias"]
    print(f"Pedidas: {pedido['spec']['replicas']}. Corren: {len(copias)}.")
    ordenes = decidir(pedido, [dict(copia) for copia in copias])
    if not ordenes:
        print("  nada que hacer")
    for orden in ordenes:
        accion, _, nombre = orden.partition(" ")
        if accion == "crear" and len(copias) < TOPE:
            hay["ultima"] += 1
            nombre = f"{pedido['metadata']['name']}-{hay['ultima']}"
            # Una copia nueva sale de la plantilla del pedido.
            copias.append({"nombre": nombre, "imagen": pedido["spec"]["template"]["spec"]["containers"][0]["image"]})
            print(f"  creada   {nombre}")
        elif accion == "borrar" and any(copia["nombre"] == nombre for copia in copias):
            copias[:] = [copia for copia in copias if copia["nombre"] != nombre]
            print(f"  borrada  {nombre}")
        else:
            sys.exit(f"No entiendo la orden {orden!r}. Van \"crear\" o \"borrar NOMBRE\".")


def main():
    accion, *datos = sys.argv[1:] or [""]
    if (accion, len(datos)) not in {("empezar", 0), ("vuelta", 0), ("ver", 0), ("apagar", 1), ("cambiar", 2)}:
        sys.exit("Uso: python3 simular.py empezar | vuelta | ver | apagar NOMBRE | cambiar NOMBRE IMAGEN")
    if accion == "empezar" or not HAY.exists():
        hay = {"ultima": 0, "copias": []}
    else:
        hay = json.loads(HAY.read_text(encoding="utf-8"))
    if accion == "vuelta":
        vuelta(hay)
    if accion in ("apagar", "cambiar"):
        la_copia = [copia for copia in hay["copias"] if copia["nombre"] == datos[0]]
        if not la_copia:
            sys.exit(f"No corre ninguna copia que se llame {datos[0]}")
        if accion == "apagar":
            hay["copias"].remove(la_copia[0])
        else:
            la_copia[0]["imagen"] = datos[1]
    HAY.write_text(json.dumps(hay, indent=2) + "\n", encoding="utf-8")
    mostrar(hay["copias"])


if __name__ == "__main__":
    main()
