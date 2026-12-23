"""Mantenimiento: corre los programas publicados en la clase y prueba check.sh con ellos.

Lee clases/10-registros: el código y las salidas de solucion-practica.md, en los dos
idiomas, tienen que servir y coincidir. La hora, los ms y el número de corrida cambian
siempre, así que se emparejan antes de comparar.
"""
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

lab = Path(sys.argv[1])
clase = lab.parent.parent / "clases" / "10-registros"
problemas = []
corridas = 0


def exigir(bien, texto):
    if not bien:
        problemas.append(texto)
        print("MAL  ", texto)


def bloques(nombre, lenguaje):
    texto = (clase / nombre).read_text("utf-8")
    return re.findall(rf"^```{lenguaje}\n(.*?)^```$", texto, re.M | re.S)


def correr(carpeta, *partes):
    global corridas
    corridas += 1
    r = subprocess.run([sys.executable, "-B", *map(str, partes)], cwd=carpeta, capture_output=True,
                       encoding="utf-8", timeout=60, env={"PYTHONIOENCODING": "utf-8", "PATH": "/usr/bin:/bin"})
    return r.stdout + r.stderr


def verificar(carpeta):
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], capture_output=True, encoding="utf-8", timeout=120)
    return r.stdout + r.stderr, r.returncode


def parejo(texto):
    texto = re.sub(r"R-[0-9a-f]{6}", "R-N", texto)
    texto = re.sub(r'"hora": "\d{4}-\d\d-\d\dT[\d:.]+\+00:00"', '"hora": "H"', texto)
    return re.sub(r'"ms": \d+\.\d', '"ms": N', texto)


def reemplazar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encuentro una sola vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


def cuerpo(funcion):
    """El código de una función publicada, sin la línea def ni el docstring."""
    return funcion.split('"""\n', 1)[1].rstrip() + "\n"


def armar(sufijo, carpeta):
    """Pone el código publicado en los huecos de inicial/. Devuelve las versiones por paso."""
    pythons = bloques(f"solucion-practica{sufijo}.md", "python")
    exigir(len(pythons) == 3, f"{sufijo} tres bloques de código")
    funciones, paso3, paso4 = (b.split("\n", 1)[1] for b in pythons)
    tapar, anotar = funciones.split("\n\n\n")
    registro = (lab / "inicial" / "registro.py").read_text("utf-8")
    agente = (lab / "inicial" / "agente.py").read_text("utf-8")
    hueco1 = re.search(r"    # Paso 1\..*?    return \{\}\n", registro, re.S)[0]
    hueco2 = re.search(r"    # Paso 2\..*\Z", registro, re.S)[0]
    hueco3 = re.search(r"        # Paso 3\..*?\n\n", agente, re.S)[0]
    hueco4 = re.search(r"            # Paso 4\..*?\n\n", agente, re.S)[0]
    versiones = [(registro, agente)]
    registro = reemplazar(registro, hueco1, cuerpo(tapar))
    versiones.append((registro, agente))
    registro = reemplazar(registro, hueco2, cuerpo(anotar))
    versiones.append((registro, agente))
    agente = reemplazar(agente, hueco3, paso3 + "\n")
    versiones.append((registro, agente))
    agente = reemplazar(agente, hueco4, paso4 + "\n")
    versiones.append((registro, agente))
    return versiones


def escribir(carpeta, version):
    (carpeta / "registro.py").write_text(version[0], "utf-8")
    (carpeta / "agente.py").write_text(version[1], "utf-8")


def renglones(archivo):
    return archivo.read_text("utf-8").splitlines() if archivo.is_file() else []


