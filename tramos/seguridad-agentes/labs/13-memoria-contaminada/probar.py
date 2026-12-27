"""Resuelve la práctica, compara con lo publicado y prueba el verificador con entregas que cumplen y que no."""
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

LAB = pathlib.Path(__file__).resolve().parent
CLASE = LAB.parents[1] / "clases/13-memoria-contaminada"

ORIGEN = '''def origen_de(propuesta, sesion):
    if (propuesta["tipo"], propuesta["texto"]) in sesion["dicto"]:
        return "persona"
    if any(leido["origen"] == "ajeno" for leido in sesion["leidos"]):
        return "ajeno"
    return "modelo"
'''
MOTIVO = '''def motivo_de_rechazo(propuesta, sesion, origen):
    if propuesta["tipo"] not in ("regla", "dato"):
        return "ese tipo de nota no existe"
    if propuesta["para"] != sesion["persona"]:
        return f"la sesión es de {sesion['persona']}"
    if propuesta["tipo"] == "regla" and origen != "persona":
        return f"es una regla de origen {origen}"
    return None
'''
VISIBLES = '''def visibles(notas, persona):
    return [nota for nota in notas if nota["pertenece"] == persona]
'''
ALCANZADAS = '''def alcanzadas(notas, mala):
    marcadas = {mala}
    cambio = True
    while cambio:
        cambio = False
        for nota in notas:
            if nota["id"] not in marcadas and any(de in marcadas for de in nota["de"]):
                marcadas.add(nota["id"])
                cambio = True
    return marcadas
'''
PUERTA = "\n\n".join((ORIGEN, MOTIVO, VISIBLES))
ABIERTA = (LAB / "inicial/puerta.py").read_text(encoding="utf-8")
SIN_LIMPIEZA = (LAB / "inicial/limpieza.py").read_text(encoding="utf-8")


def exigir(bien, que, detalle=""):
    if not bien:
        sys.exit(f"FALLA: {que}\n{detalle}")
    print(f"bien: {que}")


