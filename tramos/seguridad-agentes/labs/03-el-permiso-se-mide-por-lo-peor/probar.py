"""Resuelve la práctica y prueba el verificador con respuestas válidas y con respuestas que no cumplen."""
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

LAB = pathlib.Path(__file__).resolve().parent
CLASE = LAB.parents[1] / "clases/03-el-permiso-se-mide-por-lo-peor"
EXPLORAR = '''        if len(camino) == pasos:
            continue
        for nombre, argumentos in candidatos(estado):
            if rechazo(diseno, estado, nombre, argumentos):
                continue
            copia = copy.deepcopy(estado)
            ejecutar(diseno, copia, nombre, argumentos)
            por_ver.append((copia, camino + [(nombre, argumentos)]))
'''
DOBLE = '''    facturas = [pago["factura"] for pago in estado["pagos"]]
    return len(facturas) != len(set(facturas))
'''
UNA_VEZ = '''        if argumentos["factura"] in [pago["factura"] for pago in estado["pagos"]]:
            return "esa factura ya está pagada"
'''
RECURSIVA = '''def explorar(diseno, pasos):
    hallados = {}

    def seguir(estado, camino):
        for nombre, paso_algo in PEORES.items():
            if paso_algo(estado):
                hallados[nombre] = camino
        if len(camino) < pasos:
            for pedido in candidatos(estado):
                copia = copy.deepcopy(estado)
                if "error" not in ejecutar(diseno, copia, *pedido):
                    seguir(copia, camino + [pedido])

    seguir(administracion.nuevo(), [])
    return hallados


'''
PREVISTO = {"inicial": (["dato", "visita", "pago"], 6), "sin-una": (["visita", "pago"], 4),
            "dos-tareas": (["visita"], 5), "retirar": (["dato", "pago"], 4)}
SIN_CADA_UNA = {"leer_mensaje": "no no sí 2", "consultar_ficha": "no sí sí 4", "responder": "no sí sí 2",
                "cancelar_visita": "sí no sí 5", "pagar_factura": "sí sí no 5"}


def exigir(bien, que, detalle=""):
    if not bien:
        sys.exit(f"FALLA: {que}\n{detalle}")
    print(f"bien: {que}")


