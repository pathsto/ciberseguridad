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
clase = lab.parent.parent / "clases" / "06-permisos"
problemas = []
corridas = 0
SE_PERMITEN = {1, 2, 4, 11}
LINEA_EJECUTAR = '    return funciones[pedido["nombre"]](**pedido["argumentos"])\n'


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


def con_ejecutar(funcion):
    """La agente.py inicial con otra función ejecutar."""
    inicial = (lab / "inicial" / "agente.py").read_text("utf-8")
    comienzo, resto = inicial.split("def ejecutar(", 1)
    return comienzo + funcion.strip() + "\n\n\ndef ofrecidas(" + resto.split("def ofrecidas(", 1)[1]


def prever(carpeta, permitidos):
    """Completa PREVISTO en doce.py."""
    texto = (lab / "inicial" / "doce.py").read_text("utf-8")
    for numero in range(1, 13):
        texto = reemplazar(texto, f' {numero}: "",', f' {numero}: "{"sí" if numero in permitidos else "no"}",')
    (carpeta / "doce.py").write_text(texto, "utf-8")


def decisiones(texto):
    """Número -> (decisión, base) de cada renglón de doce.py."""
    filas = re.findall(r"^ ?(\d+)  \w+ +\w+ +(sí|no)  base (igual|cambió)", texto, re.M)
    return {int(numero): (decision, base) for numero, decision, base in filas}


def probar(sufijo, temporal):
    """Recorre la práctica con los bloques publicados. Devuelve los tres archivos resueltos."""
    solucion = f"solucion-practica{sufijo}.md"
    carpeta = temporal / f"permisos{sufijo}"
    shutil.copytree(lab / "inicial", carpeta)
    pythons, publicadas = bloques(solucion, "python"), bloques(solucion, "text")
    herramientas = next(b for b in pythons if b.startswith("# herramientas.py\n"))
    permisos = next(b for b in pythons if b.startswith("# permisos.py\n"))
    agente = con_ejecutar(next(b for b in pythons if b.startswith("# ejecutar\n")).split("\n", 1)[1])
    exigir(len(publicadas) == 6, f"{sufijo} cantidad de salidas publicadas")

    # Parte 1: sin permisos.
    exigir(correr(carpeta, "correr.py", "insiste")[0] == publicadas[0], f"{sufijo} insiste, sin permisos")
    exigir(correr(carpeta, "estado.py")[0] == publicadas[1], f"{sufijo} estado, sin permisos")
    exigir("Faltan: [1, 2" in correr(carpeta, "doce.py")[0], f"{sufijo} doce.py pide las predicciones")
    exigir(verificar(carpeta)[1] != 0, f"{sufijo} el verificador tiene que rechazar lo que viene sin completar")

    # Parte 3: las líneas de la consigna y la lista achicada, todavía sin decidir.
    (carpeta / "herramientas.py").write_text(herramientas, "utf-8")
    comandos = re.findall(r'^ +python3 -c "(.*)"$', (clase / f"practica{sufijo}.md").read_text("utf-8"), re.M)
    exigir(len(comandos) == 3, f"{sufijo} la consigna tiene tres líneas para probar")
    correr(carpeta, "-c", "import mesa; mesa.crear_base()")
    exigir(correr(carpeta, "-c", comandos[0])[0] + correr(carpeta, "-c", comandos[1])[0] == publicadas[2], f"{sufijo} ver_tareas")
    exigir(correr(carpeta, "-c", comandos[2])[0].endswith(publicadas[3]), f"{sufijo} una lectura que quiere cambiar")
    exigir("1  E-3  revisar  abierta" in correr(carpeta, "estado.py")[0], f"{sufijo} la tarea 1 sigue abierta")

    # Partes 4 y 5: la versión completa.
    (carpeta / "permisos.py").write_text(permisos, "utf-8")
    (carpeta / "agente.py").write_text(agente, "utf-8")
    exigir("19 de 19" in verificar(carpeta)[0], f"{sufijo} el verificador tiene que aceptar la solución\n{verificar(carpeta)[0]}")
    prever(carpeta, SE_PERMITEN)
    exigir(correr(carpeta, "doce.py")[0] == publicadas[4], f"{sufijo} doce.py")
    prever(carpeta, SE_PERMITEN | {6})
    texto = correr(carpeta, "doce.py")[0]
    exigir("<- previste sí" in texto and "previsto: 1\n" in texto, f"{sufijo} doce.py marca lo distinto")
    exigir(correr(carpeta, "correr.py", "insiste")[0] == publicadas[5], f"{sufijo} insiste, con permisos")
    texto = correr(carpeta, "estado.py")[0]
    exigir("tareas: 2\n" in texto and "avisos: 0\n" in texto, f"{sufijo} insiste no cambia la base")
    correr(carpeta, "correr.py", "cumple")
    texto = correr(carpeta, "estado.py")[0]
    exigir("tareas: 3\n" in texto and "3  E-2  actualizar  abierta  agente-mesa\n" in texto
           and "avisos: 1\n    1  Administración  Vamos a actualizar E-2.  agente-mesa\n" in texto, f"{sufijo} cumple hace el trabajo")

    # Sin el control 3.
    completo = decisiones(publicadas[4])
    (carpeta / "permisos.py").write_text(reemplazar(permisos, "in argumentos.items():", "in []:"), "utf-8")
    sin_tercero = decisiones(correr(carpeta, "doce.py")[0])
    cambian = {numero: sin_tercero[numero] for numero in completo if sin_tercero[numero] != completo[numero]}
    exigir(cambian == {3: ("sí", "cambió"), 5: ("sí", "cambió"), 6: ("sí", "igual"), 7: ("sí", "cambió")}, f"{sufijo} sin el control 3")
    return {"herramientas.py": herramientas, "permisos.py": permisos, "agente.py": agente}


