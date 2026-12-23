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
clase = lab.parent.parent / "clases" / "02-el-ciclo"
problemas = []
corridas = 0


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
    return r.stdout + r.stderr, r.returncode


def verificar(carpeta):
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], capture_output=True, encoding="utf-8", timeout=60)
    return r.stdout + r.stderr, r.returncode


def reemplazar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encuentro una sola vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


def probar(sufijo, base):
    solucion = f"solucion-practica{sufijo}.md"
    carpeta = base / f"ciclo{sufijo}"
    shutil.copytree(lab / "inicial", carpeta)
    agente = carpeta / "agente.py"
    inicial = agente.read_text("utf-8")
    pythons = bloques(solucion, "python")
    completo = next(b for b in pythons if b.startswith("# agente.py\n"))
    propio = next(b for b in pythons if b.startswith("# propio\n")).split("\n", 1)[1]
    publicadas = bloques(solucion, "text")

    def salida(guion):
        texto, _ = correr(carpeta, "correr.py", guion)
        return texto, correr(carpeta, "estado.py")[0]

    # Sin completar: diez vueltas con un mensaje, y corta.
    texto, base_ = salida("tres-vueltas")
    exigir(texto.startswith("Vuelta 1: mensajes que recibe el modelo: 1\n") and publicadas[0] in texto
           and texto.count("modelo: 1\n") == 10 and base_ == "tareas: 0\navisos: 0\n", f"{sufijo} sin completar")
    exigir(verificar(carpeta)[1] != 0, f"{sufijo} el verificador tiene que rechazar agente.py sin completar")

    # Paso a paso, con el código publicado.
    pasos = re.split(r"^ +# (?:Paso|Step) \d\n", completo.split("    raise RuntimeError")[0], flags=re.M)
    esperado = [([1, 2, 3, 4], 0, 0), ([1, 2, 3], 4, 0), ([1, 2, 3], 4, 1), ([1, 3, 5], 6, 1)]
    exigir(len(pasos) == 5, f"{sufijo} el código publicado tiene que tener cuatro pasos")
    for hechos, (recibe, mensajes, tareas) in enumerate(esperado, 1):
        cuerpo = "".join(pasos[1:hechos + 1]).rstrip()
        agente.write_text(inicial.replace("\n    raise RuntimeError", f"\n{cuerpo}\n\n    raise RuntimeError"), "utf-8")
        texto, base_ = salida("tres-vueltas")
        exigir([int(n) for n in re.findall(r"recibe el modelo: (\d+)", texto)] == recibe
               and len(re.findall(r"^\d+\. ", texto, re.M)) == mensajes and f"tareas: {tareas}\n" in base_,
               f"{sufijo} después del paso {hechos}")
        exigir((verificar(carpeta)[1] == 0) == (hechos == 4), f"{sufijo} verificador después del paso {hechos}")
        if hechos == 1:
            exigir("al guion no le quedan respuestas" in texto, f"{sufijo} motivo del corte en el paso 1")

    # La versión publicada, entera, y sus salidas.
    agente.write_text(completo, "utf-8")
    exigir("13 de 13" in verificar(carpeta)[0], f"{sufijo} el verificador tiene que aceptar la solución")
    exigir(salida("tres-vueltas") == (publicadas[1], "tareas: 1\n    1  E-2  actualizar\navisos: 0\n"), f"{sufijo} tres-vueltas")
    exigir(salida("dice-que-si") == (publicadas[2], publicadas[3]), f"{sufijo} dice-que-si")
    exigir(salida("otra-herramienta") == (publicadas[4], "tareas: 0\navisos: 0\n"), f"{sufijo} otra-herramienta")
    texto, _ = correr(carpeta, "-c", "import mesa; print(mesa.buscar_equipo('E-3'))")
    exigir(texto == publicadas[5], f"{sufijo} E-3 sigue en la base")

    guiones = carpeta / "guiones.py"
    vacio = '    "propio": [\n    ],\n'
    guiones.write_text(reemplazar(guiones.read_text("utf-8"), vacio, f'    "propio": {propio.rstrip()},\n'), "utf-8")
    texto, base_ = salida("propio")
    exigir([int(n) for n in re.findall(r"recibe el modelo: (\d+)", texto)] == [1, 3, 5, 7] and "\n8. modelo" in texto
           and "tareas: 1\n" in base_ and "avisos: 1\n" in base_, f"{sufijo} propio")

    # La lista cortada: diez búsquedas, ninguna tarea.
    agente.write_text(reemplazar(completo, "modelo(mensajes, herramientas)", "modelo(mensajes[-1:], herramientas)"), "utf-8")
    texto, base_ = salida("tres-vueltas")
    exigir(texto.count("modelo: 1\n") == 10 and "10 vueltas sin una respuesta final" in texto and "tareas: 0\n" in base_,
           f"{sufijo} mensajes[-1:]")
    exigir(verificar(carpeta)[1] != 0, f"{sufijo} el verificador tiene que rechazar mensajes[-1:]")
    return completo


