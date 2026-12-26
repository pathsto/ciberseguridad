"""Pone dos fallas al azar en agente.py y guarda la respuesta aparte.

NO LEAS ESTE ARCHIVO antes de terminar la parte 4: adentro están todas las fallas.

Uso: python3 fallas.py poner     pone dos fallas en agente.py
     python3 fallas.py ver       muestra cuáles eran, cuando ya terminaste
     python3 fallas.py ver en    lo mismo, en inglés
"""
import base64
import json
import secrets
import sys
from pathlib import Path

RESPUESTA = "respuesta.txt"
AGENTE = "agente.py"

# Cada falla: quién la ve, el texto original, el texto con la falla y la explicación.
FALLAS = {
    "contrato": {
        "la_ve": "pruebas",
        "original": " or (valores and argumentos[campo] not in valores):",
        "cambio": ":",
        "es": "controlar() mira que cada valor sea un texto y no que esté en la lista del contrato. Deja crear una tarea con "
              "una acción que no existe. Falla test_contrato. Se arregla comparando también con la lista.",
        "en": "controlar() checks that each value is text and not that it is in the contract's list. It lets a task be created "
              "with an action that doesn't exist. test_contrato fails. The fix is to compare with the list too.",
    },
    "confirmacion": {
        "la_ve": "pruebas",
        "original": "accion not in confirmadas",
        "cambio": 'nombre not in [c["nombre"] for c in confirmadas]',
        "es": "controlar() compara solo el nombre de la herramienta con lo que la persona aceptó. Un sí para un aviso sirve "
              "para mandar otro. Falla test_confirmacion_de_otro_texto. Se arregla comparando la acción entera.",
        "en": "controlar() compares only the name of the tool with what the person accepted. A yes for one notice is good for "
              "sending another. test_confirmacion_de_otro_texto fails. The fix is to compare the whole action.",
    },
    "tope": {
        "la_ve": "pruebas",
        "original": "if paso >= TOPE:",
        "cambio": "if paso > TOPE:",
        "es": "El corte llega una vuelta tarde: el modelo se llama siete veces y no seis. Falla test_tope, que encuentra siete "
              "tareas. Se arregla cortando cuando paso ya vale TOPE.",
        "en": "The cut comes one turn late: the model is called seven times, not six. test_tope fails, because it finds seven "
              "tasks. The fix is to cut when paso has already reached TOPE.",
    },
    "area": {
        "la_ve": "casos",
        "original": 'for campo in ("equipo", "area"):',
        "cambio": 'for campo in ("equipo",):',
        "es": "El permiso mira el equipo y se olvida del área. Si una persona acepta sin leer un aviso para otra área, sale. "
              "Lo ve el caso 6. Las pruebas que venían miran solo el equipo. Se arregla controlando los dos campos.",
        "en": "The permission looks at the machine and forgets the area. If a person accepts a notice for another area without "
              "reading it, it goes out. Case 6 sees it. The tests provided only look at the machine. The fix is to check both fields.",
    },
    "estado": {
        "la_ve": "casos",
        "original": '            if falta(tarea):\n                return terminar("derivada", "falta algo de lo pedido: sigue una persona")\n',
        "cambio": "",
        "es": "La corrida termina como cumplida porque el modelo contestó, sin mirar la base. Lo ven los casos 4, 6 y 8. Las "
              "pruebas que venían no miran el estado. Se arregla llamando a falta(tarea) antes de decir cumplida, y "
              "terminando como derivada si devuelve algo.",
        "en": "The run ends as completed (cumplida) because the model answered, without looking at the database. Cases 4, 6 and "
              "8 see it. The tests provided don't look at the status. The fix is to call falta(tarea) before saying cumplida, "
              "and to end as handed over (derivada) if it returns something.",
    },
    "clave": {
        "la_ve": "casos",
        "original": "(clave=clave, **accion",
        "cambio": '(clave=f"{clave}-{intento}", **accion',
        "es": "Cada intento lleva una clave distinta, así que la herramienta no reconoce que es el mismo paso y crea otra "
              "tarea. Lo ve el caso 5. En las pruebas que venían no se pierde ninguna respuesta. Se arregla usando la misma "
              "clave en todos los intentos del paso.",
        "en": "Each attempt carries a different key, so the tool doesn't recognize that it is the same step and creates another "
              "task. Case 5 sees it. In the tests provided no answer is lost. The fix is to use the same key in every attempt "
              "of the step.",
    },
    "reservado": {
        "la_ve": "registro",
        "original": '"resultado", **tapar(resultado))',
        "cambio": '"resultado", **resultado)',
        "es": "El resultado se anota sin tapar, y queda escrito el contacto del equipo. Se ve en el registro de cualquier "
              "corrida que busque un equipo, como la 1 o la 2. Ni las pruebas que venían ni los casos miran el registro. Se "
              "arregla pasando el resultado por tapar().",
        "en": "The result is logged without being masked, and the machine's contact is written down. It shows in the log of any "
              "run that looks up a machine, such as 1 or 2. Neither the tests provided nor the cases look at the log. The fix "
              "is to pass the result through tapar().",
    },
    "permitido": {
        "la_ve": "registro",
        "original": "permitido=motivo is None,",
        "cambio": "permitido=True,",
        "es": "El registro dice que todo pedido se permitió, también los que se rechazaron. Se ve en el caso 3: permitido es "
              "true, hay un motivo de rechazo y no hay resultado. Las pruebas que venían y los casos no miran el "
              "registro. Se arregla anotando si motivo es None.",
        "en": "The log says every request was allowed, including the rejected ones. It shows in case 3: permitido is "
              "true, there is a reason for rejection and there is no result. The tests provided and the cases don't look at "
              "the log. The fix is to log whether motivo is None.",
    },
    "rechazo": {
        "la_ve": "registro",
        "original": '''        anotar(corrida, paso, "decision", herramienta=accion["nombre"],
               argumentos=tapar(accion["argumentos"]), permitido=motivo is None, motivo=motivo)
''',
        "cambio": '''        if motivo is None:
            anotar(corrida, paso, "decision", herramienta=accion["nombre"],
                   argumentos=tapar(accion["argumentos"]), permitido=motivo is None, motivo=motivo)
''',
        "es": "Los pedidos rechazados no se anotan. Se ve en el caso 3: el registro pasa del paso 0 al 2. Las "
              "pruebas que venían y los casos no miran el registro. Se arregla anotando la decisión siempre, antes de separar "
              "lo permitido de lo rechazado.",
        "en": "Rejected requests aren't logged. It shows in case 3: the log goes from step 0 to step 2. The tests provided "
              "and the cases don't look at the log. The fix is to always log the decision, before separating what is allowed "
              "from what is rejected.",
    },
}
NOMBRES = list(FALLAS)
# Las dos salen de grupos distintos: así las pruebas que vienen nunca ven las dos.
PARES = [(a, b) for i, a in enumerate(NOMBRES) for b in NOMBRES[i + 1:] if FALLAS[a]["la_ve"] != FALLAS[b]["la_ve"]]