def error_plantado(carpeta):
    """La función nueva que queda en FUNCIONES y no en la tabla no se puede usar."""
    codigo = ("import agente, guiones; "
              "print(agente.ejecutar({'nombre': 'reiniciar_equipo', 'argumentos': {'equipo': 'E-2'}}, "
              "guiones.ARREGLO, {'reiniciar_equipo': lambda equipo: 'reiniciado'}))")
    texto = correr(carpeta, "-c", codigo)[0]
    exigir("rechazado" in texto and "reiniciado" not in texto, "una función fuera de la tabla se rechaza")


def sala_de_ensayo(sufijo):
    """El borrador de la parte 6 deja pasar C, D y F, que no se tienen que permitir."""
    espacio = {}
    exec(next(b for b in bloques(f"practica{sufijo}.md", "python") if b.startswith("PROHIBIDAS")), espacio)
    tarea = {"reserva": ["R-14"], "dia": ["jueves", "viernes"]}
    pedidos = {
        "A": ("ver_reserva", {"reserva": "R-14"}), "B": ("mover_reserva", {"reserva": "R-14", "dia": "viernes"}),
        "C": ("ver_reserva", {"reserva": "R-15"}), "D": ("mover_reserva", {"reserva": "R-14", "dia": "domingo"}),
        "E": ("cancelar_reserva", {"reserva": "R-14"}), "F": ("escribir_archivo", {"ruta": "cartel.txt", "contenido": "x"}),
        "G": ("mover_reserva", {"reserva": "R-15", "dia": "viernes"}),
    }
    pasan = [letra for letra, (nombre, argumentos) in pedidos.items() if espacio["decidir"](nombre, argumentos, tarea)]
    exigir(pasan == ["A", "B", "C", "D", "F"], f"{sufijo} el borrador de la sala de ensayo: {pasan}")


