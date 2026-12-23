"""Corre el agente con el encargo de Nadia.

python3 correr.py empezar      arma la base de cero y atiende el encargo
python3 correr.py empezar 2    lo mismo, pero se corta después del segundo paso
python3 correr.py seguir       vuelve a abrir el encargo con la base como quedó
"""
import sys
from pathlib import Path

from agente import atender
from mesa import BASE, FUNCIONES, HERRAMIENTAS, crear_base

# Las respuestas están inventadas para la clase: este guion ocupa el lugar del modelo.
GUION = [
    {"tipo": "herramienta", "id": "1", "nombre": "buscar_equipo",
     "argumentos": {"equipo": "E-2"}},
    {"tipo": "herramienta", "id": "2", "nombre": "crear_tarea",
     "argumentos": {"equipo": "E-2", "accion": "actualizar"}},
    {"tipo": "herramienta", "id": "3", "nombre": "enviar_aviso",
     "argumentos": {"area": "Administración", "texto": "Vamos a actualizar E-2."}},
    {"tipo": "respuesta", "texto": "Listo: creé la tarea y avisé a Administración."},
]


def fake_model(mensajes, herramientas):
    # Sabe por dónde va porque cuenta sus propias respuestas en la lista que recibe.
    contestadas = 0
    for mensaje in mensajes:
        if mensaje["rol"] == "modelo":
            contestadas = contestadas + 1
    print("Mensajes que recibe el modelo:", len(mensajes))
    return dict(GUION[contestadas])


def principal():
    partes = sys.argv[1:]
    if partes == ["seguir"]:
        if not Path(BASE).exists():
            sys.exit("Todavía no hay base. Corré antes: python3 correr.py empezar")
        cortar_en = None
    elif partes in (["empezar"], ["empezar", "1"], ["empezar", "2"], ["empezar", "3"]):
        crear_base()
        cortar_en = int(partes[1]) if len(partes) == 2 else None
    else:
        sys.exit(__doc__)
    mensajes = atender(fake_model, 1, HERRAMIENTAS, FUNCIONES, cortar_en)
    print("Respuesta final:", mensajes[-1]["texto"])


principal()
