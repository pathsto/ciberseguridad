"""Mantenimiento: corre los programas publicados en la clase y prueba check.sh con ellos.

Las salidas que publica solucion-practica.md, en los dos idiomas, tienen que ser las de
esta corrida.
"""
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

lab = Path(sys.argv[1])
clase = lab.parent.parent / "clases" / "08-errores-y-reintentos"
problemas = []
corridas = 0


def bloques(nombre, lenguaje):
    texto = (clase / nombre).read_text("utf-8")
    return re.findall(rf"^ *```{lenguaje}\n(.*?)^ *```$", texto, re.M | re.S)


def exigir(bien, texto):
    if not bien:
        problemas.append(texto)
        print("MAL  ", texto)


def correr(carpeta, *partes):
    global corridas
    corridas += 1
    r = subprocess.run([sys.executable, "-B", *partes], cwd=carpeta, capture_output=True,
                       encoding="utf-8", timeout=60, env={"PYTHONIOENCODING": "utf-8", "PATH": "/usr/bin:/bin"})
    return r.stdout + r.stderr


def verificar(carpeta):
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], capture_output=True, encoding="utf-8", timeout=60)
    return r.stdout + r.stderr, r.returncode


def reemplazar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encuentro una sola vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


def cambiar_funcion(archivo, nombre, codigo):
    """Pone codigo en lugar de la función nombre, que va hasta la siguiente o el final."""
    texto = archivo.read_text("utf-8")
    nuevo, veces = re.subn(rf"^def {nombre}\(.*?(?=^def |\Z)", lambda _: codigo.strip() + "\n\n\n",
                           texto, flags=re.M | re.S)
    if veces != 1:
        raise SystemExit(f"No encuentro una sola vez la función {nombre}")
    archivo.write_text(nuevo, "utf-8")


def resumen(carpeta, caso):
    """Intentos, esperas, tareas que quedaron y si se derivó."""
    salida = correr(carpeta, "correr.py", caso)
    if caso == "corte":
        salida += correr(carpeta, "correr.py", "corte", "--seguir")
    tareas = int(re.match(r"tareas: (\d+)", correr(carpeta, "estado.py")).group(1))
    return (salida.count("Intento "), [int(n) for n in re.findall(r"simulada: (\d+)", salida)], tareas,
            "Para una persona" in salida)


CIEGAS = {"bien": (1, 1), "ocupada": (3, 1), "rechaza": (5, 1), "muda": (2, 2), "perdida": (2, 1),
          "siempre-ocupada": (4, 0), "siempre-muda": (4, 4), "tarde": (4, 4), "dos-iguales": (2, 2), "corte": (1, 2)}
AHORA = {"bien": (1, [], 1, False), "ocupada": (3, [1, 2], 1, False), "rechaza": (2, [], 1, False),
         "muda": (2, [1], 1, False), "perdida": (2, [1], 1, False), "siempre-ocupada": (4, [1, 2, 4], 0, True),
         "siempre-muda": (4, [1, 2, 4], 1, False), "tarde": (4, [1, 2, 4], 1, True),
         "dos-iguales": (2, [], 2, False), "corte": (1, [], 1, False)}
E2 = "    {}  E-2  actualizar\n"


