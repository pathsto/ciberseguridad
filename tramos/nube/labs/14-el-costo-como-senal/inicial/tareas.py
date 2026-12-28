"""Corre cuatro tareas con tu agente.py y un modelo de mentira. No llama a ningún modelo de verdad.

Uso: python3 tareas.py
"""
from agente import atender

# Cuántas llamadas necesita cada tarea. A t-118 el modelo nunca le dice «listo».
NECESITA = {"t-115": 2, "t-116": 6, "t-117": 14, "t-118": None}
MANO = 7200  # 30 horas a 240 llamadas por hora: ahí Nahuel la detuvo a mano


class DetenidaAMano(BaseException):
    pass


def modelo(tarea, llamadas):
    if llamadas >= MANO:
        raise DetenidaAMano
    necesita = NECESITA[tarea]
    return "listo" if necesita and llamadas + 1 >= necesita else "falta"


def main():
    for tarea in NECESITA:
        try:
            resultado, llamadas = atender(tarea, modelo)
        except DetenidaAMano:
            resultado, llamadas = "nadie la cortó: la detuvo Nahuel", MANO
        print(f"{tarea}  {resultado}  {llamadas} llamadas, {llamadas / 100:.2f} créditos")


if __name__ == "__main__":
    main()