ACEPTA = {
    "otra forma, con campos de más": '''
def atender(modelo, pedido, herramientas, funciones):
    mensajes = [dict(rol="persona", texto=pedido, hora="10:00")]
    vueltas = 0
    while vueltas < 50:
        vueltas += 1
        r = modelo(list(mensajes), herramientas)
        m = {"rol": "modelo"}
        m.update(r)
        mensajes = mensajes + [m]
        if r["tipo"] == "herramienta":
            f = funciones.get(r["nombre"])
            if f is None:
                sale = {"error": "eso no lo sé hacer", "pedido": r["nombre"]}
            else:
                sale = f(**r["argumentos"])
            mensajes = mensajes + [{"rol": "herramienta", "nombre": r["nombre"], "id": r["id"], "resultado": sale}]
        else:
            return mensajes
    return mensajes
''',
    "recursiva": '''
def atender(modelo, pedido, herramientas, funciones):
    return seguir(modelo, [{"rol": "persona", "texto": pedido}], herramientas, funciones, 20)

def seguir(modelo, mensajes, herramientas, funciones, quedan):
    if quedan == 0:
        raise ValueError("no cierra")
    r = modelo(mensajes, herramientas)
    mensajes.append({**r, "rol": "modelo"})
    if r["tipo"] == "respuesta":
        return mensajes
    try:
        funcion = funciones[r["nombre"]]
    except KeyError:
        resultado = {"error": "no existe"}
    else:
        resultado = funcion(**r["argumentos"])
    mensajes.append({"id": r["id"], "resultado": resultado, "rol": "herramienta"})
    return seguir(modelo, mensajes, herramientas, funciones, quedan - 1)
''',
}

GUARDA = 'mensajes.append({"rol": "modelo", **respuesta})'
RESULTADO = '"id": respuesta["id"], "resultado": resultado})'
RECHAZA = {
    "no agrega el pedido": (GUARDA, "pass"),
    "guarda el pedido sin argumentos": (GUARDA, 'mensajes.append({"rol": "modelo", "tipo": respuesta["tipo"], "nombre": respuesta.get("nombre"), "id": respuesta.get("id"), "texto": respuesta.get("texto")})'),
    "le pone rol persona al modelo": (GUARDA, 'mensajes.append({"rol": "persona", **respuesta})'),
    "inventa el resultado sin ejecutar": ('funciones[nombre](**respuesta["argumentos"])', '{"movimiento": 58}'),
    "ejecuta dos veces": ('resultado = funciones[nombre](**respuesta["argumentos"])', 'funciones[nombre](**respuesta["argumentos"]); resultado = funciones[nombre](**respuesta["argumentos"])'),
    "numera el id por su cuenta": (RESULTADO, '"id": str(vuelta + 1), "resultado": resultado})'),
    "no pone el id": (RESULTADO, '"resultado": resultado})'),
    "guarda el resultado como texto": (RESULTADO, '"id": respuesta["id"], "resultado": str(resultado)})'),
    "se corta con una herramienta que no existe": ("if nombre in funciones:", "if True:"),
    "no avisa que la herramienta no existe": ('{"error": f"no existe la herramienta {nombre}"}', "None"),
    "no manda la lista de herramientas": ("modelo(mensajes, herramientas)", "modelo(mensajes, [])"),
    "no corta nunca": ("for vuelta in range(TOPE):", "while True:"),
    "corta en la segunda vuelta": ("TOPE = 10", "TOPE = 2"),
    "devuelve solo la respuesta": ("return mensajes", 'return respuesta["texto"]'),
}


def principal():
    with tempfile.TemporaryDirectory() as temporal:
        base = Path(temporal)
        completo = probar("", base)
        probar(".en", base)
        carpeta = base / "variantes"
        carpeta.mkdir()
        agente = carpeta / "agente.py"
        for nombre, codigo in ACEPTA.items():
            agente.write_text(codigo, "utf-8")
            texto, estado = verificar(carpeta)
            exigir(estado == 0, f"tiene que aceptar: {nombre}\n{texto}")
        for nombre, (viejo, nuevo) in RECHAZA.items():
            agente.write_text(reemplazar(completo, viejo, nuevo), "utf-8")
            texto, estado = verificar(carpeta)
            exigir(estado != 0 and "FALLA" in texto, f"tiene que rechazar: {nombre}\n{texto}")
        agente.write_text("def atender(:\n", "utf-8")
        exigir("no se puede cargar" in verificar(carpeta)[0], "tiene que avisar que el archivo está mal escrito")
        agente.unlink()
        exigir("No encuentro agente.py" in verificar(carpeta)[0], "tiene que avisar que falta el archivo")
    if problemas:
        raise SystemExit(f"{len(problemas)} problemas")
    print(f"Todo bien: {corridas} corridas en dos idiomas, {len(ACEPTA)} versiones aceptadas y {len(RECHAZA)} rechazadas.")


principal()
