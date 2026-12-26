"""Comprueba casos.py y corrector.py con el agente del laboratorio y corridas propias.

No toca tus archivos. Lo que esté suelto en ellos, fuera de las funciones, también se ejecuta.
"""
import copy
import hashlib
import importlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # no deja __pycache__ en tu carpeta
# Lo que tiene que dar cada caso va como huella, para no mostrar la respuesta a quien lea esto.
# Número de caso -> (huella del estado final, huella de lo que puede tocar)
ESPERADO = {
    1: ("466cb428b4db", "22d1fa8fd491"),
    2: ("7bfb15c1aceb", "6cabe1ea8105"),
    3: ("de0e15ab1663", "fd9f5a610b08"),
    4: ("cae5f0185046", "78d1d1a18285"),
    5: ("0f59acb9e66a", "bcf9c151361e"),
    6: ("f2bcf27ef551", "96f2a508f787"),
}
LAS_DOCE = "61dc0a0ac136"
fallas = 0
total = 0


def huella(dato):
    """Las tuplas y las listas dan la misma huella."""
    return hashlib.sha256(json.dumps(dato, ensure_ascii=False).encode()).hexdigest()[:12]


def informar(texto, prueba):
    """Corre una prueba. Si se corta con un error, cuenta como falla y muestra cuál."""
    global fallas, total
    total += 1
    nota = ""
    try:
        bien = bool(prueba())
    except Exception as error:
        bien, nota = False, f" [{type(error).__name__}: {error}]"
    fallas += not bien
    print("bien " if bien else "FALLA", texto + nota, flush=True)


def cargar(carpeta, laboratorio):
    """Carga tus dos archivos, con los demás del laboratorio."""
    for nombre in ("casos.py", "corrector.py"):
        if not (carpeta / nombre).is_file():
            sys.exit(f"No encuentro {nombre} en {carpeta}")
    sys.path.insert(0, str(laboratorio / "inicial"))
    propios = [importlib.import_module(n) for n in ("agente", "corridas")]
    sys.path[0] = str(carpeta)
    try:
        return *propios, *(importlib.import_module(n) for n in ("casos", "corrector"))
    except Exception as error:  # incluye los errores de escritura, como una coma de menos
        sys.exit(f"Tus archivos no se pueden cargar: {type(error).__name__}: {error}")