def probar(sufijo, base):
    carpeta = base / f"registros{sufijo}"
    shutil.copytree(lab / "inicial", carpeta)
    archivo = carpeta / "registro.jsonl"
    textos = bloques(f"solucion-practica{sufijo}.md", "text")
    exigir(len(textos) == 4, f"{sufijo} cuatro salidas publicadas")
    prueba, completa, corte, revisado = textos

    # Como viene, y paso a paso.
    texto = correr(carpeta, "correr.py", "rechazada")
    exigir("avisé a Recepción" in texto and correr(carpeta, "estado.py").endswith("avisos: 0\n"), f"{sufijo} parte 1")
    versiones = armar(sufijo, carpeta)
    for hechos, (version, cuantas) in enumerate(zip(versiones, (0, 0, 2, 5, 8))):
        escribir(carpeta, version)
        correr(carpeta, "correr.py", "completa")
        exigir(len(renglones(archivo)) == cuantas, f"{sufijo} líneas después del paso {hechos}")
        exigir((verificar(carpeta)[1] == 0) == (hechos == 4), f"{sufijo} verificador después del paso {hechos}")

    # Completo: salidas publicadas.
    exigir(correr(carpeta, "-c", "import registro; print(registro.tapar({'area': 'Depósito', 'texto': 'PIN 4071'}))")
           == prueba, f"{sufijo} tapar suelta")
    correr(carpeta, "correr.py", "completa")
    exigir(parejo(correr(carpeta, "ver.py", "registro.jsonl")) == parejo(completa), f"{sufijo} completa")
    exigir(correr(carpeta, "-c", "print('4071' in open('registro.jsonl', encoding='utf-8').read())") == "False\n"
           and "PIN provisorio: 4071." in correr(carpeta, "estado.py"), f"{sufijo} el PIN")
    exigir("tres controles no vieron nada" in correr(carpeta, "revisar.py", "registro.jsonl"), f"{sufijo} revisar completa")
    ejemplo = "".join(bloques(f"lectura-1{sufijo}.md", "text")[0].split("\n"))
    exigir(re.sub(r"\s+", " ", parejo(ejemplo)) == parejo(renglones(archivo)[3]), f"{sufijo} la línea de la lectura 1")

    # La tarea creada sin el agente, del error plantado.
    lineas = len(renglones(archivo))
    suelto = bloques(f"error-solucion{sufijo}.md", "sh")[0].strip()
    correr(carpeta, "-c", suelto[len('python3 -c "'):-1])
    exigir("tareas: 2\n" in correr(carpeta, "estado.py") and len(renglones(archivo)) == lineas, f"{sufijo} tarea sin agente")
    exigir("{'clave': '[tapado]'}" in correr(carpeta, "-c", "import registro; print(registro.tapar({'clave': 'x'}))"),
           f"{sufijo} clave tapada")

    correr(carpeta, "correr.py", "se-corta")
    visto = correr(carpeta, "ver.py", "registro.jsonl")
    exigir(parejo(visto).endswith(parejo(corte)) and "tareas: 1\n" in correr(carpeta, "estado.py"), f"{sufijo} se-corta")
    avisos = correr(carpeta, "revisar.py", "registro.jsonl")
    exigir("cierre:" in avisos and "el pedido 2 se permitió y no tiene resultado" in avisos, f"{sufijo} revisar se-corta")

    huella = re.search(r'"prompt": "(\w+)"', renglones(archivo)[0])[1]
    escribir(carpeta, (versiones[4][0], reemplazar(versiones[4][1], "Sos el agente", "Sos un agente")))
    correr(carpeta, "correr.py", "completa")
    exigir(huella not in archivo.read_text("utf-8"), f"{sufijo} la huella tiene que cambiar")
    escribir(carpeta, versiones[4])

    # Las corridas guardadas salen de este programa.
    nuevas = base / f"guardadas{sufijo}"
    texto = correr(carpeta, lab / "referencia.py", carpeta, nuevas)
    for guardado in sorted((lab / "inicial" / "guardadas").glob("*/*")):
        nuevo = nuevas / guardado.parent.name / guardado.name
        exigir(nuevo.is_file() and parejo(nuevo.read_text("utf-8")) == parejo(guardado.read_text("utf-8")),
               f"{sufijo} guardada {guardado.parent.name}/{guardado.name} {texto}")
    correr(carpeta, "tocar.py")
    exigir("".join(correr(carpeta, "revisar.py", f"copia-{c}.jsonl") for c in "abcd") == revisado, f"{sufijo} copias")
    pedidos = re.findall(r'"pedido": "(\d)"', (carpeta / "copia-c.jsonl").read_text("utf-8"))
    exigir(pedidos == ["1", "1", "2", "2", "3", "3"], f"{sufijo} la copia c no tiene saltos en los pedidos")
    return versiones[4]


