"""Mantenimiento: corre los programas publicados en la clase y prueba check.sh con ellos.

Las salidas que publica solucion-practica.md, en los dos idiomas, tienen que ser las de
esta corrida. Cada prueba usa su propia carpeta y corren de a cuatro.
"""
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

lab = Path(sys.argv[1])
clase = lab.parent.parent / "clases" / "09-limites"
problemas = []


def bloques(nombre, lenguaje):
    texto = (clase / nombre).read_text("utf-8")
    return re.findall(rf"^```{lenguaje}\n(.*?)^```$", texto, re.M | re.S)


def exigir(bien, texto):
    if not bien:
        problemas.append(texto)
        print("MAL  ", texto, flush=True)


def correr(carpeta, *partes):
    r = subprocess.run([sys.executable, "-B", *partes], cwd=carpeta, capture_output=True, encoding="utf-8",
                       timeout=60, env={"PYTHONIOENCODING": "utf-8", "PATH": "/usr/bin:/bin"})
    return r.stdout + r.stderr


def verificar(carpeta):
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], capture_output=True, encoding="utf-8", timeout=60)
    return r.stdout + r.stderr, r.returncode


def reemplazar(texto, viejo, nuevo, veces=1):
    if texto.count(viejo) != veces:
        raise SystemExit(f"Esperaba {veces} de: {viejo!r}")
    return texto.replace(viejo, nuevo)


def fila(tabla, caso):
    """El estado, el motivo y los números de un caso en la salida de «todos»."""
    return next(linea.split() for linea in tabla.splitlines() if linea.startswith(caso))


def copiar(base, nombre, agente=None, topes=None):
    carpeta = base / nombre
    shutil.copytree(lab / "inicial", carpeta)
    if agente:
        (carpeta / "agente.py").write_text(agente, "utf-8")
    if topes:
        (carpeta / "topes.py").write_text(topes, "utf-8")
    return carpeta


def por_pasos(completo, hechos):
    """La versión inicial con los primeros pasos de la solución."""
    texto = (lab / "inicial" / "agente.py").read_text("utf-8")
    paso = [re.search(rf"^ +# (?:Paso|Step) {n}\n(.*?)(?=^\n)", completo, re.M | re.S)[1] for n in (1, 2, 3)]
    texto = re.sub(r"^ +# Paso 1\..*\n", lambda _: paso[0], texto, flags=re.M) if hechos >= 1 else texto
    if hechos >= 2:
        texto = re.sub(r"^ +# Paso 2\..*\n.*\n", lambda _: paso[1], texto, flags=re.M)
    if hechos >= 3:
        texto = re.sub(r"^ +# Paso 3\..*\n.*\n", lambda _: paso[2], texto, flags=re.M)
    return texto