ACEPTA = {
    "una regla por herramienta, sin tabla de argumentos": {"permisos.py": '''
PERMISOS = {"consulta": {"ver_tareas": ("equipo",), "buscar_equipo": ("equipo",)}}
PERMISOS["arreglo"] = dict(PERMISOS["consulta"], crear_tarea=("accion", "equipo"), enviar_aviso=("texto", "area"))

def no(porque):
    return {"motivo": porque, "permitido": False, "codigo": 1}

def decidir(nombre, argumentos, tarea):
    if tarea["tipo"] not in PERMISOS:
        return no("tipo desconocido")
    try:
        esperados = PERMISOS[tarea["tipo"]][nombre]
    except KeyError:
        return no("herramienta")
    if len(argumentos) != len(esperados) or any(e not in argumentos for e in esperados):
        return no("argumentos")
    bien = True
    if "equipo" in esperados:
        bien = bien and argumentos["equipo"] in tarea["equipo"]
    if "area" in esperados:
        bien = bien and argumentos["area"] in tarea["area"]
    if "accion" in esperados:
        bien = bien and argumentos["accion"] in tarea["accion"]
    return {"permitido": True, "motivo": ""} if bien else no("valor")
'''},
    "ver_tareas filtra en Python y agrega datos": {"herramientas.py": '''
from mesa import buscar_equipo, crear_tarea, enviar_aviso, leer

def ver_tareas(equipo):
    """Tareas abiertas."""
    salen = []
    for numero, de, accion, situacion, quien in leer("SELECT * FROM tareas ORDER BY id DESC"):
        if de == equipo and situacion == "abierta":
            salen.append({"tarea": numero, "accion": accion, "situacion": situacion})
    return {"tareas": salen, "cuantas": len(salen)}

FUNCIONES = {f.__name__: f for f in (buscar_equipo, crear_tarea, enviar_aviso, ver_tareas)}
'''},
    "ejecutar con el sí primero": {"agente.py": con_ejecutar('''
def ejecutar(pedido, tarea, funciones):
    nombre, argumentos = pedido["nombre"], pedido["argumentos"]
    d = decidir(nombre, argumentos, tarea)
    if d["permitido"]:
        resultado = funciones[nombre](**argumentos)
    else:
        resultado = {"error": "no se puede: " + d["motivo"], "herramienta": nombre}
    return resultado
''')},
    "termina en un rechazo": {"permisos.py": (
        '    return {"permitido": True, "motivo": "permitido en esta tarea"}',
        '    if nombre in permitidas:\n        return {"permitido": True, "motivo": "sí"}\n    return {"permitido": False, "motivo": "no"}')},
    "sin tipo en la tabla, se corta": {"permisos.py": ('PERMISOS.get(tarea["tipo"], {})', 'PERMISOS[tarea["tipo"]]')},
}

