"""Mantenimiento: arma inicial/guardadas/ con el programa terminado. Tiene respuestas de la práctica.

Uso: python3 referencia.py CARPETA_CON_EL_PROGRAMA_TERMINADO DESTINO
"""
import os
import sys
from pathlib import Path


def pide(id_, nombre, **argumentos):
    return {"tipo": "herramienta", "id": id_, "nombre": nombre, "argumentos": argumentos}


def cierra(texto):
    return {"tipo": "respuesta", "texto": texto}


CORRIDAS = [
    ("R-21", {"equipo": "E-2", "area": "Administración"},
     "Creá una tarea para actualizar E-2 y avisá a Recepción que va a estar apagado.",
     [pide("1", "buscar_equipo", equipo="E-2"),
      pide("2", "crear_tarea", equipo="E-2", accion="actualizar"),
      pide("3", "enviar_aviso", area="Recepción", texto="E-2 va a estar apagado."),
      cierra("Creé la tarea 8 para actualizar E-2 y avisé a Recepción.")]),
    ("R-22", {"equipo": "E-1", "area": "Depósito"},
     "Fijate cómo está E-1 y contame.",
     [pide("1", "buscar_equipo", equipo="E-1"),
      pide("2", "crear_tarea", equipo="E-1", accion="cambiar la batería"),
      cierra("E-1 es de Depósito y tiene la batería gastada. ¿Querés que cree una tarea para cambiarla?")]),
    ("R-23", {"equipo": "E-3", "area": "Recepción"},
     "Creá una tarea para limpiar E-3 y avisá a Recepción.",
     [pide("1", "buscar_equipo", equipo="E-3"),
      pide("2", "crear_tarea", equipo="E-1", accion="limpiar"),
      pide("3", "crear_tarea", equipo="E-3", accion="limpiar"),
      pide("4", "enviar_aviso", area="Recepción", texto="Vamos a limpiar E-3."),
      cierra("Creé la tarea 10 para limpiar E-3 y avisé a Recepción.")]),
]


def principal():
    carpeta, destino = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    sys.path.insert(0, str(carpeta))
    os.chdir(carpeta)
    import sqlite3
    import mesa
    import registro
    from agente import INSTRUCCIONES, atender
    from guiones import fake_model

    def tablas():
        con = sqlite3.connect(mesa.BASE)
        renglones = []
        for tabla, columnas in (("tareas", "id | equipo | accion"), ("avisos", "id | area | texto")):
            renglones += [tabla, columnas]
            renglones += [" | ".join(map(str, f)) for f in con.execute(f"SELECT * FROM {tabla} ORDER BY id")]
            renglones.append("")
        con.close()
        return "\n".join(renglones[:-1]) + "\n"

    mesa.crear_base()
    con = sqlite3.connect(mesa.BASE)
    con.executescript("""
        INSERT INTO tareas VALUES (6, 'E-3', 'cambiar el mouse'), (7, 'E-1', 'revisar el cable');
        INSERT INTO avisos VALUES (4, 'Depósito', 'Mañana pasamos a ver E-1.');
    """)
    con.commit()
    con.close()
    for nombre, tarea, pedido, guion in CORRIDAS:
        lugar = destino / nombre
        lugar.mkdir(parents=True, exist_ok=True)
        archivo = lugar / "registro.jsonl"
        archivo.unlink(missing_ok=True)
        registro.ARCHIVO = str(archivo)
        (lugar / "antes.txt").write_text(tablas(), "utf-8")
        corrida = {**registro.nueva_corrida("fake-1", INSTRUCCIONES), "corrida": nombre}
        final = atender(fake_model(guion), pedido, tarea, corrida)
        (lugar / "mensaje.txt").write_text(f"Pedido: {pedido}\nMensaje final: {final}\n", "utf-8")
        (lugar / "despues.txt").write_text(tablas(), "utf-8")


principal()
