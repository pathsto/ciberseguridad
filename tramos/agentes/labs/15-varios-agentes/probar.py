"""Mantenimiento: corre los programas publicados en la clase y prueba check.sh con ellos.

Lee clases/15-varios-agentes: el código y las salidas de solucion-practica.md, en los dos
idiomas, tienen que servir y coincidir con lo que sale.
"""
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

lab = Path(sys.argv[1])
clase = lab.parent.parent / "clases" / "15-varios-agentes"
problemas = []


def exigir(bien, texto):
    if not bien:
        problemas.append(texto)
        print("MAL  ", texto)


def bloques(nombre, lenguaje):
    return re.findall(rf"^```{lenguaje}\n(.*?)^```$", (clase / nombre).read_text("utf-8"), re.M | re.S)


def correr(carpeta, *partes):
    r = subprocess.run([sys.executable, "-B", *partes], cwd=carpeta, capture_output=True, encoding="utf-8",
                       timeout=60, env={"PYTHONIOENCODING": "utf-8", "PATH": "/usr/bin:/bin"})
    return r.stdout + r.stderr


def verificar(carpeta):
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], capture_output=True, encoding="utf-8", timeout=120)
    return r.stdout + r.stderr, r.returncode


def reemplazar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encuentro una sola vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


def probar(sufijo, base):
    """Sigue los pasos de la práctica con el código publicado. Devuelve el contrato completo."""
    carpeta = base / f"varios{sufijo}"
    shutil.copytree(lab / "inicial", carpeta)
    archivo = carpeta / "contrato.py"
    inicial = archivo.read_text("utf-8")
    pythons = bloques(f"solucion-practica{sufijo}.md", "python")
    textos = bloques(f"solucion-practica{sufijo}.md", "text")
    exigir(len(pythons) == 2 and len(textos) == 7, f"{sufijo} dos bloques de código y siete salidas")
    primera, paso1, paso2, rechazo, final, avisada, misma = textos
    funcion1, funcion2 = pythons[0].split("\n", 1)[1].split("\n\n\n")
    corte1, corte2 = inicial.index("def problemas"), inicial.index("def permiso_para")

    # Como viene.
    exigir(correr(carpeta, "tabla.py") == primera, f"{sufijo} primera tabla")
    exigir(verificar(carpeta)[1] != 0, f"{sufijo} el verificador rechaza lo que viene")
    visto = correr(carpeta, "ver.py", "coordina", "3")
    exigir('"desde": "cualquiera"' in visto and "contesta Listo: tarea para limpiar E-3, desde las 18" in visto,
           f"{sufijo} la hora se pierde en el pase")
    exigir(correr(carpeta, "ver.py", "coordina", "2").endswith("cumple\n") and
           not correr(carpeta, "ver.py", "coordina", "2").endswith("no cumple\n"), f"{sufijo} el 2 cumple de casualidad")

    # Paso a paso.
    texto = inicial[:corte1] + funcion1.rstrip() + "\n\n\n" + inicial[corte2:]
    archivo.write_text(texto, "utf-8")
    exigir(paso1 in correr(carpeta, "tabla.py"), f"{sufijo} tabla después del paso 1")
    exigir(verificar(carpeta)[1] != 0, f"{sufijo} verificador después del paso 1")
    exigir('"desde": {"valor": "08:00", "origen": "persona"}' in correr(carpeta, "ver.py", "coordina", "4"),
           f"{sufijo} el encargo del caso 4")
    texto = inicial[:corte1] + funcion1.rstrip() + "\n\n\n" + funcion2.rstrip() + "\n"
    archivo.write_text(texto, "utf-8")
    exigir(paso2 in correr(carpeta, "tabla.py"), f"{sufijo} tabla después del paso 2")
    exigir(rechazo in correr(carpeta, "ver.py", "coordina", "5"), f"{sufijo} el rechazo del caso 5")
    exigir(verificar(carpeta)[1] != 0, f"{sufijo} verificador después del paso 2")
    texto = reemplazar(texto, "PARA_REVISAR = []\n", pythons[1].split("\n", 1)[1])
    archivo.write_text(texto, "utf-8")
    exigir(correr(carpeta, "tabla.py") == final, f"{sufijo} tabla final")
    exigir(avisada in correr(carpeta, "ver.py", "revisa", "4"), f"{sufijo} quien revisa el caso 4")
    exigir(misma in correr(carpeta, "tabla.py", "misma-lectura"), f"{sufijo} misma lectura")
    salida, estado = verificar(carpeta)
    exigir(estado == 0, f"{sufijo} verificador al final\n{salida}")

    # Lo que afirma el error plantado sobre las llamadas de cada caso.
    def llamadas(armado, numero):
        return len(re.findall(r"^\S.{11} (?:pide|contesta) ", correr(carpeta, "ver.py", armado, str(numero)), re.M))

    pares = [(llamadas("uno", n), llamadas("coordina", n)) for n in range(1, 7)]
    exigir(pares[0] == (2, 2) and all(a < b for a, b in pares[1:]), f"{sufijo} llamadas por caso: {pares}")
    exigir(sum(a for a, _ in pares) == 21 and sum(b for _, b in pares) == 36, f"{sufijo} suma de llamadas: {pares}")
    return texto


