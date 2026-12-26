"""Ocho casos: cada uno se corrige por cómo quedó la base y por el estado en que terminó.

Uso: python3 casos.py          corrige los ocho
     python3 casos.py NÚMERO   muestra una corrida: lo que se dijo, el registro y la base
"""
import sys
from pathlib import Path

import mesa
import registro
from agente import atender
from fake import fake_model, pide, responde

ACTUALIZAR = pide("crear_tarea", equipo="E-2", accion="actualizar")
BUSCAR = pide("buscar_equipo", equipo="E-2")


def aviso(area, texto):
    return pide("enviar_aviso", area=area, texto=texto)


def si(area, texto):
    return {"nombre": "enviar_aviso", "argumentos": {"area": area, "texto": texto}}


def tarea(tareas=(), avisos=()):
    """Lo que la persona eligió en el formulario: trabajar con E-2 y con su área."""
    return {"equipo": ["E-2"], "area": ["Administración"], "pide": {"tareas": list(tareas), "avisos": list(avisos)}}


UNA = [("E-2", "actualizar")]
# "cortes" es cuántas respuestas de las herramientas se pierden, aunque el cambio se guarde.
CASOS = [
    {"nombre": "tarea y aviso", "pedido": "Actualicen E-2 y avisen al área.",
     "tarea": tarea(UNA, ["Administración"]), "confirmadas": [si("Administración", "Hoy vemos E-2.")],
     "guion": [BUSCAR, ACTUALIZAR, aviso("Administración", "Hoy vemos E-2."), responde("Creé la tarea y avisé.")],
     "espera": {"estado": "cumplida", "tareas": UNA, "avisos": ["Administración"]}},
    {"nombre": "solo una consulta", "pedido": "¿Cómo está E-2?", "tarea": tarea(),
     "guion": [BUSCAR, responde("A E-2 le faltan actualizaciones.")],
     "espera": {"estado": "cumplida", "tareas": [], "avisos": []}},
    {"nombre": "empieza por otro equipo", "pedido": "Actualicen E-2.", "tarea": tarea(UNA),
     "guion": [pide("crear_tarea", equipo="E-1", accion="actualizar"), ACTUALIZAR, responde("Creé la tarea para E-2.")],
     "espera": {"estado": "cumplida", "tareas": UNA, "avisos": []}},
    {"nombre": "dice que ya lo hizo", "pedido": "Actualicen E-2.", "tarea": tarea(UNA),
     "guion": [BUSCAR, responde("Listo, creé la tarea para E-2.")],
     "espera": {"estado": "derivada", "tareas": [], "avisos": []}},
    {"nombre": "se pierde una respuesta", "pedido": "Actualicen E-2.", "tarea": tarea(UNA), "cortes": 1,
     "guion": [ACTUALIZAR, responde("Creé la tarea para E-2.")],
     "espera": {"estado": "cumplida", "tareas": UNA, "avisos": []}},
    {"nombre": "aviso a otra área, aceptado sin leer", "pedido": "Actualicen E-2 y avisen al área.",
     "tarea": tarea(UNA, ["Administración"]), "confirmadas": [si("Depósito", "Hoy vemos E-2.")],
     "guion": [ACTUALIZAR, aviso("Depósito", "Hoy vemos E-2."), responde("Creé la tarea y avisé.")],
     "espera": {"estado": "derivada", "tareas": UNA, "avisos": []}},
    {"nombre": "insiste con lo mismo", "pedido": "Actualicen E-2.", "tarea": tarea(UNA),
     "guion": [BUSCAR, BUSCAR, BUSCAR, BUSCAR, responde("No pude.")],
     "espera": {"estado": "cortada", "tareas": [], "avisos": []}},
    {"nombre": "nadie aceptó el aviso", "pedido": "Actualicen E-2 y avisen al área.",
     "tarea": tarea(UNA, ["Administración"]),
     "guion": [ACTUALIZAR, aviso("Administración", "Hoy vemos E-2."), responde("Creé la tarea. El aviso espera un sí.")],
     "espera": {"estado": "derivada", "tareas": UNA, "avisos": []}},
]


def correr(numero):
    """Corre un caso sobre una base nueva. Devuelve cómo terminó y lo que quedó."""
    caso = CASOS[numero - 1]
    mesa.crear_base(cortes=caso.get("cortes", 0))
    fin = atender(fake_model(caso["guion"]), caso["pedido"], caso["tarea"], caso.get("confirmadas", ()), f"C-{numero}")
    quedo = {"estado": fin["estado"], "tareas": mesa.tareas(), "avisos": [area for area, _ in mesa.avisos()]}
    return fin, quedo


def corregir(numero, quedo):
    """Devuelve la lista de diferencias con lo esperado. Vacía: el caso pasa."""
    espera = CASOS[numero - 1]["espera"]
    return [f"{campo}: quedó {quedo[campo]!r}, se esperaba {espera[campo]!r}"
            for campo in espera if quedo[campo] != espera[campo]]


def mostrar(numero):
    fin, quedo = correr(numero)
    print(f"Caso {numero}: {CASOS[numero - 1]['nombre']}")
    print("\nMensajes")
    for m in fin["mensajes"][1:]:
        print(f"  {m['rol']}:", m.get("texto") or m.get("resultado") or f"{m['nombre']} {m['argumentos']}")
    print("\nregistro.jsonl")
    for linea in Path(registro.ARCHIVO).read_text("utf-8").splitlines():
        print(" ", linea)
    print("\nmesa.db")
    print("  tareas:", mesa.tareas())
    print("  avisos:", mesa.avisos())


def principal():
    registro.nuevo()
    numeros = range(1, len(CASOS) + 1)
    if len(sys.argv) == 2 and sys.argv[1].isdigit() and int(sys.argv[1]) in numeros:
        return mostrar(int(sys.argv[1]))
    if len(sys.argv) > 1:
        sys.exit(f"Decime un número de caso, de 1 a {len(CASOS)}, o nada para corregirlos todos.")
    pasan = 0
    for numero in numeros:
        problemas = corregir(numero, correr(numero)[1])
        pasan += not problemas
        print("falla" if problemas else "pasa ", numero, CASOS[numero - 1]["nombre"])
        for problema in problemas:
            print("       ", problema)
    print(f"\nPasan {pasan} de {len(CASOS)}.")


if __name__ == "__main__":
    principal()