def probar(sufijo, base):
    carpeta = base / f"reintentos{sufijo}"
    shutil.copytree(lab / "inicial", carpeta)
    solucion = f"solucion-practica{sufijo}.md"
    publicadas = bloques(solucion, "text")
    de_mesa, de_agente = bloques(solucion, "python")
    exigir(len(publicadas) == 7, f"{sufijo} cantidad de salidas publicadas")
    sin_clave = next(b for b in bloques(f"practica{sufijo}.md", "sh") if "-c" in b).strip()
    sin_clave = re.fullmatch(r'python3 -c "(.*)"', sin_clave).group(1)

    # A ciegas, como se entrega.
    for caso, (intentos, tareas) in CIEGAS.items():
        exigir(resumen(carpeta, caso) == (intentos, [], tareas, False), f"{sufijo} a ciegas: {caso}")
    exigir(correr(carpeta, "correr.py", "bien") == publicadas[0], f"{sufijo} bien")
    perdida = correr(carpeta, "correr.py", "perdida")
    muda = correr(carpeta, "correr.py", "muda")
    exigir((muda, correr(carpeta, "estado.py")) == (publicadas[1], publicadas[2]), f"{sufijo} muda a ciegas")
    exigir(muda.splitlines()[0] == perdida.splitlines()[0], f"{sufijo} muda y perdida empiezan igual")
    exigir(verificar(carpeta)[1] != 0, f"{sufijo} el verificador tiene que rechazar los programas sin completar")

    # La mesa, en sus tres versiones.
    mesa = carpeta / "mesa.py"
    exigir(correr(carpeta, "misma_clave.py") == "k-1 {'tarea': 1}\nk-1 {'tarea': 2}\nk-2 {'tarea': 3}\n",
           f"{sufijo} la mesa como estaba")
    mesa.write_text(reemplazar(mesa.read_text("utf-8"), "clave TEXT\n", "clave TEXT UNIQUE\n"), "utf-8")
    exigir(correr(carpeta, "misma_clave.py") ==
           "k-1 {'tarea': 1}\nk-1 IntegrityError: UNIQUE constraint failed: tareas.clave\nk-2 {'tarea': 2}\n",
           f"{sufijo} la mesa solo con UNIQUE")
    cambiar_funcion(mesa, "crear_tarea", de_mesa.split("\n", 1)[1])
    exigir(correr(carpeta, "misma_clave.py") == "k-1 {'tarea': 1}\nk-1 {'tarea': 1}\nk-2 {'tarea': 2}\n",
           f"{sufijo} la mesa terminada")
    exigir(correr(carpeta, "-c", sin_clave) == "{'tarea': 1} {'tarea': 2}\n", f"{sufijo} dos pedidos sin clave")

    # El programa terminado.
    agente = carpeta / "agente.py"
    for nombre in ("clave_del_paso", "hacer_paso"):
        codigo = re.search(rf"^def {nombre}\(.*?(?=^def |\Z)", de_agente, re.M | re.S).group(0)
        cambiar_funcion(agente, nombre, codigo)
    texto, estado = verificar(carpeta)
    exigir(estado == 0 and "17 de 17" in texto, f"{sufijo} el verificador tiene que aceptar la solución\n{texto}")
    for caso, esperado in AHORA.items():
        exigir(resumen(carpeta, caso) == esperado, f"{sufijo} ahora: {caso}")
    for caso, publicada in (("muda", publicadas[3]), ("siempre-muda", publicadas[4]), ("tarde", publicadas[5])):
        exigir(correr(carpeta, "correr.py", caso) == publicada, f"{sufijo} salida de {caso}")
    exigir(correr(carpeta, "estado.py") == publicadas[6], f"{sufijo} tarde, en la base")
    return carpeta


