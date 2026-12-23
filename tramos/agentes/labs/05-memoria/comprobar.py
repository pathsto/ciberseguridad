"""Comprueba memoria.py y decisiones.py con una base propia, en una carpeta temporal.

No usa ni cambia tu mesa.db. Lo que esté suelto en tus dos archivos, fuera de las
funciones, también se ejecuta. Los demás programas salen del laboratorio, no de tu carpeta.
"""
import hashlib
import importlib
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True  # no deja __pycache__ en tu carpeta
LAB = Path(__file__).resolve().parent
fallas = 0

# Guardadas así para que no se lean de paso.
HUELLAS = {1: "09041caacde2", 2: "d7a63e10ea71", 3: "215b400e0246", 4: "04b5ae4a656f", 5: "5d9f2b5eefe4", 6: "cea8a29595c6"}


def informar(bien, texto, error=None):
    global fallas
    fallas += not bien
    nota = f" [{type(error).__name__}: {error}]" if error is not None and not bien else ""
    print("bien " if bien else "FALLA", texto + nota, flush=True)


def intentar(funcion, *valores, **nombrados):
    """Devuelve lo que contestó la función y el error, si hubo."""
    try:
        return funcion(*valores, **nombrados), None
    except Exception as error:
        return None, error


def consultar(sql, *valores):
    # Otra conexión: solo ve lo que quedó guardado.
    con = sqlite3.connect("mesa.db", timeout=1)
    filas = con.execute(sql, valores).fetchall()
    con.close()
    return filas


def escribir(sql, *valores):
    con = sqlite3.connect("mesa.db", timeout=1)
    con.execute(sql, valores)
    con.commit()
    con.close()


def leer_json(texto):
    try:
        return json.loads(texto)
    except (TypeError, ValueError):
        return None


def contiene(mensaje, esperado):
    """El mensaje trae todo lo esperado. Puede traer además otros datos."""
    return isinstance(mensaje, dict) and all(c in mensaje and mensaje[c] == v for c, v in esperado.items())


def pide(id_, nombre, **argumentos):
    return {"tipo": "herramienta", "id": id_, "nombre": nombre, "argumentos": argumentos}


def coincide(mensajes, texto, pasos):
    esperado = [{"rol": "persona", "texto": texto}]
    for pedido, resultado in pasos:
        esperado += [{"rol": "modelo", **pedido},
                     {"rol": "herramienta", "id": pedido["id"], "resultado": resultado}]
    return (isinstance(mensajes, list) and len(mensajes) == len(esperado)
            and all(contiene(m, e) for m, e in zip(mensajes, esperado)))


def comprobar_pasos(memoria, mesa):
    mesa.crear_base()
    pedido = pide("k7", "mirar", cajon="C2", nota="el de D'Angelo")
    resultado = {"hay": ["tornillos", "tuercas"], "total": 0}
    _, error = intentar(memoria.anotar_paso, 1, pedido, resultado)
    filas = consultar("SELECT encargo, pedido, resultado FROM pasos")
    informar(len(filas) == 1 and filas[0][0] == 1, "anotar_paso deja guardada una fila del encargo", error)
    informar(len(filas) == 1 and leer_json(filas[0][1]) == pedido and leer_json(filas[0][2]) == resultado,
             "la fila tiene el pedido y el resultado completos, con json.dumps", error)

    mesa.crear_base()
    escribir("INSERT INTO encargos VALUES (2, 'Bruno', 'Ordená el depósito.')")
    mensajes, error = intentar(memoria.mensajes_de, 2)
    informar(coincide(mensajes, "Ordená el depósito.", []),
             "sin pasos, mensajes_de devuelve solo el mensaje de la persona", error)
    de_bruno = [(pide("a", "mirar", cajon="C1"), {"hay": "tornillos"}),
                (pide("b", "quemar"), {"error": "no existe la herramienta quemar"}),
                (pide("c", "contar"), 0)]
    de_nadia = [(pide("a", "mirar", cajon="C9"), {"hay": "nada"}), (pide("z", "contar"), 5)]
    for encargo, (p, r) in zip((2, 1, 2, 1, 2), (de_bruno[0], de_nadia[0], de_bruno[1], de_nadia[1], de_bruno[2])):
        escribir("INSERT INTO pasos (encargo, pedido, resultado) VALUES (?, ?, ?)",
                 encargo, json.dumps(p), json.dumps(r))
    mensajes, error = intentar(memoria.mensajes_de, 2)
    informar(coincide(mensajes, "Ordená el depósito.", de_bruno),
             "con tres pasos, rearma los siete mensajes en orden y sin los de otro encargo", error)