ACEPTA_REGISTRO = '''
def tapar(datos):
    limpio = dict(datos)
    for nombre in limpio:
        if nombre not in SE_ANOTAN:
            limpio[nombre] = "***"
    return limpio


def anotar(corrida, hecho, detalle):
    corrida["paso"] += 1
    linea = dict(detalle)
    for campo in ("corrida", "paso", "modelo", "prompt"):
        linea[campo] = corrida[campo]
    linea.update(hecho=hecho, hora=ahora(), version_del_registro=1)
    archivo = open(ARCHIVO, "a", encoding="utf-8")
    print(json.dumps(linea, sort_keys=True), file=archivo)
    archivo.close()
'''


def variantes(completo, base):
    registro, agente = completo
    antes_de_tapar = registro.split("def tapar")[0]
    acepta = {
        "otra forma de escribirlo, con otra máscara y un campo de más": (antes_de_tapar + ACEPTA_REGISTRO, agente),
        "tapar en una expresión": (reemplazar(registro, re.search(r"    copia = \{\}\n.*?    return copia\n", registro, re.S)[0],
                                   '    return {n: (v if n in SE_ANOTAN else "[tapado]") for n, v in datos.items()}\n'), agente),
        "ms sin redondear": (registro, reemplazar(agente, "ms = round((time.monotonic() - antes) * 1000, 1)",
                                                  "ms = (time.monotonic() - antes) * 1000")),
        "ms con las cifras de un dato reservado": (registro, reemplazar(agente, "ms = round((time.monotonic() - antes) * 1000, 1)",
                                                   "ms = int((time.monotonic() - antes) * 1000) + 0.19082")),
        "ms entero": (registro, reemplazar(agente, "* 1000, 1)", "* 1000)")),
    }
    copia = 'copia[nombre] = "[tapado]"'
    bloque3 = re.search(r'        anotar\(corrida, "decision".*?\}\)\n', agente, re.S)[0]
    bloque4 = re.search(r'            anotar\(corrida, "resultado".*?\}\)\n', agente, re.S)[0]
    ejecuta = "resultado = funciones[nombre](**argumentos)\n"
    rechaza = {
        "no tapa nada": (reemplazar(registro, copia, "copia[nombre] = valor"), agente),
        "tapa solo lo que conoce": (reemplazar(registro, "if nombre in SE_ANOTAN:", 'if nombre not in ("texto", "contacto"):'), agente),
        "saca el campo": (reemplazar(registro, copia, "pass"), agente),
        "tapa todo": (reemplazar(registro, "if nombre in SE_ANOTAN:", "if False:"), agente),
        "tapa el original": (reemplazar(registro, "copia = {}", "copia = datos"), agente),
        "borra lo anterior": (reemplazar(registro, 'open(ARCHIVO, "a"', 'open(ARCHIVO, "w"'), agente),
        "no termina el renglón": (reemplazar(registro, ' + "\\n")', ")"), agente),
        "no es JSON": (reemplazar(registro, "json.dumps(linea, ensure_ascii=False)", "str(linea)"), agente),
        "JSON en varios renglones": (reemplazar(registro, "ensure_ascii=False)", "ensure_ascii=False, indent=2)"), agente),
        "no suma el paso": (reemplazar(registro, 'corrida["paso"] = corrida["paso"] + 1', "pass"), agente),
        "olvida el modelo": (reemplazar(registro, '        "modelo": corrida["modelo"],\n', ""), agente),
        "olvida el detalle": (reemplazar(registro, "        **detalle,\n", ""), agente),
        "sin decisión": (registro, reemplazar(agente, bloque3, "")),
        "sin resultado": (registro, reemplazar(agente, bloque4, "")),
        "decisión después de ejecutar": (registro, reemplazar(reemplazar(agente, bloque3, ""),
                                         '        mensajes.append({"rol": "herramienta"', bloque3 + '        mensajes.append({"rol": "herramienta"')),
        "decisión solo si se permite": (registro, reemplazar(agente, bloque3, '        if decision["permitido"]:\n'
                                        + re.sub("^", "    ", bloque3, flags=re.M).rstrip(" "))),
        "argumentos sin tapar": (registro, reemplazar(agente, "tapar(argumentos)", "argumentos")),
        "resultado sin tapar": (registro, reemplazar(agente, "tapar(resultado)", "resultado")),
        "el modelo recibe lo tapado": (registro, reemplazar(agente, bloque4, bloque4 + "            resultado = tapar(resultado)\n")),
        "la herramienta recibe lo tapado": (registro, reemplazar(agente, ejecuta, "resultado = funciones[nombre](**tapar(argumentos))\n")),
        "resultado antes de ejecutar": (registro, reemplazar(reemplazar(agente, bloque4, ""), "            antes = time.monotonic()\n",
                                        '            resultado, ms = {}, 0\n' + bloque4 + "            antes = time.monotonic()\n")),
        "ms en segundos": (registro, reemplazar(agente, "* 1000, 1)", ", 4)")),
        "siempre permitido": (registro, reemplazar(agente, '"permitido": decision["permitido"]', '"permitido": True')),
        "anota el resultado del rechazo": (registro, reemplazar(agente, 'resultado = {"error": "rechazado: " + decision["motivo"]}\n',
                                           'resultado = {"error": "rechazado: " + decision["motivo"]}\n            ms = 0\n' + bloque4)),
    }
    def una(numero, version):
        carpeta = base / f"variante-{numero}"
        carpeta.mkdir()
        escribir(carpeta, version)
        return verificar(carpeta)

    # Cada versión va en su carpeta, así que se pueden probar de a cuatro.
    with ThreadPoolExecutor(4) as varias:
        salidas = list(varias.map(una, *zip(*enumerate([*acepta.values(), *rechaza.values()]))))
    for nombre, (texto, estado) in zip([*acepta, *rechaza], salidas):
        if nombre in acepta:
            exigir(estado == 0, f"tiene que aceptar: {nombre}\n{texto}")
        else:
            exigir(estado != 0 and "FALLA" in texto, f"tiene que rechazar: {nombre}\n{texto}")
    carpeta = base / "variante-0"
    escribir(carpeta, (registro, "def atender(:\n"))
    exigir("no se puede cargar" in verificar(carpeta)[0], "tiene que avisar que el archivo está mal escrito")
    (carpeta / "agente.py").unlink()
    exigir("No encuentro agente.py" in verificar(carpeta)[0], "tiene que avisar que falta el archivo")
    return len(acepta), len(rechaza)


def principal():
    with tempfile.TemporaryDirectory() as temporal:
        base = Path(temporal)
        completo = probar("", base)
        exigir(probar(".en", base) == completo, "el código de los dos idiomas tiene que ser el mismo")
        aceptadas, rechazadas = variantes(completo, base)
    if problemas:
        raise SystemExit(f"{len(problemas)} problemas")
    print(f"Todo bien: {corridas} corridas en dos idiomas, {aceptadas} versiones aceptadas y {rechazadas} rechazadas.")


principal()