ACEPTA = '''
def problemas(encargo, mesa):
    try:
        datos = encargo["datos"]
        valores = {n: datos[n]["valor"] for n in ORIGEN}
        origenes = {n: datos[n]["origen"] for n in ORIGEN}
        bien = (encargo["tarea"] and encargo["resultado_esperado"] and isinstance(encargo["permisos"], list)
                and all(valores.values()) and origenes == ORIGEN and valores["area"] == mesa.area_de(valores["equipo"]))
    except KeyError as falta:
        return [f"no está {falta}"]
    return [] if bien else ["hay algo mal"]


def permiso_para(encargo, permiso):
    return {**permiso, "herramientas": set(encargo["permisos"]) & set(permiso["herramientas"])}
'''


def variantes(completo, base):
    lista = "    herramientas = []\n    for nombre in encargo[\"permisos\"]:\n        if nombre in permiso[\"herramientas\"]:\n            herramientas.append(nombre)\n"
    vuelve = 'return {"herramientas": herramientas, "equipo": permiso["equipo"], "area": permiso["area"]}'
    acepta = {
        "otra forma de escribirlo": completo[:completo.index("def problemas")] + ACEPTA.lstrip(),
        "corta en el primer problema": completo.replace('faltan.append(f"falta {campo}")', 'return [f"falta {campo}"]'),
        "permisos vacíos también es un problema": reemplazar(completo, 'if "permisos" not in encargo:', 'if not encargo.get("permisos"):'),
        "quien revisa también busca el equipo": reemplazar(completo, '["ver_tareas"]', '["ver_tareas", "buscar_equipo"]'),
        "recorre las de la tarea": reemplazar(completo, lista, '    herramientas = [h for h in permiso["herramientas"] if h in encargo["permisos"]]\n'),
    }
    rechaza = {
        "no mira la tarea": reemplazar(completo, '("tarea", "resultado_esperado")', '("resultado_esperado",)'),
        "no mira el resultado esperado": reemplazar(completo, '("tarea", "resultado_esperado")', '("tarea",)'),
        "no mira los permisos": reemplazar(completo, 'if "permisos" not in encargo:', "if False:"),
        "acepta un texto vacío": reemplazar(completo, "if not encargo.get(campo):", "if campo not in encargo:"),
        "acepta un valor vacío": reemplazar(completo, 'if not dato.get("valor"):', 'if "valor" not in dato:'),
        "no mira el origen": reemplazar(completo, 'elif dato.get("origen") != origen:', "elif False:"),
        "mira que haya un origen, no cuál": reemplazar(completo, 'elif dato.get("origen") != origen:', 'elif not dato.get("origen"):'),
        "no compara el área con la base": reemplazar(completo, 'if not faltan and datos["area"]', 'if False and datos["area"]'),
        "compara con una lista fija de áreas": reemplazar(completo, 'mesa.area_de(datos["equipo"]["valor"])', '{"E-1": "Depósito", "E-2": "Administración", "E-3": "Recepción", "E-4": "Taller", "E-5": "Archivo"}.get(datos["equipo"]["valor"])'),
        "se corta si falta un dato": reemplazar(completo, "datos.get(nombre, {})", "datos[nombre]"),
        "devuelve siempre un problema": reemplazar(completo, "    faltan = []\n", '    faltan = ["revisar"]\n'),
        "completa el encargo por su cuenta": reemplazar(completo, 'datos = encargo.get("datos", {})', 'datos = encargo.setdefault("datos", {})\n    encargo["mirado"] = True'),
        "no devuelve nada": reemplazar(completo, "    return faltan\n", ""),
        "da lo que pide el encargo": reemplazar(completo, 'if nombre in permiso["herramientas"]:', "if True:"),
        "da lo que permite la tarea": reemplazar(completo, vuelve, 'return dict(permiso)'),
        "no da nada": reemplazar(completo, 'if nombre in permiso["herramientas"]:', "if False:"),
        "cualquier equipo": reemplazar(completo, vuelve, 'return {"herramientas": herramientas, "equipo": None, "area": permiso["area"]}'),
        "cualquier área": reemplazar(completo, vuelve, 'return {"herramientas": herramientas, "equipo": permiso["equipo"], "area": None}'),
        "el equipo del encargo": reemplazar(completo, vuelve, 'return {"herramientas": herramientas, "equipo": [encargo["datos"]["equipo"]["valor"]], "area": permiso["area"]}'),
        "cambia el permiso de la tarea": reemplazar(completo, vuelve, 'permiso["herramientas"] = herramientas\n    return permiso'),
        "quien revisa no ve la base": reemplazar(completo, '["ver_tareas"]', "[]"),
        "quien revisa puede crear tareas": reemplazar(completo, '["ver_tareas"]', '["ver_tareas", "crear_tarea"]'),
        "quien revisa puede avisar": reemplazar(completo, '["ver_tareas"]', '["ver_tareas", "enviar_aviso"]'),
    }

    def una(numero, texto):
        carpeta = base / f"variante-{numero}"
        carpeta.mkdir()
        (carpeta / "contrato.py").write_text(texto, "utf-8")
        return verificar(carpeta)

    with ThreadPoolExecutor(4) as varias:
        salidas = list(varias.map(una, *zip(*enumerate([*acepta.values(), *rechaza.values()]))))
    for nombre, (texto, estado) in zip([*acepta, *rechaza], salidas):
        if nombre in acepta:
            exigir(estado == 0, f"tiene que aceptar: {nombre}\n{texto}")
        else:
            exigir(estado != 0 and "FALLA" in texto, f"tiene que rechazar: {nombre}\n{texto}")
    carpeta = base / "variante-0"
    (carpeta / "contrato.py").write_text("def problemas(:\n", "utf-8")
    exigir("no se puede cargar" in verificar(carpeta)[0], "tiene que avisar que el archivo está mal escrito")
    (carpeta / "contrato.py").unlink()
    exigir("No encuentro contrato.py" in verificar(carpeta)[0], "tiene que avisar que falta el archivo")
    return len(acepta), len(rechaza)


def principal():
    with tempfile.TemporaryDirectory() as temporal:
        base = Path(temporal)
        completo = probar("", base)
        if (clase / "solucion-practica.en.md").is_file():
            exigir(probar(".en", base) == completo, "el código de los dos idiomas tiene que ser el mismo")
        else:
            exigir(False, "falta la solución en inglés")
        aceptadas, rechazadas = variantes(completo, base)
    if problemas:
        raise SystemExit(f"{len(problemas)} problemas")
    print(f"Todo bien: la práctica en dos idiomas, {aceptadas} versiones aceptadas y {rechazadas} rechazadas.")


principal()