def comprobar_nota(memoria, mesa):
    mesa.crear_base()
    casos = [({"tema": "llave", "dato": "la tiene D'Angelo"}, "Nadia", "persona", "2026-12-15", "2027-01-14"),
             ({"tema": "turno", "dato": "de noche", "pertenece": "Todos", "origen": "base", "anotada": "2030-01-01",
               "vence": "2099-12-31"}, "Bruno", "modelo", "2026-06-15", "2026-07-15")]
    error = None
    for propuesta, persona, origen, hoy, _ in casos:
        _, nuevo = intentar(memoria.guardar_nota, dict(propuesta), pertenece=persona, origen=origen, hoy=hoy)
        error = error or nuevo
    filas = consultar("SELECT tema, dato, pertenece, origen, anotada, vence FROM notas WHERE id > 6 ORDER BY id")
    dos = len(filas) == 2 and len(consultar("SELECT id FROM notas")) == 8
    informar(dos and all(f[:2] == (c[0]["tema"], c[0]["dato"]) for f, c in zip(filas, casos)),
             "guardar_nota deja guardados el tema y el dato propuestos", error)
    informar(dos and all(f[2:4] == (c[1], c[2]) for f, c in zip(filas, casos)),
             "pertenece y origen los pone el programa, aunque la propuesta diga otra cosa", error)
    informar(dos and all(f[4:] == (c[3], c[4]) for f, c in zip(filas, casos)),
             "anotada es hoy y vence es 30 días después, aunque la propuesta diga otra cosa", error)


def comprobar_corte(corte):
    def correr(*partes):
        return subprocess.run([sys.executable, "-B", "correr.py", *partes], capture_output=True, timeout=60,
                              env={**os.environ, "PYTHONIOENCODING": "utf-8"}).returncode

    empezado = correr("empezar", str(corte)) == 1
    seguido = correr("seguir") == 0
    cuentas = [consultar(f"SELECT count(*) FROM {tabla}")[0][0] for tabla in ("tareas", "avisos", "pasos")]
    informar(empezado and seguido and cuentas == [1, 1, 3],
             f"si se corta después del paso {corte} y sigue, quedan una tarea, un aviso y tres pasos")


def comprobar_decisiones(decisiones):
    if not isinstance(decisiones, dict):
        informar(False, "decisiones.py tiene que tener el diccionario DECISIONES")
        return
    for numero, huella in HUELLAS.items():
        valor = decisiones.get(numero)
        if not (isinstance(valor, (tuple, list)) and len(valor) == 2 and all(isinstance(v, str) for v in valor)):
            informar(False, f"nota {numero}: tienen que ser dos textos, la decisión y el campo")
            continue
        decision, campo = (v.strip().lower() for v in valor)
        if not decision or not campo:
            informar(False, f"nota {numero}: falta decidir")
            continue
        if decision not in ("usar", "descartar") or campo not in ("pertenece", "vence", "origen", "anotada", "ninguno"):
            informar(False, f"nota {numero}: hay una palabra que no está entre las opciones")
            continue
        clave = hashlib.sha256(f"memoria-05|{numero}|{decision}|{campo}".encode()).hexdigest()[:12]
        informar(clave == huella, f"nota {numero}: la decisión y el campo")


def cargar(nombre):
    try:
        return importlib.import_module(nombre)
    except Exception as error:  # incluye los errores de escritura, como una sangría de más
        sys.exit(f"{nombre}.py no se puede cargar: {type(error).__name__}: {error}")


def principal():
    carpeta = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    for nombre in ("memoria.py", "decisiones.py"):
        if not (carpeta / nombre).is_file():
            sys.exit(f"No encuentro {nombre} en {carpeta}")
    antes = os.getcwd()
    with tempfile.TemporaryDirectory() as temporal:
        for nombre in ("mesa.py", "agente.py", "correr.py"):
            shutil.copy(LAB / "inicial" / nombre, temporal)
        for nombre in ("memoria.py", "decisiones.py"):
            shutil.copy(carpeta / nombre, temporal)
        os.chdir(temporal)
        try:
            sys.path.insert(0, temporal)
            mesa = cargar("mesa")
            mesa.crear_base()
            memoria = cargar("memoria")
            for nombre in ("anotar_paso", "mensajes_de", "guardar_nota"):
                if not callable(getattr(memoria, nombre, None)):
                    sys.exit(f"memoria.py no tiene la función {nombre}")
            print("El programa (partes 3 y 4)")
            comprobar_pasos(memoria, mesa)
            for corte in (1, 2, 3):
                comprobar_corte(corte)
            comprobar_nota(memoria, mesa)
            print("\nLas seis notas (parte 5)")
            comprobar_decisiones(getattr(cargar("decisiones"), "DECISIONES", None))
        finally:
            os.chdir(antes)
    if fallas:
        sys.exit(f"\n{fallas} de 16 para revisar.")
    print("\nTodo bien: 16 de 16.")


principal()