# Otras maneras correctas: (función de agente.py o de mesa.py, código).
ACEPTA = {
    "clave sin azar": ("agente.py", "clave_del_paso", '''
def clave_del_paso(corrida, numero):
    return f"{corrida}/{numero}"
'''),
    "clave sin azar, con uuid5": ("agente.py", "clave_del_paso", '''
def clave_del_paso(corrida, numero):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, f"{corrida}/{numero}"))
'''),
    "guarda con INSERT OR IGNORE y lee después": ("agente.py", "clave_del_paso", '''
def clave_del_paso(corrida, numero):
    con = abrir_libreta()
    with con:
        con.execute("INSERT OR IGNORE INTO pasos VALUES (?, ?, ?)", (corrida, numero, uuid.uuid4().hex))
    (clave,), = con.execute("SELECT clave FROM pasos WHERE corrida = ? AND numero = ?", (corrida, numero))
    con.close()
    return clave
'''),
    "pregunta por el estado después de cada timeout y espera de otra forma": ("agente.py", "hacer_paso", '''
def hacer_paso(corrida, numero, argumentos, funciones, esperar):
    clave, duda, intento = clave_del_paso(corrida, numero), False, 1
    while True:
        try:
            return funciones["crear_tarea"](argumentos["equipo"], argumentos["accion"], clave)
        except Rechazo as error:
            return {"error": f"La mesa rechazó el pedido: {error}", "se_hizo": "no"}
        except (Ocupada, TimeoutError) as error:
            if isinstance(error, TimeoutError):
                duda = True
                esta = funciones["buscar_por_clave"](clave)
                if esta:
                    return esta
        if intento == INTENTOS:
            return {"derivar": "Fijate vos.", "se_hizo": "No se sabe." if duda else "No"}
        esperar(5 * 3 ** intento)
        intento += 1
'''),
    "espera también antes de preguntar": ("agente.py", "hacer_paso", '''
def hacer_paso(corrida, numero, argumentos, funciones, esperar):
    clave = clave_del_paso(corrida, numero)
    errores = []
    for segundos in (1, 2, 4, 8):
        try:
            return funciones["crear_tarea"](**argumentos, clave=clave)
        except Rechazo as error:
            return {"error": str(error)}
        except (Ocupada, TimeoutError) as error:
            errores.append(type(error))
        esperar(segundos)
    encontrada = funciones["buscar_por_clave"](clave)
    if encontrada is not None:
        return encontrada
    return {"derivar": "Hace falta una persona.", "se_hizo": "no se sabe" if TimeoutError in errores else "no"}
'''),
    "la mesa busca antes de insertar": ("mesa.py", "crear_tarea", '''
def crear_tarea(equipo, accion, clave=None):
    con = sqlite3.connect(BASE)
    try:
        ya = con.execute("SELECT id FROM tareas WHERE clave = ?", (clave,)).fetchone()
        if ya:
            return {"tarea": ya[0]}
        if not con.execute("SELECT 1 FROM equipos WHERE id = ?", (equipo,)).fetchone():
            raise Rechazo(f"no existe el equipo {equipo}")
        with con:
            numero = con.execute("INSERT INTO tareas (equipo, accion, clave) VALUES (?, ?, ?)",
                                 (equipo, accion, clave)).lastrowid
        return {"tarea": numero}
    finally:
        con.close()
'''),
    "la mesa usa ON CONFLICT DO NOTHING": ("mesa.py", "crear_tarea", '''
def crear_tarea(equipo, accion, clave):
    con = sqlite3.connect(BASE)
    try:
        if not con.execute("SELECT 1 FROM equipos WHERE id = ?", (equipo,)).fetchone():
            raise Rechazo(f"no existe el equipo {equipo}")
        con.execute("INSERT INTO tareas (equipo, accion, clave) VALUES (?, ?, ?) ON CONFLICT DO NOTHING",
                    (equipo, accion, clave))
        con.commit()
    finally:
        con.close()
    return buscar_por_clave(clave)
'''),
}

GUARDA = '        con.execute("INSERT INTO pasos VALUES (?, ?, ?)", (corrida, numero, clave))\n        con.commit()\n'
PREGUNTA = '    tarea = funciones["buscar_por_clave"](clave)\n    if tarea is not None:\n        return tarea\n'
RECHAZA = {
    "la mesa no tiene UNIQUE": ("mesa.py", "clave TEXT UNIQUE", "clave TEXT"),
    "la mesa deja pasar el IntegrityError": ("mesa.py", "return buscar_por_clave(clave)", "raise"),
    "la mesa contesta sin el número": ("mesa.py", "return buscar_por_clave(clave)", 'return {"repetida": True}'),
    "la mesa reemplaza la fila": ("mesa.py", '"INSERT INTO tareas', '"INSERT OR REPLACE INTO tareas'),
    "la mesa compara el contenido": ("mesa.py", "clave TEXT UNIQUE", "clave TEXT UNIQUE, UNIQUE (equipo, accion)"),
    "arma la clave con hash()": ("agente.py", "clave = str(uuid.uuid4())", "return str(hash((corrida, numero)))"),
    "no guarda la clave": ("agente.py", GUARDA, ""),
    "guarda la clave sin commit": ("agente.py", "        con.commit()\n", ""),
    "una clave por corrida, no por paso": ("agente.py", "clave = clave_del_paso(corrida, numero)", "clave = clave_del_paso(corrida, 1)"),
    "arma la clave con el contenido": ("agente.py", "clave = clave_del_paso(corrida, numero)", 'clave = argumentos["equipo"] + argumentos["accion"]'),
    "otra clave en cada intento": ("agente.py", "**argumentos, clave=clave)", "**argumentos, clave=str(uuid.uuid4()))"),
    "no manda la clave": ("agente.py", "**argumentos, clave=clave)", "**argumentos)"),
    "repite el rechazo": ("agente.py", 'return {"error": str(error)}', "pass"),
    "deriva el rechazo sin el motivo": ("agente.py", 'return {"error": str(error)}', 'return {"error": "no se pudo"}'),
    "no espera": ("agente.py", "esperar(ESPERAS[intento - 1])", "pass"),
    "espera siempre lo mismo": ("agente.py", "ESPERAS = [1, 2, 4]", "ESPERAS = [1, 1, 1]"),
    "espera antes del primero": ("agente.py", "        if intento > 0:\n            esperar(ESPERAS[intento - 1])", "        esperar(1 + intento)"),
    "dos intentos": ("agente.py", "INTENTOS = 4 ", "INTENTOS = 2 "),
    "no corta nunca": ("agente.py", "for intento in range(INTENTOS):", "import itertools\n    for intento in itertools.repeat(1):"),
    "no pregunta por el estado": ("agente.py", PREGUNTA, ""),
    "dice que no se hizo sin saberlo": ("agente.py", '"se_hizo": "no se sabe"', '"se_hizo": "no"'),
    "mira solo la última falla": ("agente.py", "        except Ocupada:\n            pass", "        except Ocupada:\n            hubo_timeout = False"),
    "duda aunque la mesa haya prometido": ("agente.py", "    hubo_timeout = False", "    hubo_timeout = True"),
    "deriva apenas hay un timeout": ("agente.py", "            hubo_timeout = True", '            return {"derivar": "No contestó.", "se_hizo": "no se sabe"}'),
}


