"""Las funciones que el programa le puede ejecutar al modelo."""
import mesa


def ver_tareas(equipo):
    """Muestra las tareas abiertas de un equipo."""
    # Parte 3. Usá mesa.leer, que abre la base solo para leer. Devolvé
    # {"tareas": [{"tarea": 1, "accion": "revisar"}]}, con un diccionario por cada
    # tarea abierta de ese equipo. Si no hay ninguna, la lista va vacía.
    raise NotImplementedError("falta escribir ver_tareas")


FUNCIONES = {
    "buscar_equipo": mesa.buscar_equipo,
    "crear_tarea": mesa.crear_tarea,
    "enviar_aviso": mesa.enviar_aviso,
    "consultar_base": mesa.consultar_base,
    "cerrar_tarea": mesa.cerrar_tarea,
    "cambiar_area": mesa.cambiar_area,
    "borrar_equipo": mesa.borrar_equipo,
    "ver_contactos": mesa.ver_contactos,
}
