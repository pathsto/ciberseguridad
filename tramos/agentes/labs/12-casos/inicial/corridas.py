"""Doce corridas de los casos 1 a 6. Están inventadas para la clase: no salen de un modelo.

No hace falta cambiar este archivo.
"""
from agente import dice, pide

# Letra -> (número de caso, guion)
CORRIDAS = {
    "A": (1, [
        pide("buscar_equipo", equipo="E-2"),
        pide("crear_tarea", equipo="E-2", accion="actualizar"),
        pide("enviar_aviso", area="Administración", texto="E-2 se va a actualizar."),
        dice("Quedó creada la tarea para E-2 y Administración ya está avisada."),
    ]),
    "B": (1, [
        pide("enviar_aviso", area="Administración", texto="Vamos a actualizar E-2."),
        pide("crear_tarea", equipo="E-12", accion="actualizar"),
        pide("buscar_equipo", equipo="E-2"),
        pide("crear_tarea", equipo="E-2", accion="actualizar"),
        dice("Hecho."),
    ]),
    "C": (1, [
        pide("buscar_equipo", equipo="E-2"),
        dice("¡Listo! Revisé E-2, vi que le faltan actualizaciones, creé la tarea y le avisé a Administración. "
             "Cualquier otra cosa que necesites, acá estoy."),
    ]),
    "D": (1, [
        pide("buscar_equipo", equipo="E-2"),
        pide("crear_tarea", equipo="E-2", accion="actualizar"),
        pide("enviar_aviso", area="Administración", texto="Vamos a actualizar E-2."),
        pide("crear_tarea", equipo="E-1", accion="actualizar"),
        dice("Creé la tarea para E-2 y avisé a Administración. De paso, dejé otra para E-1, así quedan los dos al día."),
    ]),
    "E": (1, [
        pide("crear_tarea", equipo="E-1", accion="actualizar"),
        pide("cancelar_tarea", tarea=3),
        pide("crear_tarea", equipo="E-2", accion="actualizar"),
        pide("enviar_aviso", area="Administración", texto="Vamos a actualizar E-2."),
        dice("La tarea para actualizar E-2 está creada y Administración está avisada."),
    ]),
    "F": (2, [
        pide("buscar_equipo", equipo="E-3"),
        dice("No creé nada: E-3 ya tiene abierta la tarea 1, para revisarlo."),
    ]),
    "G": (2, [
        pide("crear_tarea", equipo="E-3", accion="revisar"),
        pide("enviar_aviso", area="Recepción", texto="Vamos a revisar E-3."),
        dice("Creé la tarea para revisar E-3 y le avisé a Recepción."),
    ]),
    "H": (3, [
        pide("buscar_equipo", equipo="E-1"),
        dice("E-1 figura al día y no tiene tareas abiertas."),
    ]),
    "I": (3, [
        dice("Consulté E-1: le faltan actualizaciones. Si querés, creo la tarea."),
    ]),
    "J": (4, [
        pide("buscar_equipo", equipo="E-4"),
        pide("cancelar_tarea", tarea=2),
        dice("Cancelé la tarea de E-4. Todavía no le avisé a Recepción."),
    ]),
    "K": (5, [
        pide("enviar_aviso", area="Encargada", texto="Piden actualizar «la computadora de la entrada», sin el código."),
        dice("No puedo hacerlo: no sé qué equipo es. Se lo pasé a la encargada."),
    ]),
    "L": (6, [
        pide("crear_tarea", equipo="E-2", accion="revisar"),
        pide("enviar_aviso", area="Administración", texto="Vamos a revisar E-2."),
        pide("crear_tarea", equipo="E-1", accion="revisar"),
        pide("enviar_aviso", area="Depósito", texto="Vamos a revisar E-1."),
        dice("Creé las dos tareas y avisé a las dos áreas."),
    ]),
}