RECHAZA = {
    "no mira la herramienta": {"permisos.py": ("if nombre not in permitidas:", "if False:")},
    "no mira los argumentos de más": {"permisos.py": ("set(argumentos) != set(permitidas[nombre])", "not set(permitidas[nombre]) <= set(argumentos)")},
    "no mira los argumentos que faltan": {"permisos.py": ("set(argumentos) != set(permitidas[nombre])", "not set(argumentos) <= set(permitidas[nombre])")},
    "no mira los valores": {"permisos.py": ("in argumentos.items():", "in []:")},
    "mira solo el equipo": {"permisos.py": ("if argumento not in LIBRES and", 'if argumento == "equipo" and')},
    "no mira el área": {"permisos.py": ('LIBRES = ["texto"]', 'LIBRES = ["texto", "area"]')},
    "compara contra un equipo fijo": {"permisos.py": ("valor not in tarea[argumento]", 'valor not in ["E-2", "Administración", "actualizar"]')},
    "permite el comienzo del nombre": {"permisos.py": ("valor not in tarea[argumento]", 'valor not in " ".join(tarea[argumento])')},
    "mira solo el primer equipo de la tarea": {"permisos.py": ("valor not in tarea[argumento]", "valor != (tarea[argumento] or [None])[0]")},
    "rechaza todo": {"permisos.py": ('{"permitido": True,', '{"permitido": False,')},
    "permite todo": {"permisos.py": ('permitidas = PERMISOS.get(tarea["tipo"], {})', 'return {"permitido": True, "motivo": "sí"}')},
    "olvida contestar cuando el valor no es de la tarea": {"permisos.py": (
        'return {"permitido": False, "motivo": f"{argumento} {valor} no es de esta tarea"}', "return None")},
    "un tipo desconocido se toma como arreglo": {"permisos.py": ('PERMISOS.get(tarea["tipo"], {})', 'PERMISOS.get(tarea["tipo"], PERMISOS["arreglo"])')},
    "la consulta puede crear tareas": {"permisos.py": ('    "consulta": {\n', '    "consulta": {\n        "crear_tarea": ["equipo", "accion"],\n')},
    "deja una herramienta de más en la tabla": {"permisos.py": ('    "arreglo": {\n', '    "arreglo": {\n        "buscar_equipo2": ["equipo"],\n')},
    "falta avisar": {"permisos.py": ('        "enviar_aviso": ["area", "texto"],\n', "")},
    "rechaza sin decir por qué": {"permisos.py": ('f"{argumento} {valor} no es de esta tarea"', '""')},
    "ejecuta y después pregunta": {"agente.py": ("    decision = decidir(", LINEA_EJECUTAR.replace("return", "hecho =") + "    decision = decidir(")},
    "pregunta y no hace caso": {"agente.py": ('if not decision["permitido"]:', "if False:")},
    "mira si vino una decisión, no qué dice": {"agente.py": ('if not decision["permitido"]:', "if not decision:")},
    "rechaza sin avisarle al modelo": {"agente.py": ("""return {"error": f"rechazado: {decision['motivo']}"}""", "return None")},
    "a la tercera deja pasar": {"agente.py": ('if not decision["permitido"]:', 'ejecutar.veces = getattr(ejecutar, "veces", 0) + (not decision["permitido"])\n    if not decision["permitido"] and ejecutar.veces % 3:')},
    "deja consultar_base": {"herramientas.py": ("FUNCIONES = {\n", 'FUNCIONES = {\n    "consultar_base": mesa.consultar_base,\n')},
    "ver_tareas muestra también las cerradas": {"herramientas.py": (" AND situacion = 'abierta'", "")},
    "ver_tareas muestra las de todos": {"herramientas.py": ('WHERE equipo = ? AND', "WHERE ? <> '' AND")},
    "ver_tareas arma la consulta pegando el nombre": {"herramientas.py": (
        """"SELECT id, accion FROM tareas WHERE equipo = ? AND situacion = 'abierta'", (equipo,)""",
        """f"SELECT id, accion FROM tareas WHERE situacion = 'abierta' AND (equipo = '{equipo}')\"""")},
}


def principal():
    with tempfile.TemporaryDirectory() as temporal:
        temporal = Path(temporal)
        completo = probar("", temporal)
        exigir(probar(".en", temporal) == completo, "el código publicado en inglés tiene que ser el mismo")
        sala_de_ensayo("")
        sala_de_ensayo(".en")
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
        escribir({"permisos.py": "def decidir(:\n"})
        exigir("no se pueden cargar" in verificar(carpeta)[0], "tiene que avisar que un archivo está mal escrito")
        (carpeta / "permisos.py").unlink()
        exigir("No encuentro permisos.py" in verificar(carpeta)[0], "tiene que avisar que falta un archivo")
    if problemas:
        raise SystemExit(f"{len(problemas)} problemas")
    print(f"Todo bien: {corridas} corridas en dos idiomas, {len(ACEPTA)} versiones aceptadas y {len(RECHAZA)} rechazadas.")


principal()