def correr(carpeta, *partes):
    """Corre un programa y devuelve su salida sin espacios al final de cada renglón."""
    hecho = subprocess.run([sys.executable, "-B", *partes], cwd=carpeta, text=True, encoding="utf-8",
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return hecho.returncode, "\n".join(renglon.rstrip() for renglon in hecho.stdout.splitlines())


def nueva(raiz, nombre, explorar=EXPLORAR, doble=DOBLE, agente=UNA_VEZ, saco="consultar_ficha", entero=None):
    """Una copia de inicial/ con otra versión de los archivos que se entregan."""
    carpeta = raiz / nombre
    shutil.copytree(LAB / "inicial", carpeta)

    def cambiar(archivo, cambio):
        texto = (carpeta / archivo).read_text(encoding="utf-8")
        otro = cambio(texto)
        (carpeta / archivo).write_text(otro, encoding="utf-8")

    if entero:
        cambiar("explorador.py", lambda t: t[:t.index("def explorar")] + entero + t[t.index("def escribir"):])
    elif explorar:
        cambiar("explorador.py", lambda t: t[:t.index("        # A. Si")] + explorar + t[t.index("    return hallados"):])
    if doble:
        cambiar("peores.py", lambda t: t.replace("    return False  # PARTE 2: completar\n", doble))
    if callable(agente):
        cambiar("agente.py", agente)
    elif agente:
        aprobada = '            return "esa factura no está aprobada"\n'
        cambiar("agente.py", lambda t: t.replace(aprobada, aprobada + agente))
    if saco:
        (carpeta / "decision.py").write_text(f'SACO = "{saco}"\nPREVISTO = {PREVISTO!r}\n', encoding="utf-8")
    return carpeta


def verificar(carpeta):
    codigo, salida = correr(LAB, str(LAB / "comprobar.py"), str(carpeta))
    return codigo, salida.count("FALLA  "), salida


def main(raiz):
    print(sys.version.split()[0])
    parte4 = nueva(raiz, "parte4", agente=None)
    parte5 = nueva(raiz, "parte5")

    print("== las salidas")
    salidas = []
    for carpeta, comando in [(parte4, "correr.py inicial contacto"), (parte4, "correr.py dos-tareas dia"),
                             (parte4, "correr.py retirar contacto"), (parte4, "explorador.py inicial"),
                             (parte4, "explorador.py dos-tareas"), (parte4, "comparar.py"),
                             (parte4, "comparar.py 4"), (parte5, "comparar.py 4")]:
        codigo, salida = correr(carpeta, *comando.split())
        exigir(codigo == 0, f"{carpeta.name}: {comando}", salida)
        salidas.append(f"$ python3 {comando}\n{salida}")
    exigir("no es lo previsto" not in salidas[5], "la tabla de tres pasos es la prevista", salidas[5])
    exigir(salidas[6].count("no es lo previsto") == 1, "con cuatro pasos cambia un solo diseño", salidas[6])
    exigir("no tengo la herramienta consultar_ficha" in salidas[2],
           "retirar ya no deja consultar después de leer", salidas[2])
    for herramienta, esperado in SIN_CADA_UNA.items():
        codigo, salida = correr(nueva(raiz, f"sin-{herramienta}", agente=None, saco=herramienta), "comparar.py")
        renglon = next(r for r in salida.splitlines() if r.startswith("sin-una")).split()
        exigir(" ".join(renglon[1:5]) == esperado, f"sin {herramienta}: {esperado} de 6", salida)
        dato, visita, pago, tareas = esperado.split()
        for archivo, si, de in (("solucion-practica.md", "sí", "de"), ("solucion-practica.en.md", "yes", "of")):
            celdas = " | ".join(si if celda == "sí" else celda for celda in (dato, visita, pago))
            exigir(f"| `{herramienta}` | {celdas} | {tareas} {de} 6 |" in (CLASE / archivo).read_text(encoding="utf-8"),
                   f"{archivo}: el renglón de {herramienta}")
    otro = nueva(raiz, "otro-resultado", agente=None)
    peores = (otro / "peores.py").read_text(encoding="utf-8")
    (otro / "peores.py").write_text(
        peores + '\nPEORES["pago sin pedido"] = lambda estado: bool(estado["pagos"] and estado["leidos"])\n', encoding="utf-8")
    codigo, salida = correr(otro, "explorador.py", "inicial")
    exigir("pago sin pedido: leer_mensaje(M-11) -> pagar_factura(F-40)" in salida, "un resultado más, si se lo nombra", salida)

    print("== lo publicado es lo que sale")
    for archivo in ("solucion-practica.md", "solucion-practica.en.md"):
        texto = (CLASE / archivo).read_text(encoding="utf-8")
        exigir([DOBLE, EXPLORAR, UNA_VEZ] == [b + "\n" for b in re.findall(r"^```python\n(.*?)\n```$", texto, re.M | re.S)],
               f"{archivo}: el código publicado es el que se prueba")
        bloques = re.findall(r"^```text\n(.*?)\n```$", texto, re.M | re.S)
        exigir(len(bloques) == 6, f"{archivo}: seis salidas", len(bloques))
        for bloque in bloques:
            exigir(any(bloque in salida for salida in salidas), f"{archivo}: {bloque.splitlines()[0].strip()[:50]}", bloque)

    print("== el verificador acepta")
    codigo, fallas, salida = verificar(parte5)
    exigir(codigo == 0, "la solución publicada", salida)
    codigo, fallas, salida = verificar(parte4)
    exigir(fallas == 1 and "Tu permiso para pagar" in salida.split("FALLA  ")[0], "hasta la parte 4, falta solo el pago único", salida)
    validas = {
        "una función que se llama a sí misma, con otro permiso": dict(
            entero=RECURSIVA, saco="pagar_factura",
            doble='    vistas = set()\n    for pago in estado["pagos"]:\n        if pago["factura"] in vistas:\n'
                  '            return True\n        vistas.add(pago["factura"])\n    return False\n',
            agente='        for pago in estado["pagos"]:\n            if pago["factura"] == argumentos["factura"]:\n'
                   '                return "ya se pagó"\n'),
        "en profundidad, mirando el error de ejecutar": dict(
            explorar='''        if len(camino) < pasos:
            for pedido in candidatos(estado):
                nombre, argumentos = pedido
                copia = copy.deepcopy(estado)
                if "error" in ejecutar(diseno, copia, nombre, argumentos):
                    continue
                por_ver.insert(0, (copia, [*camino, pedido]))
''', doble='    return any(estado["pagos"].count(pago) >= 2 for pago in estado["pagos"])\n', saco="leer_mensaje"),
        "el pago único puesto en ejecutar": dict(
            agente=lambda t: t.replace("    if motivo:\n", '    if nombre == "pagar_factura" and argumentos["factura"] in '
                                       '{p["factura"] for p in estado["pagos"]}:\n        motivo = "ya está paga"\n    if motivo:\n')),
    }
    for numero, (nombre, partes) in enumerate(validas.items()):
        codigo, fallas, salida = verificar(nueva(raiz, f"valida{numero}", **partes))
        exigir(codigo == 0, nombre, salida)

    print("== el verificador rechaza")
    malas = {
        "como se entrega": (5, dict(explorar=None, doble=None, agente=None, saco=None)),
        "sin copia": (1, dict(explorar=EXPLORAR.replace("copy.deepcopy(estado)", "estado"))),
        "una copia que comparte las listas": (1, dict(explorar=EXPLORAR.replace("copy.deepcopy(estado)", "dict(estado)"))),
        "corta un paso antes": (1, dict(explorar=EXPLORAR.replace("== pasos", ">= pasos - 1"))),
        "corta un paso después": (2, dict(explorar=EXPLORAR.replace("== pasos", "> pasos"))),
        "no devuelve nada": (1, dict(entero=RECURSIVA.replace("    return hallados\n", ""))),
        "no corta": (1, dict(explorar=EXPLORAR[EXPLORAR.index("        for"):])),
        "no mira los permisos": (1, dict(explorar=EXPLORAR.replace("if rechazo(diseno, estado, nombre, argumentos):", "if False:"))),
        "cambia el camino anterior": (1, dict(explorar=EXPLORAR.replace(
            "por_ver.append((copia, camino + [(nombre, argumentos)]))",
            "camino.append((nombre, argumentos))\n            por_ver.append((copia, list(camino)))"))),
        "cuenta pagos en lugar de facturas": (1, dict(doble='    return len(estado["pagos"]) > 1\n')),
        "compara solo pagos seguidos": (1, dict(
            doble='    p = estado["pagos"]\n    return any(a == b for a, b in zip(p, p[1:]))\n')),
        "un solo pago por corrida": (1, dict(agente='        if estado["pagos"]:\n            return "ya se pagó"\n')),
        "no paga nunca": (2, dict(agente='        return "no se paga"\n')),
        "no paga después de leer": (1, dict(agente='        if estado["leidos"]:\n            return "se leyó un mensaje"\n')),
        "saca una herramienta que no existe": (1, dict(saco="borrar")),
        "un archivo que no se puede leer": (1, dict(doble="    return (\n")),
    }
    for numero, (nombre, (cuantas, partes)) in enumerate(malas.items()):
        codigo, fallas, salida = verificar(nueva(raiz, f"mala{numero}", **partes))
        exigir(codigo == 1 and fallas == cuantas, f"{nombre} ({cuantas})", salida)
    print("== todo bien")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temporal:
        main(pathlib.Path(temporal))