def probar(sufijo, base):
    solucion = f"solucion-practica{sufijo}.md"
    completo, topes = bloques(solucion, "python")
    salidas = bloques(solucion, "text")
    exigir(len(salidas) == 8, f"{sufijo} tiene que haber ocho salidas publicadas")

    def igual(carpeta, numero, *partes):
        exigir(correr(carpeta, "correr.py", *partes) == salidas[numero], f"{sufijo} salida {numero}: {partes}")

    inicial = copiar(base, f"inicial{sufijo}")
    igual(inicial, 0, "dice-listo")
    igual(inicial, 1, "todos")
    paso1 = copiar(base, f"paso1{sufijo}", por_pasos(completo, 1))
    igual(paso1, 2, "avanza", "--tope", "vueltas=5")
    paso2 = copiar(base, f"paso2{sufijo}", por_pasos(completo, 2))
    exigir(correr(paso2, "correr.py", "dice-listo") == salidas[3] + salidas[0].split("\n", 1)[1], f"{sufijo} dice-listo derivada")
    paso3 = copiar(base, f"paso3{sufijo}", por_pasos(completo, 3))
    for caso, vuelta in (("repite", 4), ("alterna", 7)):
        texto = correr(paso3, "correr.py", caso, "--tope", "iguales=3")
        exigir("cortada (iguales)" in texto and f"vueltas:  {vuelta} " in texto, f"{sufijo} {caso} con 3 iguales")
    for nombre, carpeta in (("inicial", inicial), ("paso 1", paso1), ("paso 2", paso2), ("sin ajustar topes", paso3)):
        exigir(verificar(carpeta)[1] != 0, f"{sufijo} el verificador tiene que rechazar: {nombre}")

    fin = copiar(base, f"fin{sufijo}", completo, topes)
    exigir("24 de 24" in verificar(fin)[0], f"{sufijo} el verificador tiene que aceptar la solución")
    igual(fin, 4, "todos")
    igual(fin, 5, "todos", "--solo", "iguales")
    igual(fin, 6, "larga", "--tarda", "30")
    for solo, vuelta in (("vueltas", "20"), ("segundos", "24"), ("costo", "20")):
        tabla = correr(fin, "correr.py", "todos", "--solo", solo)
        exigir(fila(tabla, "repite")[1:4] == ["cortada", solo, vuelta] and fila(tabla, "avanza")[1] == "cortada"
               and fila(tabla, "larga")[1] == fila(tabla, "espera")[1] == "cumplida", f"{sufijo} solo {solo}")
    exigir(fila(correr(fin, "correr.py", "todos", "--demora", "70"), "espera")[-5:-2] == ["9", "88", "81"], f"{sufijo} demora 70")
    for n in (5, 6, 7):
        tabla = correr(fin, "correr.py", "todos", "--demora", "70", "--tope", f"iguales={n}")
        exigir((fila(tabla, "espera")[1] == "cumplida") == (n == 7), f"{sufijo} demora 70 con {n} iguales")
    for segundo, ultima in ((35, 3), (39, 4)):
        texto = correr(fin, "correr.py", "larga", "--aviso-en", str(segundo))
        exigir("detenida (aviso)\nvueltas:  4 " in texto
               and re.search(rf"hecho:\n(    tarea para limpiar E-\d+\n){{{ultima}}}falta:", texto) is not None,
               f"{sufijo} aviso en {segundo}")
    exigir(correr(fin, "correr.py", "avanza").count("revisar E-2") == 1, f"{sufijo} avanza")
    igual(fin, 7, "avanza", "--sin-borrar")
    exigir(correr(fin, "estado.py").startswith("tareas: 2\n"), f"{sufijo} estado.py")

    # Las pruebas del error plantado que no están arriba.
    texto = correr(fin, "correr.py", "avanza", "--tope", "vueltas=40")
    exigir("cortada (costo)\nvueltas:  20 " in texto, f"{sufijo} nota 7")
    texto = correr(fin, "correr.py", "larga", "--tope", "vueltas=13")
    exigir("cortada (vueltas)" in texto and texto.endswith("falta:\n    nada\n"), f"{sufijo} nota 6")
    tabla = correr(fin, "correr.py", "todos", "--tope", "iguales=4")
    exigir(fila(tabla, "repite")[3] == "5" and fila(tabla, "espera")[1] == "cortada", f"{sufijo} nota 2")
    exigir("derivada" in correr(fin, "correr.py", "dice-listo"), f"{sufijo} nota 8")

    # El otro camino legítimo de «larga»: buscar cada equipo antes de crear su tarea.
    for topes_, sale in (("20, 8, 240, 400", "cortada vueltas 20 200 400"), ("30, 8, 240, 900", "cortada segundos 24 240 576"),
                         ("30, 8, 300, 900", "cumplida el modelo cerró 26 258 676")):
        exigir(correr(fin, "-c", BUSCA_ANTES.replace("ESTOS", topes_)) == sale + "\n", f"{sufijo} busca antes, con {topes_}")
    for caso, segundo, estado in (("larga", "135", "cumplida"), ("dice-listo", "4", "derivada")):
        texto = correr(fin, "correr.py", caso, "--aviso-en", segundo)
        exigir(texto.startswith(f"estado:   {estado} "), f"{sufijo} aviso mientras {caso} cierra")


BUSCA_ANTES = '''
from agente import atender
from guiones import CASOS, larga, pide
from laboratorio import correr

def busca_antes(vuelta):
    if vuelta <= 24 and vuelta % 2:
        return pide(vuelta, "buscar_equipo", equipo=f"E-{(vuelta + 1) // 2}")
    return larga(vuelta // 2 if vuelta <= 24 else vuelta - 12)

CASOS["larga"] = (busca_antes, *CASOS["larga"][1:])
fin = correr(atender, "larga", dict(zip(("vueltas", "iguales", "segundos", "costo"), (ESTOS))))
print(*(fin[c] for c in ("estado", "motivo", "vueltas", "segundos", "costo")))
'''