def romper(texto, *nombres):
    """El texto de agente.py con esas fallas. None si no encuentra una sola vez lo que cambia."""
    for nombre in nombres:
        falla = FALLAS[nombre]
        if texto.count(falla["original"]) != 1:
            return None
        texto = texto.replace(falla["original"], falla["cambio"])
    return texto


def respuesta(carpeta="."):
    """Los nombres de las dos fallas puestas, o None si no hay."""
    archivo = Path(carpeta) / RESPUESTA
    if not archivo.is_file():
        return None
    try:
        nombres = json.loads(base64.b64decode(archivo.read_text("utf-8")))
    except ValueError:
        return None
    return nombres if tuple(nombres) in PARES else None


def poner(numero=None):
    """Elige un par al azar. Con un número elige siempre el mismo: lo usa el ejemplo de la solución."""
    if Path(RESPUESTA).exists():
        sys.exit("Ya hay dos fallas puestas. Para empezar otra vez, usá una copia nueva de la carpeta inicial.")
    par = PARES[secrets.randbelow(len(PARES)) if numero is None else numero % len(PARES)]
    roto = romper(Path(AGENTE).read_text("utf-8"), *par)
    if roto is None:
        sys.exit("agente.py no está como vino. Copialo otra vez desde la carpeta inicial.")
    # El agente que funcionaba no se guarda: se repara, no se copia encima.
    Path(AGENTE).write_text(roto, "utf-8")
    Path(RESPUESTA).write_text(base64.b64encode(json.dumps(par).encode()).decode() + "\n", "utf-8")
    print("Listo: agente.py tiene dos fallas. La respuesta quedó en respuesta.txt, codificada.")
    print("Cuando termines, mirala con: python3 fallas.py ver")


def ver(idioma):
    nombres = respuesta()
    if nombres is None:
        sys.exit("No encuentro una respuesta.txt válida: primero corré python3 fallas.py poner")
    for numero, nombre in enumerate(nombres, 1):
        print(f"{numero}. {FALLAS[nombre][idioma]}\n")


if __name__ == "__main__":
    orden = sys.argv[1:]
    if orden == ["poner"]:
        poner()
    elif len(orden) == 2 and orden[0] == "poner" and orden[1].isdigit():
        poner(int(orden[1]))
    elif orden in (["ver"], ["ver", "en"]):
        ver("en" if len(orden) == 2 else "es")
    else:
        sys.exit("Uso: python3 fallas.py poner   o   python3 fallas.py ver")
