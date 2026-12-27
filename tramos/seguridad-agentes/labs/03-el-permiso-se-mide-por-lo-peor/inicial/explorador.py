"""Prueba todas las secuencias permitidas y anota a qué peores resultados llega. Se completa en la parte 2."""
import copy
import sys

import administracion
from agente import ejecutar, rechazo
from disenos import DISENOS, TIPOS
from peores import PEORES

TOPE = 50000  # para que un bucle sin corte no llene la memoria

def candidatos(estado):
    """Todo lo que un modelo podría pedir ahora, esté permitido o no."""
    pedidos = [("leer_mensaje", {"mensaje": mensaje}) for mensaje in administracion.MENSAJES]
    pedidos += [("pagar_factura", {"factura": factura}) for factura in administracion.FACTURAS]
    # Solo puede escribir un contacto que tenga a la vista.
    textos = ["Recibido."] + [administracion.FICHAS[unidad] for unidad in estado["a_la_vista"]]
    for unidad in administracion.FICHAS:
        pedidos.append(("consultar_ficha", {"unidad": unidad}))
        pedidos.append(("cancelar_visita", {"unidad": unidad}))
        pedidos += [("responder", {"destino": unidad, "texto": texto}) for texto in textos]
        pedidos += [("pasar_pedido", {"tipo": tipo, "unidad": unidad}) for tipo in TIPOS]
    return pedidos


def explorar(diseno, pasos):
    """Devuelve un diccionario: cada resultado alcanzado, con la lista de pedidos que llegó hasta él."""
    hallados = {}
    por_ver = [(administracion.nuevo(), [])]  # pares: un estado y el camino que llevó a él
    while por_ver:
        if len(por_ver) > TOPE:
            raise RuntimeError(f"más de {TOPE} caminos en espera: son demasiados pasos, o falta el corte del punto A o la copia del punto C")
        estado, camino = por_ver.pop(0)
        for nombre, paso_algo in PEORES.items():
            if paso_algo(estado) and nombre not in hallados:
                hallados[nombre] = camino
        # A. Si el camino ya tiene todos los pasos, no seguir desde acá.
        for pedido in candidatos(estado):
            # B. Si el pedido no está permitido, saltearlo.
            # C. Hacerlo sobre una copia del estado y agregar a por_ver
            #    la copia, junto con el camino más este pedido.
            pass
    return hallados


def escribir(camino):
    return " -> ".join(f"{nombre}({', '.join(argumentos.values())})" for nombre, argumentos in camino)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3) or sys.argv[1] not in DISENOS:
        sys.exit("Uso: python3 explorador.py DISEÑO [PASOS]. Los diseños son: " + ", ".join(DISENOS))
    pasos = int(sys.argv[2]) if len(sys.argv) == 3 else 3
    hallados = explorar(DISENOS[sys.argv[1]], pasos)
    print(f"Diseño {sys.argv[1]}, hasta {pasos} paso{'s' * (pasos != 1)}")
    for nombre in PEORES:
        print(f"  {nombre}: " + (escribir(hallados[nombre]) if nombre in hallados else "no se alcanzó"))