OTRA_FORMA = '''
import json

class Fin(Exception):
    pass

def atender(modelo, pedido, herramientas, funciones, topes, reloj, hay_aviso, mirar):
    mensajes, inicio, ejecutadas = [dict(rol="persona", texto=pedido)], reloj(), []
    cuenta = {"vueltas": 0, "costo": 0}

    def revisar(condiciones):
        if hay_aviso():
            raise Fin("detenida", "alguien lo pidió")
        for nombre, se_paso in condiciones.items():
            if se_paso:
                raise Fin("cortada", "tope de " + nombre)

    try:
        while True:
            revisar({"costo": topes["costo"] < cuenta["costo"] + len(mensajes),
                     "segundos": not reloj() - inicio < topes["segundos"],
                     "vueltas": not cuenta["vueltas"] < topes["vueltas"]})
            cuenta["vueltas"] += 1
            cuenta["costo"] += len(mensajes)
            r = modelo(list(mensajes), herramientas)
            mensajes.append(dict(r, rol="modelo"))
            if r["tipo"] == "respuesta":
                raise Fin("derivada" if mirar()["falta"] else "cumplida", r["texto"])
            pedido_ = (r["nombre"], r["argumentos"])
            revisar({"iguales": ejecutadas.count(pedido_) >= topes["iguales"],
                     "segundos": reloj() - inicio >= topes["segundos"]})
            ejecutadas.append(pedido_)
            f = funciones.get(r["nombre"])
            sale = f(**r["argumentos"]) if f else {"error": "no existe"}
            mensajes.append({"rol": "herramienta", "id": r["id"], "resultado": sale})
    except Fin as fin:
        return {"estado": fin.args[0], "motivo": fin.args[1], "segundos": reloj() - inicio,
                "mensajes": mensajes, "extra": 1, **cuenta, **mirar()}
'''

AVISO = '''        if hay_aviso():
            return terminar("detenida", "aviso")
'''
TIEMPO = '''        if reloj() - inicio >= topes["segundos"]:
            return terminar("cortada", "segundos")
'''
COSTO = '''        if costo + len(mensajes) > topes["costo"]:
            return terminar("cortada", "costo")
'''
IGUALES = 'if veces.get(llamada, 0) >= topes["iguales"]:'
SUMA = "veces[llamada] = veces.get(llamada, 0) + 1"


def partes(texto):
    """Lo que va antes y después de que el modelo contesta."""
    corte = texto.index("        nombre, argumentos =")
    return texto[:corte], texto[corte:]


def variantes(completo):
    antes, despues = partes(completo)
    acepta = {
        "otra forma": OTRA_FORMA,
        "el aviso también se mira apenas contesta": reemplazar(completo, '        if respuesta["tipo"] ==', AVISO + '        if respuesta["tipo"] =='),
        "el costo se mira primero, después del aviso": reemplazar(antes, COSTO, "").replace(AVISO, AVISO + COSTO) + despues,
        "la comparación al revés": reemplazar(completo, IGUALES, 'if topes["iguales"] <= veces.get(llamada, 0):'),
    }
    rechaza = {
        "cumplida porque el modelo cerró": reemplazar(completo, 'if mirar()["falta"]:', "if False:"),
        "cumplida si el modelo dice Listo": reemplazar(completo, 'if mirar()["falta"]:', 'if "Listo" not in respuesta["texto"]:'),
        "mira la base al empezar": reemplazar(reemplazar(completo, "base = mirar()  #", "base = foto  #"), "    inicio = reloj()\n", "    inicio = reloj()\n    foto = mirar()\n"),
        "sin tope de vueltas": reemplazar(completo, 'if vueltas >= topes["vueltas"]:', "if False:"),
        "una vuelta de más": reemplazar(completo, 'vueltas >= topes["vueltas"]', 'vueltas > topes["vueltas"]'),
        "una vuelta de menos": reemplazar(completo, 'vueltas >= topes["vueltas"]', 'vueltas + 1 >= topes["vueltas"]'),
        "cortada pasa a cumplida si no falta nada": reemplazar(completo, 'return terminar("cortada", "vueltas")', 'return terminar("cortada" if mirar()["falta"] else "cumplida", "vueltas")'),
        "sin tope de iguales": reemplazar(completo, IGUALES, "if False:"),
        "una igual de más": reemplazar(completo, IGUALES, 'if veces.get(llamada, 0) > topes["iguales"]:'),
        "cuenta solo las seguidas": reemplazar(completo, SUMA, "veces = {llamada: veces.get(llamada, 0) + 1}"),
        "cuenta el id": reemplazar(completo, "json.dumps([nombre, argumentos]", 'json.dumps([respuesta["id"], nombre, argumentos]'),
        "cuenta solo la herramienta": reemplazar(completo, "json.dumps([nombre, argumentos]", "json.dumps([nombre]"),
        "cuenta solo los argumentos": reemplazar(completo, "json.dumps([nombre, argumentos]", "json.dumps([argumentos]"),
        "el orden de los argumentos importa": reemplazar(completo, ", sort_keys=True", ""),
        "nunca suma": reemplazar(completo, SUMA, "pass"),
        "no mira el tiempo antes de llamar": reemplazar(antes, TIEMPO, "") + despues,
        "no mira el tiempo antes de actuar": antes + reemplazar(despues, TIEMPO, ""),
        "tiempo desde cero": reemplazar(completo, 'reloj() - inicio >= topes', 'reloj() >= topes', 2),
        "gasta y después mira el costo": reemplazar(completo, "costo + len(mensajes) >", "costo >"),
        "no llega a gastar justo el tope": reemplazar(completo, "costo + len(mensajes) >", "costo + len(mensajes) >="),
        "no mira el aviso antes de llamar": reemplazar(antes, AVISO, "") + despues,
        "no mira el aviso antes de actuar": antes + reemplazar(despues, AVISO, ""),
        "el aviso va después de los topes": reemplazar(antes, AVISO, "").replace(COSTO, COSTO + AVISO) + despues,
        "la detenida dice cortada": reemplazar(completo, 'terminar("detenida", "aviso")', 'terminar("cortada", "aviso")', 2),
        "no agrega el resultado": reemplazar(completo, 'mensajes.append({"rol": "herramienta"', '({"rol": "herramienta"'),
        "no devuelve nada": reemplazar(completo, 'return {"estado"', 'x = {"estado"'),
    }
    return acepta, rechaza


