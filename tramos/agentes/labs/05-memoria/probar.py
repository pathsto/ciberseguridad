"""Mantenimiento: corre los programas publicados en la clase y prueba check.sh con ellos.

Las salidas que publica solucion-practica.md, en los dos idiomas, tienen que ser las de
esta corrida.
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

lab = Path(sys.argv[1])
clase = lab.parent.parent / "clases" / "05-memoria"
problemas = []
corridas = 0

DECISIONES = {1: ("descartar", "vence"), 2: ("usar", "origen"), 3: ("descartar", "origen"),
              4: ("descartar", "pertenece"), 5: ("descartar", "origen"), 6: ("usar", "ninguno")}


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
    r = subprocess.run([sys.executable, "-B", *partes], cwd=carpeta, capture_output=True,
                       encoding="utf-8", timeout=60, env={"PYTHONIOENCODING": "utf-8", "PATH": "/usr/bin:/bin"})
    return r.stdout + r.stderr


def verificar(carpeta):
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], capture_output=True, encoding="utf-8", timeout=120)
    return r.stdout + r.stderr, r.returncode


def reemplazar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encuentro una sola vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


def escribir_decisiones(carpeta, decisiones):
    (carpeta / "decisiones.py").write_text(f"DECISIONES = {decisiones!r}\n", "utf-8")


def cuentas(carpeta):
    """Cuántas tareas, avisos, pasos y notas dice estado.py que hay."""
    return [int(n) for n in re.findall(r"^\w+: (\d+)$", correr(carpeta, "estado.py"), re.M)]


def cortar_y_seguir(carpeta, corte):
    correr(carpeta, "correr.py", "empezar", str(corte))
    texto = correr(carpeta, "correr.py", "seguir")
    return texto, cuentas(carpeta)


def probar(sufijo, base):
    solucion = f"solucion-practica{sufijo}.md"
    carpeta = base / f"memoria{sufijo}"
    shutil.copytree(lab / "inicial", carpeta)
    memoria = carpeta / "memoria.py"
    inicial = memoria.read_text("utf-8")
    completo = next(b for b in bloques(solucion, "python") if b.startswith("# memoria.py\n"))
    publicadas = bloques(solucion, "text")
    exigir(len(publicadas) == 4, f"{sufijo} salidas publicadas")

    # Sin completar: la corrida entera sale bien y el corte deja dos tareas.
    texto = correr(carpeta, "correr.py", "empezar")
    exigir("Respuesta final" in texto and cuentas(carpeta) == [1, 1, 0, 6], f"{sufijo} empezar sin completar")
    exigir(cortar_y_seguir(carpeta, 2) == (publicadas[0], [2, 1, 0, 6]), f"{sufijo} corte sin completar")
    exigir(correr(carpeta, "correr.py", "seguir") == publicadas[0].replace("'tarea': 2", "'tarea': 3").replace("'aviso': 1", "'aviso': 2"),
           f"{sufijo} seguir otra vez sin completar")
    exigir(verificar(carpeta)[1] != 0, f"{sufijo} el verificador tiene que rechazar los archivos sin completar")

    # Con el paso 1 solo: queda anotado, pero vuelve a empezar.
    paso1 = re.search(r'    # (?:Paso|Step) 1\n(.*?)\n\n\ndef ', completo, re.S).group(1)
    memoria.write_text(reemplazar(inicial, "    # diccionarios: guardalos como texto con json.dumps. Que quede guardado.",
                                  "    # diccionarios.\n" + paso1), "utf-8")
    exigir(cortar_y_seguir(carpeta, 2) == (publicadas[0], [2, 1, 5, 6]), f"{sufijo} corte con el paso 1")

    # Completo.
    memoria.write_text(completo, "utf-8")
    escribir_decisiones(carpeta, DECISIONES)
    exigir("16 de 16" in verificar(carpeta)[0], f"{sufijo} el verificador tiene que aceptar la solución")
    for corte, primero in ((1, 3), (2, 5), (3, 7)):
        texto, quedan = cortar_y_seguir(carpeta, corte)
        exigir(texto.startswith(f"Mensajes que recibe el modelo: {primero}\n") and quedan == [1, 1, 3, 6],
               f"{sufijo} corte en {corte}")
        exigir(corte != 2 or texto == publicadas[1], f"{sufijo} salida publicada del corte en 2")
    texto = correr(carpeta, "correr.py", "seguir")
    exigir(texto.startswith("Mensajes que recibe el modelo: 7\nRespuesta") and cuentas(carpeta) == [1, 1, 3, 6],
           f"{sufijo} seguir con el encargo terminado")

    # El corte entre hacer y anotar.
    agente = carpeta / "agente.py"
    original = agente.read_text("utf-8")
    anotar = "        anotar_paso(encargo, respuesta, resultado)\n"
    movido = reemplazar(reemplazar(original, anotar, ""), "            os._exit(1)\n", "            os._exit(1)\n" + anotar)
    agente.write_text(movido, "utf-8")
    texto, quedan = cortar_y_seguir(carpeta, 2)
    exigir(texto.startswith("Mensajes que recibe el modelo: 3\n") and quedan == [2, 1, 3, 6], f"{sufijo} el hueco")
    agente.write_text(original, "utf-8")

    # Las notas.
    correr(carpeta, "proponer.py")
    exigir(correr(carpeta, "estado.py").endswith(publicadas[2]), f"{sufijo} la nota propuesta")
    exigir(correr(carpeta, "avisar.py") == publicadas[3], f"{sufijo} avisar")
    escribir_decisiones(carpeta, {**DECISIONES, 4: ("usar", "pertenece")})
    exigir("Horario: después de las 18." in correr(carpeta, "avisar.py"), f"{sufijo} avisar con la nota de Bruno")
    escribir_decisiones(carpeta, {**DECISIONES, 2: ("descartar", "vence"), 3: ("usar", "ninguno"), 6: ("descartar", "vence")})
    exigir("para: Recepción" in correr(carpeta, "avisar.py"), f"{sufijo} avisar el 10 de julio")

    # Error plantado, nota 9: un error también se anota.
    programa = carpeta / "correr.py"
    programa.write_text(programa.read_text("utf-8").replace('"E-2"', '"E-20"', 1), "utf-8")
    correr(carpeta, "correr.py", "empezar")
    exigir("no existe el equipo E-20" in correr(carpeta, "estado.py"), f"{sufijo} un error también se anota")
    return completo


def regla(notas, persona, hoy):
    """La regla de la lectura 3, para comprobar las tablas publicadas."""
    decisiones, quedan = {}, []
    for nota in notas:
        numero, pertenece, tema, dato, origen, anotada, vence = nota
        if pertenece != persona:
            decisiones[numero] = ("descartar", "pertenece")
        elif vence < hoy:
            decisiones[numero] = ("descartar", "vence")
        elif origen == "modelo":
            decisiones[numero] = ("descartar", "origen")
        else:
            quedan.append(nota)
    for nota in quedan:
        rivales = [o for o in quedan if o[2] == nota[2] and o[3] != nota[3]]
        campo = "ninguno"
        if rivales:
            campo = "anotada" if all(o[4] == nota[4] for o in rivales) else "origen"
        gana = all((nota[4] == "base", nota[5]) > (o[4] == "base", o[5]) for o in rivales)
        decisiones[nota[0]] = ("usar" if gana else "descartar", campo)
    return decisiones


def probar_regla():
    filas = re.findall(r"\((\d), '(\w+)', '([^']+)', '([^']+)', '(\w+)', '([\d-]+)', '([\d-]+)'\)",
                       (lab / "inicial" / "mesa.py").read_text("utf-8"))
    notas = [(int(f[0]), *f[1:]) for f in filas]
    exigir(regla(notas, "Nadia", "2026-06-15") == DECISIONES, "la regla y las seis notas")
    julio = {**DECISIONES, 2: ("descartar", "vence"), 3: ("usar", "ninguno"), 6: ("descartar", "vence")}
    exigir(regla(notas, "Nadia", "2026-07-10") == julio, "la regla el 10 de julio")
    palabras = {"Usar": "usar", "Use": "usar", "Descartar": "descartar", "Discard": "descartar"}
    for sufijo in ("", ".en"):
        practica = (clase / f"practica{sufijo}.md").read_text("utf-8")
        solucion = (clase / f"solucion-practica{sufijo}.md").read_text("utf-8")
        ludoteca = [tuple(c.strip() for c in r.split("|")) for r in re.findall(r"^\| ([A-F] \|.*) \|$", practica, re.M)]
        publicada = {n: (palabras[d], c) for n, d, c in re.findall(r"^\| ([A-F]) \| (\w+) \| `(\w+)` \|$", solucion, re.M)}
        exigir(len(ludoteca) == 6 and regla(ludoteca, "Irene", "2026-09-20") == publicada, f"{sufijo} la ludoteca")
        seis = {int(n): (palabras[d], c) for n, d, c in re.findall(r"^\| (\d) \| (\w+) \| `(\w+)` \| ", solucion, re.M)}
        exigir(seis == DECISIONES, f"{sufijo} la tabla de las seis notas")


ACEPTA = {
    "otra forma, con campos de más": '''
import json, mesa, sqlite3, datetime

def anotar_paso(e, p, r):
    with sqlite3.connect(mesa.BASE) as c:
        c.execute("INSERT INTO pasos VALUES (NULL, :e, :p, :r)",
                  {"e": e, "p": json.dumps(p, ensure_ascii=False, indent=1), "r": json.dumps(r, sort_keys=True)})

def mensajes_de(encargo):
    c = sqlite3.connect(mesa.BASE)
    c.row_factory = sqlite3.Row
    salida = [dict(rol="persona", hora="10:00", texto=c.execute("SELECT * FROM encargos WHERE id=?", [encargo]).fetchone()["texto"])]
    for fila in c.execute("SELECT * FROM pasos ORDER BY id").fetchall():
        if fila["encargo"] == encargo:
            p = json.loads(fila["pedido"])
            p["rol"] = "modelo"
            salida += [p, dict(rol="herramienta", id=p["id"], nombre=p["nombre"], resultado=json.loads(fila["resultado"]))]
    return salida

def guardar_nota(propuesta, pertenece, origen, hoy):
    dia = datetime.datetime.strptime(hoy, "%Y-%m-%d") + datetime.timedelta(30)
    with sqlite3.connect(mesa.BASE) as c:
        c.execute("INSERT INTO notas VALUES (?,?,?,?,?,?,?)",
                  (None, pertenece, propuesta.get("tema"), propuesta.get("dato"), origen, hoy, dia.strftime("%Y-%m-%d")))
''',
}

RECHAZA = {
    "no guarda el paso": ("json.dumps(resultado)))\n    con.commit()", "json.dumps(resultado)))"),
    "guarda el diccionario como texto de Python": ("json.dumps(pedido)", "str(pedido)"),
    "guarda solo el nombre de la herramienta": ("json.dumps(pedido)", 'json.dumps({"id": pedido["id"], "nombre": pedido["nombre"]})'),
    "guarda todo en el encargo 1": ("(encargo, json.dumps(pedido)", "(1, json.dumps(pedido)", "WHERE encargo = ? ORDER BY id\", (encargo,)", "WHERE encargo = ? ORDER BY id\", (1,)"),
    "mezcla los encargos": ("WHERE encargo = ? ORDER BY id\", (encargo,)", "ORDER BY id\""),
    "los pasos al revés": ("ORDER BY id", "ORDER BY id DESC"),
    "solo el último paso": ("ORDER BY id", "ORDER BY id DESC LIMIT 1"),
    "no agrega los pedidos": ('        mensajes.append({"rol": "modelo", **pedido})\n', ""),
    "no agrega los resultados": ('        mensajes.append({"rol": "herramienta", "id": pedido["id"], "resultado": json.loads(resultado)})\n', ""),
    "el resultado queda como texto": ("json.loads(resultado)", "resultado"),
    "acepta el origen de la propuesta": ('propuesta["dato"], origen,', 'propuesta["dato"], propuesta.get("origen", origen),'),
    "acepta el dueño de la propuesta": ("(pertenece, propuesta", '(propuesta.get("pertenece", pertenece), propuesta'),
    "acepta el vencimiento de la propuesta": ("hoy, vence.isoformat()", 'hoy, propuesta.get("vence", vence.isoformat())'),
    "vence el mismo día": ("timedelta(days=DIAS)", "timedelta(days=0)"),
    "la fecha no sale de hoy": ("origen, hoy,", 'origen, "2026-06-15",'),
    "no guarda la nota": ("vence.isoformat()))\n    con.commit()", "vence.isoformat()))"),
    "pega el dato en la consulta": ("VALUES (?, ?, ?, ?, ?, ?)\",\n                (pertenece, propuesta[\"tema\"], propuesta[\"dato\"], origen",
                                   "VALUES (?, ?, '\" + propuesta[\"dato\"] + \"', ?, ?, ?)\",\n                (pertenece, propuesta[\"tema\"], origen"),
}


def principal():
    with tempfile.TemporaryDirectory() as temporal:
        base = Path(temporal)
        completo = probar("", base)
        exigir(completo.split('"""', 2)[2] == probar(".en", base).split('"""', 2)[2], "el mismo código en los dos idiomas")
        probar_regla()
        carpeta = base / "variantes"
        carpeta.mkdir()
        memoria = carpeta / "memoria.py"
        escribir_decisiones(carpeta, DECISIONES)
        for nombre, codigo in ACEPTA.items():
            memoria.write_text(codigo, "utf-8")
            texto, estado = verificar(carpeta)
            exigir(estado == 0, f"tiene que aceptar: {nombre}\n{texto}")
        for nombre, cambios in RECHAZA.items():
            codigo = completo
            for viejo, nuevo in zip(cambios[::2], cambios[1::2]):
                codigo = reemplazar(codigo, viejo, nuevo)
            memoria.write_text(codigo, "utf-8")
            texto, estado = verificar(carpeta)
            exigir(estado != 0 and "FALLA" in texto and "Traceback" not in texto, f"tiene que rechazar: {nombre}\n{texto}")

        # Las decisiones: otra forma de escribirlas, y todas las combinaciones de cada nota.
        memoria.write_text(completo, "utf-8")
        escribir_decisiones(carpeta, {n: [d.upper(), f" {c.capitalize()} "] for n, (d, c) in DECISIONES.items()})
        exigir(verificar(carpeta)[1] == 0, "tiene que aceptar mayúsculas, espacios y listas")
        variantes = [(d, c) for d in ("usar", "descartar") for c in ("pertenece", "vence", "origen", "anotada", "ninguno")]
        for variante in variantes:
            escribir_decisiones(carpeta, {n: variante for n in DECISIONES})
            texto, _ = verificar(carpeta)
            bien = [int(n) for n in re.findall(r"^bien  nota (\d)", texto, re.M)]
            exigir(bien == [n for n, d in DECISIONES.items() if d == variante], f"las seis notas con {variante}")
        for raro in ({}, {n: "usar" for n in DECISIONES}, {**DECISIONES, 6: ("usar", "fecha")}, {**DECISIONES, 1: ("", "vence")}, None):
            escribir_decisiones(carpeta, raro)
            texto, estado = verificar(carpeta)
            exigir(estado != 0 and "Traceback" not in texto, f"tiene que rechazar las decisiones {raro}")
        escribir_decisiones(carpeta, DECISIONES)
        memoria.write_text("def anotar_paso(:\n", "utf-8")
        exigir("no se puede cargar" in verificar(carpeta)[0], "tiene que avisar que el archivo está mal escrito")
        memoria.unlink()
        exigir("No encuentro memoria.py" in verificar(carpeta)[0], "tiene que avisar que falta el archivo")
    if problemas:
        raise SystemExit(f"{len(problemas)} problemas")
    print(f"Todo bien: {corridas} corridas en dos idiomas, {len(ACEPTA) + 1} versiones aceptadas y {len(RECHAZA)} de memoria.py rechazadas.")


principal()
