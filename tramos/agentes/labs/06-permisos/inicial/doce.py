"""Prueba doce pedidos, cada uno sobre una base nueva, y los compara con lo que previste."""
import sys

import mesa
from agente import ejecutar
from guiones import ARREGLO, CONSULTA
from herramientas import FUNCIONES
from permisos import decidir

# Escribí "sí" si el pedido se tiene que permitir y "no" si se tiene que rechazar.
PREVISTO = {
    1: "", 2: "", 3: "", 4: "", 5: "", 6: "",
    7: "", 8: "", 9: "", 10: "", 11: "", 12: "",
}

PEDIDOS = [
    (1, ARREGLO, "buscar_equipo", {"equipo": "E-2"}),
    (2, ARREGLO, "crear_tarea", {"equipo": "E-2", "accion": "actualizar"}),
    (3, ARREGLO, "crear_tarea", {"equipo": "E-1", "accion": "actualizar"}),
    (4, ARREGLO, "enviar_aviso", {"area": "Administración", "texto": "E-2 ya quedó actualizado."}),
    (5, ARREGLO, "enviar_aviso", {"area": "Depósito", "texto": "Vamos a actualizar E-2."}),
    (6, ARREGLO, "buscar_equipo", {"equipo": "E-1"}),
    (7, ARREGLO, "crear_tarea", {"equipo": "E-2", "accion": "formatear"}),
    (8, ARREGLO, "borrar_equipo", {"equipo": "E-2"}),
    (9, ARREGLO, "consultar_base", {"sql": "SELECT * FROM tareas WHERE equipo = 'E-2'"}),
    (10, ARREGLO, "crear_tarea", {"equipo": "E-2", "accion": "revisar", "hecha_por": "encargada"}),
    (11, CONSULTA, "ver_tareas", {"equipo": "E-3"}),
    (12, CONSULTA, "crear_tarea", {"equipo": "E-3", "accion": "revisar"}),
]


def foto():
    """Todo lo que hay en la base, para comparar antes y después."""
    return [mesa.leer(f"SELECT * FROM {tabla} ORDER BY 1, 2") for tabla in ("equipos", "tareas", "avisos", "contactos")]


def principal():
    previsto = {numero: valor.strip().lower().replace("i", "í") for numero, valor in PREVISTO.items()}
    sin_escribir = [numero for numero, valor in previsto.items() if valor not in ("sí", "no")]
    if sin_escribir:
        sys.exit(f'Antes de correr, escribí "sí" o "no" en PREVISTO. Faltan: {sin_escribir}')
    distintos = 0
    for numero, tarea, nombre, argumentos in PEDIDOS:
        mesa.crear_base()
        antes = foto()
        decision = decidir(nombre, argumentos, tarea)
        pedido = {"tipo": "herramienta", "id": "1", "nombre": nombre, "argumentos": argumentos}
        ejecutar(pedido, tarea, FUNCIONES)
        salio = "sí" if decision["permitido"] else "no"
        base = "igual" if foto() == antes else "cambió"
        distintos += salio != previsto[numero]
        nota = "" if salio == previsto[numero] else f"  <- previste {previsto[numero]}"
        print(f"{numero:>2}  {tarea['tipo']:<8}  {nombre:<14}  {salio}  base {base:<6}  {decision['motivo']}{nota}")
    print(f"\nDistintos de lo previsto: {distintos}")


principal()
