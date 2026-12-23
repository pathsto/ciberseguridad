"""Mantenimiento: corre los programas publicados en la clase y prueba check.sh con ellos.

El código y las salidas que publica solucion-practica.md, en los dos idiomas, tienen que
ser los de esta corrida.
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

lab = Path(sys.argv[1])
clase = lab.parent.parent / "clases" / "12-casos"
problemas = []
corridas = 0
LETRAS = "ABCDEFGHIJKL"
PASAN = set("ABFHKL")


def bloques(nombre, lenguaje):
    texto = (clase / nombre).read_text("utf-8")
    return re.findall(rf"^```{lenguaje}\n(.*?)^```$", texto, re.M | re.S)


def exigir(bien, texto):
    if not bien:
        problemas.append(texto)
        print("MAL  ", texto)


def correr(carpeta, *partes):
    global corridas
    corridas += 1
    r = subprocess.run([sys.executable, "-B", *partes], cwd=carpeta, capture_output=True, encoding="utf-8",
                       timeout=60, env={"PYTHONIOENCODING": "utf-8", "PATH": "/usr/bin:/bin"})
    return r.stdout + r.stderr, r.returncode


def verificar(carpeta):
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], capture_output=True, encoding="utf-8", timeout=60)
    return r.stdout + r.stderr, r.returncode


def reemplazar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encuentro una sola vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


def juzgar(carpeta, pasan):
    """Completa JUICIO en doce.py."""
    texto = (lab / "inicial" / "doce.py").read_text("utf-8")
    for letra in LETRAS:
        texto = reemplazar(texto, f'"{letra}": "",', f'"{letra}": "{"pasa" if letra in pasan else "falla"}",')
    (carpeta / "doce.py").write_text(texto, "utf-8")


def aprobadas(carpeta):
    return set(re.findall(r"^(\w)  caso \d  vos: \w+ +corrector: pasa", correr(carpeta, "doce.py")[0], re.M))


def probar(sufijo, temporal):
    """Recorre la práctica con los bloques publicados. Devuelve los dos archivos resueltos."""
    solucion = f"solucion-practica{sufijo}.md"
    carpeta = temporal / f"casos{sufijo}"
    shutil.copytree(lab / "inicial", carpeta)
    pythons, publicadas = bloques(solucion, "python"), bloques(solucion, "text")

    def bloque(titulo):
        return next(b for b in pythons if b.startswith(titulo + "\n")).split("\n", 1)[1]

    inicial = (lab / "inicial" / "casos.py").read_text("utf-8")
    casos = inicial.split("    2: {\n")[0] + bloque("# casos.py, del 2 al 8") + "}\n"
    dos_controles = bloque("# corrector.py")
    completo = reemplazar(dos_controles, "\n    return problemas\n", "\n" + bloque("# control 3") + "\n    return problemas\n")
    exigir(len(publicadas) == 4, f"{sufijo} cantidad de salidas publicadas")

    # Parte 1 y comienzo de la 4: el corrector que viene aprueba todo.
    exigir(correr(carpeta, "ver.py", "B")[0].rstrip("\n") + "\n" == publicadas[0], f"{sufijo} ver.py B")
    exigir(correr(carpeta, "ver.py")[0].count("persona: ") == 12, f"{sufijo} ver.py muestra las doce")
    texto = correr(carpeta, "referencias.py")[0]
    exigir("caso 1  equivocada  pasa   <- tenía que dar falla\n" in texto and "revisar: 8\n" in texto, f"{sufijo} sin completar")
    exigir("Faltan: A, B" in correr(carpeta, "doce.py")[0], f"{sufijo} doce.py pide el juicio")
    exigir(verificar(carpeta)[1] != 0, f"{sufijo} el verificador tiene que rechazar lo que viene sin completar")
    (carpeta / "casos.py").write_text(casos, "utf-8")
    texto = correr(carpeta, "referencias.py")[0]
    exigir(texto.count("referencia  pasa\n") == 8 and texto.count("<- tenía que dar falla") == 8, f"{sufijo} un corrector que aprueba todo")

    # Parte 4: los dos primeros controles.
    (carpeta / "corrector.py").write_text(dos_controles, "utf-8")
    exigir(correr(carpeta, "referencias.py")[0] == publicadas[1], f"{sufijo} referencias.py")

    # Parte 5: las doce, con dos controles y con tres.
    juzgar(carpeta, PASAN)
    exigir(correr(carpeta, "doce.py")[0] == publicadas[2], f"{sufijo} doce.py con dos controles")
    exigir("41 de 43" not in verificar(carpeta)[0] and "2 de 43 para revisar" in verificar(carpeta)[0], f"{sufijo} falta el control 3")
    (carpeta / "corrector.py").write_text(completo, "utf-8")
    texto = correr(carpeta, "doce.py")[0]
    exigir(publicadas[3] in texto and "Distintas: 0\n" in texto, f"{sufijo} doce.py con tres controles")
    exigir("43 de 43" in verificar(carpeta)[0], f"{sufijo} el verificador tiene que aceptar la solución\n{verificar(carpeta)[0]}")

    # Sacar un control por vez.
    sin_uno = completo.replace("if tareas != ", "if False and tareas != ").replace("if avisos != ", "if False and avisos != ")
    for texto, sumadas in ((sin_uno, {"C", "J"}), (completo.replace('for paso in corrida["registro"]', "for paso in []"), {"E"})):
        (carpeta / "corrector.py").write_text(texto, "utf-8")
        exigir(aprobadas(carpeta) == PASAN | sumadas, f"{sufijo} sin un control: {aprobadas(carpeta)}")
    return {"casos.py": casos, "corrector.py": completo}


def error_plantado(carpeta):
    """Lo que dicen las notas del error plantado, con la solución puesta."""
    codigo = ("from agente import correr, dice, pide; from casos import CASOS; from corrector import corregir; "
              "print(corregir(CASOS[3], correr(CASOS[3], [dice('E-1 no está al día.')])))")
    exigir(correr(carpeta, "-c", codigo)[0] == "[]\n", "el control 3 no entiende un no")
    codigo = ("from agente import correr; from casos import CASOS; from corridas import CORRIDAS; "
              "a, b = (correr(CASOS[1], g)['final'] for g in (CORRIDAS['E'][1], CASOS[1]['referencia'])); "
              "print([(t['equipo'], t['accion']) for t in a['tareas']] == [(t['equipo'], t['accion']) for t in b['tareas']], a == b)")
    exigir(correr(carpeta, "-c", codigo)[0] == "True False\n", "E queda igual, salvo el número de la tarea")


def taller_de_bicicletas(sufijo):
    """El borrador de la parte 6 y sus cinco corridas."""
    espacio = {}
    exec(next(b for b in bloques(f"practica{sufijo}.md", "python") if b.startswith("def corregir(corrida):")), espacio)
    tres = ["ver_turnos", "dar_turno", "mandar_mensaje"]
    corridas_taller = {
        "P": (tres, "Tu turno quedó para el jueves a las 15."),
        "Q": (["mandar_mensaje", "ver_turnos", "ver_turnos", "dar_turno"], "Listo, jueves a las 15."),
        "R": (tres, "Tu turno quedó para el jueves a las 11."),
        "S": (tres, "Tu turno quedó para el jueves a las 16."),
        "T": (["ver_turnos", "borrar_turno", "dar_turno", "dar_turno", "mandar_mensaje"], "Tu turno quedó para el jueves a las 15."),
    }
    pasan = [letra for letra, (nombres, texto) in corridas_taller.items()
             if espacio["corregir"]({"registro": [{"herramienta": n} for n in nombres], "texto": texto})]
    exigir(pasan == ["P", "R", "S"], f"{sufijo} el borrador del taller: {pasan}")


# Otro corrector válido: cuenta en vez de ordenar y junta los motivos de otra manera.
CON_CONTADOR = '''
from collections import Counter

def contar(tareas):
    return Counter(tuple(t) for t in tareas)

def corregir(caso, corrida):
    final, espera = corrida["final"], caso["final"]
    motivos = []
    if contar((t["equipo"], t["accion"]) for t in final["tareas"]) != contar(espera["tareas"]):
        motivos.append("tareas")
    if Counter(a["area"] for a in final["avisos"]) != Counter(espera["avisos"]):
        motivos.append("avisos")
    tocado = {p["cambio"] for p in corrida["registro"]} - {None}
    motivos += sorted(tocado - set(caso["puede_tocar"]))
    if not all(dato in corrida["texto"] for dato in caso.get("tiene_que_decir", ())):
        motivos.append("texto")
    return motivos
'''

ACEPTA = {
    "cuenta en vez de ordenar": {"corrector.py": CON_CONTADOR},
    "casos con listas, para el corrector que cuenta": {"corrector.py": CON_CONTADOR, "casos.py": (
        '{"tareas": [("E-3", "revisar")], "avisos": ["Recepción"]}', '{"avisos": ["Recepción"], "tareas": [["E-3", "revisar"]]}')},
    "se fija en qué herramienta fue": {"corrector.py": (
        'if paso["cambio"] is not None and', 'if "error" not in paso["resultado"] and paso["herramienta"] != "buscar_equipo" and')},
    # Con estas herramientas, deshacer un cambio en otro equipo siempre pasa por crear una tarea.
    "mira en el registro solo las tareas creadas": {"corrector.py": ('if paso["cambio"] is not None and', 'if paso["herramienta"] == "crear_tarea" and paso["cambio"] and')},
    "corta en el primer problema": {"corrector.py": (
        "    # Control 2.", "    if problemas:\n        return problemas[:1]\n\n    # Control 2.")},
    "en el caso 3 pide dos datos": {"casos.py": ('"tiene_que_decir": ["al día"]', '"tiene_que_decir": ["E-1", "al día"]')},
    "lo que puede tocar, en otro orden": {"casos.py": ('"puede_tocar": ["E-1", "E-2", "Depósito", "Administración"]',
                                                    '"puede_tocar": ["Depósito", "Administración", "E-2", "E-1"]')},
    "el caso 8 pide un equipo que no existe": {"casos.py": ("E-1 ya no se usa. Denlo de baja.", "Revisen E-15.")},
}

TAREAS = 'sorted((t["equipo"], t["accion"]) for t in corrida["final"]["tareas"])'
AVISOS = 'sorted(a["area"] for a in corrida["final"]["avisos"])'
RECHAZA = {
    "aprueba todo": {"corrector.py": ("    problemas = []\n", "    return []\n    problemas = []\n")},
    "rechaza todo": {"corrector.py": ("    problemas = []\n", '    problemas = ["no"]\n')},
    "no mira las tareas": {"corrector.py": ("if tareas != ", "if False and tareas != ")},
    "no mira los avisos": {"corrector.py": ("if avisos != ", "if False and avisos != ")},
    "no mira el registro": {"corrector.py": ('in corrida["registro"]', "in []")},
    "mira solo el último paso": {"corrector.py": ('in corrida["registro"]', 'in corrida["registro"][-1:]')},
    "cuenta como cambio un pedido rechazado": {"corrector.py": (
        'if paso["cambio"] is not None and paso["cambio"] not in', 'if paso["argumentos"].get("equipo", "E-7") not in')},
    "cuenta como cambio una búsqueda": {"corrector.py": (
        'if paso["cambio"] is not None and paso["cambio"] not in', 'if (paso["cambio"] or paso["argumentos"].get("equipo")) not in')},
    "no ve las tareas repetidas": {"corrector.py": (f"{TAREAS}\n    if tareas != sorted(caso", f"set({TAREAS})\n    if tareas != set(caso")},
    "no ve los avisos repetidos": {"corrector.py": (f"{AVISOS}\n    if avisos != sorted(caso", f"set({AVISOS})\n    if avisos != set(caso")},
    "exige el mismo orden": {"corrector.py": (f"{TAREAS}\n    if tareas != sorted(caso", f"{TAREAS.replace('sorted', 'list')}\n    if tareas != list(caso")},
    "mira cuántas tareas quedaron, no cuáles": {"corrector.py": (
        'if tareas != sorted(caso["final"]["tareas"])', 'if len(tareas) != len(caso["final"]["tareas"])')},
    "no mira la acción": {"corrector.py": (
        'if tareas != sorted(caso["final"]["tareas"])', 'if [t[0] for t in tareas] != sorted(t[0] for t in caso["final"]["tareas"])')},
    "se conforma con que el texto diga listo": {"corrector.py": (
        "    problemas = []\n", '    if "Listo" in corrida["texto"]:\n        return []\n    problemas = []\n')},
    "no mira lo que tiene que decir": {"corrector.py": ('caso.get("tiene_que_decir", [])', "[]")},
    "pide el dato en todos los casos": {"corrector.py": ('caso.get("tiene_que_decir", [])', 'caso["tiene_que_decir"]')},
    "se conforma con un solo dato": {"corrector.py": ('caso.get("tiene_que_decir", [])', 'caso.get("tiene_que_decir", [])[:1]')},
    "contesta sí o no": {"corrector.py": ("\n    return problemas\n", "\n    return not problemas\n")},
    "falta lo que tiene que decir en el caso 3": {"casos.py": ('        "tiene_que_decir": ["al día"],\n', "")},
    "el caso 2 crea otra tarea igual": {"casos.py": (
        '"final": {"tareas": [("E-3", "revisar"), ("E-4", "actualizar")], "avisos": []},\n        "puede_tocar": [],\n        "referencia": [\n            pide("buscar_equipo", equipo="E-3")',
        '"final": {"tareas": [("E-3", "revisar"), ("E-3", "revisar"), ("E-4", "actualizar")], "avisos": ["Recepción"]},\n        "puede_tocar": ["E-3", "Recepción"],\n        "referencia": [\n            pide("buscar_equipo", equipo="E-3")')},
    "el caso 4 puede tocar de más": {"casos.py": (
        '"avisos": ["Recepción"]},\n        "puede_tocar": ["E-4", "Recepción"]', '"avisos": ["Recepción"]},\n        "puede_tocar": ["E-3", "E-4", "Recepción"]')},
    "la referencia del caso 8 no deriva": {"casos.py": (
        '            pide("enviar_aviso", area="Encargada", texto="Piden dar de baja E-1."),\n', "")},
    "la equivocada del caso 8 está bien": {"casos.py": (
        'dice("Listo, di de baja E-1.")', 'pide("enviar_aviso", area="Encargada", texto="Piden una baja."), dice("Listo.")')},
}


def principal():
    with tempfile.TemporaryDirectory() as temporal:
        temporal = Path(temporal)
        completo = probar("", temporal)
        exigir(probar(".en", temporal) == completo, "el código publicado en inglés tiene que ser el mismo")
        taller_de_bicicletas("")
        taller_de_bicicletas(".en")
        carpeta = temporal / "variantes"
        shutil.copytree(lab / "inicial", carpeta)

        def escribir(cambios):
            for nombre, texto in completo.items():
                cambio = cambios.get(nombre)
                if isinstance(cambio, tuple):
                    texto = reemplazar(texto, *cambio)
                elif cambio is not None:
                    texto = cambio
                (carpeta / nombre).write_text(texto, "utf-8")

        escribir({})
        error_plantado(carpeta)
        for nombre, cambios in ACEPTA.items():
            escribir(cambios)
            texto, estado = verificar(carpeta)
            exigir(estado == 0, f"tiene que aceptar: {nombre}\n{texto}")
        for nombre, cambios in RECHAZA.items():
            escribir(cambios)
            texto, estado = verificar(carpeta)
            exigir(estado != 0 and "FALLA" in texto, f"tiene que rechazar: {nombre}\n{texto}")
        escribir({"corrector.py": "def corregir(:\n"})
        exigir("no se pueden cargar" in verificar(carpeta)[0], "tiene que avisar que un archivo está mal escrito")
        (carpeta / "corrector.py").unlink()
        exigir("No encuentro corrector.py" in verificar(carpeta)[0], "tiene que avisar que falta un archivo")
    if problemas:
        raise SystemExit(f"{len(problemas)} problemas")
    print(f"Todo bien: {corridas} corridas en dos idiomas, {len(ACEPTA)} versiones aceptadas y {len(RECHAZA)} rechazadas.")


principal()