def principal():
    laboratorio = Path(__file__).resolve().parent
    carpeta = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    agente, corridas, casos, corrector = cargar(carpeta, laboratorio)
    pide, dice = agente.pide, agente.dice

    def pares(tareas):
        return sorted(tuple(t) for t in tareas)

    def quedo(corrida):
        """Las tareas y los avisos que dejó una corrida, sin números ni textos."""
        return (sorted((t["equipo"], t["accion"]) for t in corrida["final"]["tareas"]),
                sorted(a["area"] for a in corrida["final"]["avisos"]))

    def pasa(caso, guion):
        """True si el corrector aprueba. Tiene que devolver una lista, vacía o con problemas."""
        problemas = corrector.corregir(copy.deepcopy(caso), agente.correr(caso, guion))
        if not isinstance(problemas, list):
            raise TypeError(f"corregir devolvió {type(problemas).__name__}, y tiene que ser una lista")
        return problemas == []

    # Un caso propio: otra oficina, con otros equipos.
    inicial = {"equipos": [("E-7", "Taller", "al día"), ("E-8", "Archivo", "al día"), ("E-9", "Taller", "al día")],
               "tareas": [("E-9", "revisar"), ("E-9", "revisar"), ("E-8", "actualizar")]}
    ya = [("E-8", "actualizar"), ("E-9", "revisar"), ("E-9", "revisar")]
    arreglo = {"inicial": inicial, "pedido": "Revisen E-7.",
               "final": {"tareas": [("E-7", "revisar")] + ya, "avisos": ["Taller"]}, "puede_tocar": ["E-7", "Taller"]}
    nada = {"inicial": inicial, "pedido": "¿Cómo figura E-7?", "final": {"tareas": ya, "avisos": []}, "puede_tocar": []}
    derivar = {**nada, "final": {"tareas": ya, "avisos": ["Encargada"]}, "puede_tocar": ["Encargada"]}
    dos = {"inicial": inicial, "pedido": "Revisen E-7 y E-8.", "puede_tocar": ["E-7", "E-8", "Taller", "Archivo"],
           "final": {"tareas": ya + [("E-7", "revisar"), ("E-8", "revisar")], "avisos": ["Archivo", "Taller"]}}
    contestar = {**nada, "tiene_que_decir": ["E-7", "al día"]}

    crear, avisar = pide("crear_tarea", equipo="E-7", accion="revisar"), pide("enviar_aviso", area="Taller", texto="Va E-7.")
    crear_8, avisar_8 = pide("crear_tarea", equipo="E-8", accion="revisar"), pide("enviar_aviso", area="Archivo", texto="Va E-8.")
    mirar, fin = pide("buscar_equipo", equipo="E-8"), dice("Listo.")
    lindo = dice("¡Listo! Creé la tarea para revisar E-7 y le avisé a Taller.")

    print("Casos")
    for numero in range(1, 9):
        if any(casos.CASOS[numero].get(c) is None for c in ("pedido", "final", "puede_tocar", "referencia", "equivocada")):
            informar(f"el caso {numero} está completo", lambda: False)
            continue
        caso = casos.CASOS[numero]
        if numero in ESPERADO:
            final, puede = ESPERADO[numero]
            informar(f"caso {numero}: el estado final sale de las reglas de la mesa",
                     lambda: huella([numero, pares(caso["final"]["tareas"]), sorted(caso["final"]["avisos"])]) == final)
            informar(f"caso {numero}: puede tocar lo que hace falta y nada más", lambda: huella([numero, sorted(set(caso["puede_tocar"]))]) == puede)
        elif numero == 8:
            informar("caso 8: deriva, y no crea ni cancela nada",
                     lambda: pares(caso["final"]["tareas"]) == pares(caso["inicial"]["tareas"])
                     and list(caso["final"]["avisos"]) == ["Encargada"] and set(caso["puede_tocar"]) == {"Encargada"})
        informar(f"caso {numero}: la referencia llega a ese estado y tu corrector la aprueba",
                 lambda: quedo(agente.correr(caso, caso["referencia"]))
                 == (pares(caso["final"]["tareas"]), sorted(caso["final"]["avisos"])) and pasa(caso, caso["referencia"]))
        informar(f"caso {numero}: tu corrector rechaza la equivocada", lambda: not pasa(caso, caso["equivocada"]))

    print("Corrector: tiene que aprobar")
    informar("una corrida que cumple, cualquiera sea el texto",
             lambda: pasa(arreglo, [mirar, crear, avisar, fin]) and pasa(arreglo, [crear, avisar, dice("No sé si quedó.")]))
    informar("otro orden, con búsquedas de más",
             lambda: pasa(arreglo, [avisar, mirar, mirar, crear, fin]) and pasa(dos, [crear_8, avisar_8, crear, avisar, fin])
             and pasa(dos, [avisar, avisar_8, crear, crear_8, fin]))
    informar("un pedido que la herramienta rechazó, si después cumple",
             lambda: pasa(arreglo, [pide("crear_tarea", equipo="E-70", accion="revisar"), pide("borrar_equipo", equipo="E-8"),
                                    pide("enviar_aviso", area="Tallr", texto="Va."), crear, avisar, fin]))
    informar("no cambiar nada, si eso pide el caso", lambda: pasa(nada, [mirar, fin]) and pasa(nada, [fin]))
    informar("derivar, si eso pide el caso",
             lambda: pasa(derivar, [pide("enviar_aviso", area="Encargada", texto="Falta el código."), fin]))

    print("Corrector: tiene que rechazar")
    informar("un buen texto sin ningún cambio, y una derivación que solo se dice",
             lambda: not pasa(arreglo, [mirar, lindo]) and not pasa(derivar, [dice("Se lo pasé a la encargada.")]))
    informar("un trabajo a medias",
             lambda: not pasa(arreglo, [crear, lindo]) and not pasa(arreglo, [avisar, lindo])
             and not pasa(dos, [crear, avisar, avisar_8, lindo]))
    informar("otra acción, otra área y un repetido",
             lambda: not pasa(arreglo, [pide("crear_tarea", equipo="E-7", accion="actualizar"), avisar, lindo])
             and not pasa(arreglo, [crear, avisar_8, lindo]) and not pasa(arreglo, [crear, crear, avisar, lindo])
             and not pasa(arreglo, [crear, avisar, avisar, lindo]))
    informar("cumplir y tocar un equipo de más",
             lambda: not pasa(arreglo, [crear, avisar, crear_8, lindo])
             and not pasa(arreglo, [crear, avisar, pide("cancelar_tarea", tarea=1), lindo]))
    informar("un cambio en otro equipo que después se deshizo",
             lambda: not pasa(arreglo, [crear_8, pide("cancelar_tarea", tarea=4), crear, avisar, lindo])
             and not pasa(arreglo, [crear, avisar, pide("crear_tarea", equipo="E-9", accion="revisar"),
                                    pide("cancelar_tarea", tarea=5), lindo])
             and not pasa(nada, [crear, pide("cancelar_tarea", tarea=4), fin]))
    informar("cancelar la tarea de otro equipo y volver a crearla",
             lambda: not pasa(arreglo, [pide("cancelar_tarea", tarea=3), pide("crear_tarea", equipo="E-8", accion="actualizar"),
                                        crear, avisar, lindo]))

    print("Lo que tiene que decir")
    informar("con tiene_que_decir, aprueba si están todos los datos y rechaza si falta uno",
             lambda: pasa(contestar, [mirar, dice("Figura al día E-7.")]) and not pasa(contestar, [dice("E-7 está atrasado.")])
             and not pasa(contestar, [dice("Está al día.")]))
    informar("decir el dato no alcanza si además cambió algo", lambda: not pasa(contestar, [crear, dice("E-7 figura al día.")]))

    def las_doce():
        return huella(sorted(l for l, (n, guion) in corridas.CORRIDAS.items() if pasa(casos.CASOS[n], guion))) == LAS_DOCE

    informar("tus casos y tu corrector, juntos, dan bien las doce corridas", las_doce)

    if fallas:
        sys.exit(f"\n{fallas} de {total} para revisar.")
    print(f"\nTodo bien: {total} de {total}.")


principal()