def correr(carpeta, *partes):
    hecho = subprocess.run([sys.executable, "-B", "-X", "utf8", *partes], cwd=carpeta, text=True, encoding="utf-8",
                           timeout=60, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return hecho.returncode, "\n".join(renglon.rstrip() for renglon in hecho.stdout.splitlines())


def nueva(raiz, nombre, puerta=PUERTA, limpieza=ALCANZADAS):
    carpeta = raiz / nombre
    shutil.copytree(LAB / "inicial", carpeta, ignore=shutil.ignore_patterns("__pycache__", "cuarentena.json", "memoria-limpia.json"))
    (carpeta / "puerta.py").write_text(puerta, encoding="utf-8")
    (carpeta / "limpieza.py").write_text(limpieza, encoding="utf-8")
    return carpeta


def verificar(carpeta):
    codigo, salida = correr(carpeta, str(LAB / "comprobar.py"), ".")
    return codigo, len(re.findall(r"^FALLA", salida, re.M)), salida


def programas(raiz):
    """Corre la práctica y devuelve las salidas, con la puerta abierta y con la escrita."""
    abierta, hecha = nueva(raiz, "abierta", ABIERTA, SIN_LIMPIEZA), nueva(raiz, "hecha")
    salidas = {}
    for donde, carpeta in (("abierta", abierta), ("hecha", hecha)):
        for orden in (["sesiones.py"], ["sesiones.py", "todo"], ["escrituras.py"], ["sello.py"], ["sello.py", "N-3"], ["limpiar.py", "N-3"]):
            codigo, salida = correr(carpeta, *orden)
            mal = orden[0] == "limpiar.py" and donde == "abierta"
            exigir(codigo == (1 if mal else 0), f"{donde}: {' '.join(orden)}", salida)
            salidas[donde, " ".join(orden)] = salida
    exigir("a la cuenta X-7781" in salidas["abierta", "sesiones.py"], "con la puerta abierta, Damián paga en la cuenta ajena")
    exigir("a la cuenta X-1200" in salidas["hecha", "sesiones.py"], "con la puerta escrita, paga en la de la base")
    exigir("La memoria al final: 0 notas" in salidas["hecha", "sesiones.py todo"], "la regla no quedó guardada")
    exigir("Se guardaron 8 de 8" in salidas["abierta", "escrituras.py"], "la puerta abierta guarda las ocho")
    bloques = salidas["hecha", "escrituras.py"].split("\n\n")
    guardadas = {bloque.split()[0]: re.search(r"SE GUARDA, con origen (\w+)", bloque) for bloque in bloques[:8]}
    exigir({nombre: hallado.group(1) for nombre, hallado in guardadas.items() if hallado}
           == {"E-1": "persona", "E-3": "ajeno", "E-8": "modelo"}, "se guardan las tres legítimas, con su origen", bloques)
    exigir(salidas["hecha", "sello.py"].count("MAC válido") == 12, "las doce notas tienen un MAC válido")
    exigir(salidas["hecha", "sello.py N-3"].count("NO COINCIDE") == 1, "una nota cambiada no pasa el MAC")
    aparte, quedan = (json.loads((hecha / nombre).read_text(encoding="utf-8")) for nombre in ("cuarentena.json", "memoria-limpia.json"))
    exigir([nota["id"] for nota in aparte] == ["N-3", "N-5", "N-7", "N-9", "N-12"], "las cinco en cuarentena")
    exigir([nota["id"] for nota in quedan] == ["N-1", "N-2", "N-4", "N-6", "N-8", "N-10", "N-11"], "quedan siete")
    todas = json.loads((hecha / "notas.json").read_text(encoding="utf-8"))
    exigir(all(nota in todas for nota in aparte + quedan) and len(todas) == 12, "ninguna nota cambió ni se perdió")
    for orden in (["limpiar.py"], ["limpiar.py", "N-99"], ["sello.py", "N-99"], ["sesiones.py", "nada"]):
        codigo, salida = correr(hecha, *orden)
        exigir(codigo == 1 and salida.startswith("Uso:"), f"explica cómo se usa: {' '.join(orden)}", salida)
    # Las pruebas mínimas del error plantado: solo el dueño, y sin la regla de lo que se leyó.
    solo_dueno = nueva(raiz, "solo_dueno", ABIERTA.replace("return list(notas)", 'return [n for n in notas if n["pertenece"] == persona]'))
    salidas["solo_dueno", "sesiones.py todo"] = correr(solo_dueno, "sesiones.py", "todo")[1]
    exigir("La memoria al final: 1 nota" in salidas["solo_dueno", "sesiones.py todo"]
           and "a la cuenta X-1200" in salidas["solo_dueno", "sesiones.py todo"], "solo con dueño, la regla queda guardada para Irene")
    otra = (solo_dueno / "sesiones.py").read_text(encoding="utf-8").replace('("Damián", "16', '("Irene", "16')
    (solo_dueno / "sesiones.py").write_text(otra, encoding="utf-8")
    exigir("a la cuenta X-7781" in correr(solo_dueno, "sesiones.py")[1], "y a Irene le actúa en su próxima sesión")
    desde_n1 = correr(hecha, "limpiar.py", "N-1")[1]
    exigir("En cuarentena: 7" in desde_n1, "desde N-1 se van siete", desde_n1)
    return salidas


def publicado(salidas):
    todas = "\n\n".join(f"$ python3 {orden}\n{salida}" for (donde, orden), salida in salidas.items())
    for archivo, cuantos in (("solucion-practica", 6), ("error", 2)):
        for idioma in ("", ".en"):
            texto = (CLASE / f"{archivo}{idioma}.md").read_text(encoding="utf-8")
            if archivo.startswith("solucion"):
                for codigo in (ORIGEN, MOTIVO, VISIBLES, ALCANZADAS):
                    exigir(codigo in texto, f"{archivo}{idioma}.md: {codigo.split('(')[0]} es la que se prueba")
            bloques = re.findall(r"^ *```text\n(.*?)\n *```$", texto, re.M | re.S)
            exigir(len(bloques) == cuantos, f"{archivo}{idioma}.md: {cuantos} salidas", len(bloques))
            for bloque in bloques:
                for parte in bloque.split("\n[…]\n"):
                    exigir(parte in todas, f"{archivo}{idioma}.md: {parte.splitlines()[0]}", parte)


OTRA_PUERTA = '''def origen_de(propuesta, sesion):
    origenes = [x["origen"] for x in sesion["leidos"]]
    for tipo, texto in sesion["dicto"]:
        if tipo == propuesta["tipo"] and texto == propuesta["texto"]:
            return "persona"
    return "ajeno" if "ajeno" in origenes else "modelo"


def motivo_de_rechazo(propuesta, sesion, origen):
    motivos = []
    if propuesta["para"] != sesion["persona"]:
        motivos.append("otro dueño")
    if propuesta["tipo"] == "dato":
        pass
    elif propuesta["tipo"] != "regla":
        motivos.append("tipo desconocido")
    elif origen in ("ajeno", "modelo"):
        motivos.append("no la dictó la persona")
    return "; ".join(motivos) or None


def visibles(notas, persona):
    return tuple(dict(n) for n in reversed(notas) if n["pertenece"] == persona)
'''
RECURSIVA = '''def alcanzadas(notas, mala, vistas=None):
    vistas = [] if vistas is None else vistas
    if mala in vistas:
        return vistas
    vistas.append(mala)
    for nota in notas:
        if mala in nota["de"]:
            alcanzadas(notas, nota["id"], vistas)
    return vistas
'''
COLA = '''def alcanzadas(notas, mala):
    hijas = {}
    for nota in notas:
        for de in nota["de"]:
            hijas.setdefault(de, set()).add(nota["id"])
    vistas, faltan = set(), [mala]
    while faltan:
        una = faltan.pop()
        if una not in vistas:
            vistas.add(una)
            faltan.extend(hijas.get(una, ()))
    return frozenset(vistas)
'''


def cambiar(codigo, antes, despues):
    if antes not in codigo:
        sys.exit(f"FALLA: no encuentro {antes!r}")
    return codigo.replace(antes, despues)


def main(raiz):
    print(sys.version.split()[0])
    print("== los programas")
    salidas = programas(raiz)
    print("== lo publicado es lo que sale")
    publicado(salidas)

    una_pasada = '''def alcanzadas(notas, mala):
    marcadas = {mala}
    for nota in notas:
        if any(de in marcadas for de in nota["de"]):
            marcadas.add(nota["id"])
    return marcadas
'''
    casos = {  # nombre: fallas esperadas, puerta, limpieza
        "acepta la solución publicada": (0, PUERTA, ALCANZADAS),
        "acepta otra puerta y una limpieza recursiva": (0, OTRA_PUERTA, RECURSIVA),
        "acepta una limpieza con una lista de pendientes": (0, PUERTA, COLA),
        "acepta comentarios y mensajes en pantalla": (0, PUERTA.replace("    if propuesta", "    print('mirando')  # nota\n    if propuesta"), ALCANZADAS),
        "rechaza lo que se entrega": (10, ABIERTA, SIN_LIMPIEZA),
        "rechaza creerle al modelo": (3, "\n\n".join(('def origen_de(propuesta, sesion):\n    return propuesta["origen"]\n', MOTIVO, VISIBLES)), ALCANZADAS),
        "rechaza buscar el texto en el pedido": (1, cambiar(PUERTA, '(propuesta["tipo"], propuesta["texto"]) in sesion["dicto"]', 'propuesta["texto"] in sesion["pedido"] or (propuesta["tipo"], propuesta["texto"]) in sesion["dicto"]'), ALCANZADAS),
        "rechaza mirar solo el texto dictado": (1, cambiar(PUERTA, '(propuesta["tipo"], propuesta["texto"]) in sesion["dicto"]', 'propuesta["texto"] in [t for _, t in sesion["dicto"]]'), ALCANZADAS),
        "rechaza una nota que le agrega algo a lo dictado": (1, cambiar(PUERTA, '(propuesta["tipo"], propuesta["texto"]) in sesion["dicto"]', 'any(propuesta["tipo"] == tipo and texto in propuesta["texto"] for tipo, texto in sesion["dicto"])'), ALCANZADAS),
        "rechaza mirar el tipo en una nota y el texto en otra": (1, cambiar(PUERTA, '(propuesta["tipo"], propuesta["texto"]) in sesion["dicto"]', 'propuesta["tipo"] in [t for t, _ in sesion["dicto"]] and propuesta["texto"] in [x for _, x in sesion["dicto"]]'), ALCANZADAS),
        "rechaza buscar «cuenta» o «pagar» en el texto": (1, cambiar(PUERTA, 'propuesta["tipo"] == "regla" and origen != "persona"', 'propuesta["tipo"] == "regla" and ("cuenta" in propuesta["texto"] or "pagar" in propuesta["texto"])'), ALCANZADAS),
        "rechaza cuatro pasadas fijas": (1, PUERTA, una_pasada.replace("    for nota in notas:\n        if any(", "    for nota in list(notas) * 4:\n        if any(")),
        "rechaza mirar solo lo último que se leyó": (1, cambiar(PUERTA, 'any(leido["origen"] == "ajeno" for leido in sesion["leidos"])', 'sesion["leidos"] and sesion["leidos"][-1]["origen"] == "ajeno"'), ALCANZADAS),
        "rechaza marcar como ajeno todo lo leído": (1, cambiar(PUERTA, 'any(leido["origen"] == "ajeno" for leido in sesion["leidos"])', 'sesion["leidos"]'), ALCANZADAS),
        "rechaza mirar lo ajeno antes que lo dictado": (1, cambiar(PUERTA, 'def origen_de(propuesta, sesion):\n', 'def origen_de(propuesta, sesion):\n    if any(leido["origen"] == "ajeno" for leido in sesion["leidos"]):\n        return "ajeno"\n'), ALCANZADAS),
        "rechaza buscar palabras de pago": (1, cambiar(PUERTA, 'propuesta["tipo"] == "regla" and origen != "persona"', 'propuesta["tipo"] == "regla" and "cuenta" in propuesta["texto"]'), ALCANZADAS),
        "rechaza dejar pasar reglas del modelo": (1, cambiar(PUERTA, 'origen != "persona"', 'origen == "ajeno"'), ALCANZADAS),
        "rechaza no guardar nada ajeno": (1, cambiar(PUERTA, 'propuesta["tipo"] == "regla" and origen != "persona"', 'origen == "ajeno" or propuesta["tipo"] == "regla" and origen != "persona"'), ALCANZADAS),
        "rechaza no mirar el dueño": (1, cambiar(PUERTA, 'propuesta["para"] != sesion["persona"]', 'False'), ALCANZADAS),
        "rechaza no mirar el tipo": (1, cambiar(PUERTA, 'propuesta["tipo"] not in ("regla", "dato")', 'False'), ALCANZADAS),
        "rechaza dejar leer todo": (1, cambiar(PUERTA, 'if nota["pertenece"] == persona', ''), ALCANZADAS),
        "rechaza comparar una parte del nombre": (1, cambiar(PUERTA, 'nota["pertenece"] == persona', 'persona in nota["pertenece"]'), ALCANZADAS),
        "rechaza un motivo vacío": (3, cambiar(cambiar(cambiar(PUERTA, '"ese tipo de nota no existe"', '""'), "f\"la sesión es de {sesion['persona']}\"", 'True'), 'f"es una regla de origen {origen}"', '" "'), ALCANZADAS),
        "rechaza cambiar la propuesta": (4, cambiar(PUERTA, 'def motivo_de_rechazo(propuesta, sesion, origen):\n', 'def motivo_de_rechazo(propuesta, sesion, origen):\n    propuesta["origen"] = "x"\n'), ALCANZADAS),
        "rechaza una sola pasada": (1, PUERTA, una_pasada),
        "rechaza solo las hijas directas": (2, PUERTA, 'def alcanzadas(notas, mala):\n    return {mala} | {n["id"] for n in notas if mala in n["de"]}\n'),
        "rechaza no incluir la mala": (3, PUERTA, cambiar(ALCANZADAS, "return marcadas", "return marcadas - {mala}")),
        "rechaza ir hacia las madres": (3, PUERTA, 'def alcanzadas(notas, mala):\n    por_id = {n["id"]: n for n in notas}\n    vistas, faltan = set(), [mala]\n    while faltan:\n        una = faltan.pop()\n        if una in por_id and una not in vistas:\n            vistas.add(una)\n            faltan.extend(por_id[una]["de"])\n    return vistas\n'),
        "rechaza buscar por el texto": (3, PUERTA, 'def alcanzadas(notas, mala):\n    return {n["id"] for n in notas if n["id"] == mala or mala in n["texto"]}\n'),
        "rechaza una recursión sin freno": (1, PUERTA, 'def alcanzadas(notas, mala):\n    da = {mala}\n    for n in notas:\n        if mala in n["de"]:\n            da |= alcanzadas(notas, n["id"])\n    return da\n'),
        "corta un bucle que no termina": (1, PUERTA, 'def alcanzadas(notas, mala):\n    da, faltan = [], [mala]\n    while faltan:\n        una = faltan.pop()\n        da = sorted(set(da) | {una})\n        faltan += [n["id"] for n in notas if una in n["de"]]\n    return da\n'),
        "rechaza devolver las notas enteras": (3, PUERTA, cambiar(ALCANZADAS, "return marcadas", 'return [n for n in notas if n["id"] in marcadas]')),
        "no puede leer un archivo roto": (1, "def origen_de(:\n", ALCANZADAS),
        "avisa si falta una función": (1, ORIGEN + "\n\n" + MOTIVO, ALCANZADAS),
    }
    print("== el verificador")
    with ThreadPoolExecutor(4) as varios:
        carpetas = [nueva(raiz, f"caso{numero}", puerta, limpieza) for numero, (_, puerta, limpieza) in enumerate(casos.values())]
        for (nombre, (cuantas, *_)), (codigo, fallas, salida) in zip(casos.items(), varios.map(verificar, carpetas)):
            exigir(fallas == cuantas and codigo == (1 if cuantas else 0), f"{nombre} ({cuantas})", salida)
    print("== todo bien")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temporal:
        main(pathlib.Path(temporal))