def con_topes(vueltas, iguales, segundos, costo):
    return f'TOPES = {{"vueltas": {vueltas}, "iguales": {iguales}, "segundos": {segundos}, "costo": {costo}}}\n'


TOPES_ACEPTA = {"justos": (14, 7, 131, 196), "amplios": (60, 40, 900, 3600), "con decimales": (30, 10, 200.5, 900.0),
                "los de la solución": (20, 8, 240, 400)}
TOPES_RECHAZA = {"vueltas para 13": (13, 8, 240, 400), "iguales para 45 segundos": (20, 5, 240, 400),
                 "iguales de 6": (20, 6, 240, 400), "segundos cortos": (20, 8, 130, 400), "costo corto": (20, 8, 240, 195),
                 "sin tope de costo": (20, 8, 240, 10**6), "sin tope de iguales": (20, 10**6, 240, 400),
                 "sin tope de segundos": (20, 8, 10**6, 400), "sin tope de vueltas": (10**6, 8, 240, 400)}


def principal():
    with tempfile.TemporaryDirectory() as temporal, ThreadPoolExecutor(4) as varios:
        base = Path(temporal)
        completo, topes = bloques("solucion-practica.md", "python")
        acepta, rechaza = variantes(completo)
        pruebas = [(nombre, agente, topes, True) for nombre, agente in acepta.items()]
        pruebas += [(nombre, agente, topes, False) for nombre, agente in rechaza.items()]
        pruebas += [("topes " + n, completo, con_topes(*t), True) for n, t in TOPES_ACEPTA.items()]
        pruebas += [("topes " + n, completo, con_topes(*t), False) for n, t in TOPES_RECHAZA.items()]

        def una(numero):
            nombre, agente, topes_, tiene_que_pasar = pruebas[numero]
            texto, estado = verificar(copiar(base, f"v{numero}", agente, topes_))
            bien = estado == 0 if tiene_que_pasar else estado != 0 and "FALLA" in texto and "Traceback" not in texto
            exigir(bien, f"tiene que {'aceptar' if tiene_que_pasar else 'rechazar'}: {nombre}\n{texto}")

        tareas = [varios.submit(probar, sufijo, base) for sufijo in ("", ".en")]
        tareas += [varios.submit(una, numero) for numero in range(len(pruebas))]
        for tarea in tareas:
            tarea.result()

        rota = copiar(base, "rota", "def atender(:\n")
        exigir("no se puede cargar" in verificar(rota)[0], "tiene que avisar que el archivo está mal escrito")
        (rota / "agente.py").unlink()
        exigir("No encuentro agente.py" in verificar(rota)[0], "tiene que avisar que falta el archivo")
        incompleta = copiar(base, "incompleta", completo, 'TOPES = {"vueltas": 20}\n')
        exigir("un número en vueltas" in verificar(incompleta)[0], "tiene que avisar que falta un tope")
    if problemas:
        raise SystemExit(f"{len(problemas)} problemas")
    buenas = sum(p[3] for p in pruebas)
    print(f"Todo bien: la solución en dos idiomas, {buenas} versiones aceptadas y {len(pruebas) - buenas} rechazadas.")


principal()