def principal():
    with tempfile.TemporaryDirectory() as temporal:
        base = Path(temporal)
        buena = probar("", base)
        probar(".en", base)
        carpetas = []
        for numero, (archivo, funcion, codigo) in enumerate(ACEPTA.values()):
            carpetas.append(base / f"acepta-{numero}")
            shutil.copytree(buena, carpetas[-1])
            cambiar_funcion(carpetas[-1] / archivo, funcion, codigo)
        for numero, (archivo, viejo, nuevo) in enumerate(RECHAZA.values()):
            carpetas.append(base / f"rechaza-{numero}")
            shutil.copytree(buena, carpetas[-1])
            cambiado = carpetas[-1] / archivo
            cambiado.write_text(reemplazar(cambiado.read_text("utf-8"), viejo, nuevo), "utf-8")
        # Cada versión tiene su carpeta: se pueden verificar de a varias.
        with ThreadPoolExecutor(4) as varias:
            salidas = list(varias.map(verificar, carpetas))
        for nombre, (texto, estado) in zip([*ACEPTA, *RECHAZA], salidas):
            if nombre in ACEPTA:
                exigir(estado == 0, f"tiene que aceptar: {nombre}\n{texto}")
            else:
                exigir(estado != 0 and "FALLA" in texto, f"tiene que rechazar: {nombre}\n{texto}")

        # La prueba del error plantado: con la clave armada con el contenido, dos-iguales deja una.
        por_contenido = base / f"rechaza-{list(RECHAZA).index('arma la clave con el contenido')}"
        exigir(resumen(por_contenido, "dos-iguales")[2] == 1, "clave con el contenido en dos-iguales")
        por_contenido = base / f"rechaza-{list(RECHAZA).index('no guarda la clave')}"
        exigir(resumen(por_contenido, "corte")[2] == 2, "sin guardar la clave, el corte deja dos")

        con_hash = base / f"rechaza-{list(RECHAZA).index('arma la clave con hash()')}"
        exigir(resumen(con_hash, "corte")[2] == 2, "con hash(), el corte deja dos")

        (buena / "agente.py").write_text("def hacer_paso(:\n", "utf-8")
        exigir("No se puede cargar" in verificar(buena)[0], "tiene que avisar que el archivo está mal escrito")
        (buena / "agente.py").unlink()
        exigir("No encuentro agente.py" in verificar(buena)[0], "tiene que avisar que falta el archivo")
    if problemas:
        raise SystemExit(f"{len(problemas)} problemas")
    print(f"Todo bien: {corridas} corridas en dos idiomas, {len(ACEPTA)} versiones aceptadas y {len(RECHAZA)} rechazadas.")


principal()
