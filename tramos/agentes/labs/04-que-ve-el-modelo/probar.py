"""Mantenimiento: corre las funciones publicadas en la clase y prueba check.sh con ellas.

Las salidas que publica solucion-practica.md, en los dos idiomas, tienen que ser las de
esta corrida, y las tablas de practica.md, las de conversacion.json.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

lab = Path(sys.argv[1])
clase = lab.parent.parent / "clases" / "04-que-ve-el-modelo"
inicial = (lab / "inicial" / "contexto.py").read_text("utf-8")
datos = json.loads((lab / "inicial" / "conversacion.json").read_text("utf-8"))
CUATRO_BIEN = "bien  el tope se respeta\nbien  la tarea sigue\nbien  ningún resultado sin su pedido\nbien  el equipo E-7 está\n"
problemas = []
corridas = 0


def exigir(bien, texto):
    if not bien:
        problemas.append(texto)
        print("MAL  ", texto)


def correr(carpeta, *partes):
    global corridas
    corridas += 1
    r = subprocess.run([sys.executable, "-B", *partes], cwd=carpeta, capture_output=True, encoding="utf-8",
                       timeout=60, env={"PYTHONIOENCODING": "utf-8", "PATH": "/usr/bin:/bin"})
    return r.stdout + r.stderr


def verificar(carpeta):
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], capture_output=True, encoding="utf-8", timeout=60)
    return r.stdout + r.stderr, r.returncode


def reemplazar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encuentro una sola vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


def armar(funciones):
    """contexto.py con lo que ya venía escrito y las dos funciones publicadas."""
    fijos = re.search(r"^FIJOS = .*$", funciones, re.M).group()
    resumen = re.search(r"^def con_resumen.*?(?=^def con_fijos)", funciones, re.M | re.S).group()
    con_fijos = re.search(r"^def con_fijos.*", funciones, re.M | re.S).group()
    texto = inicial.replace("FIJOS = []", fijos)
    i, j = texto.index("def con_resumen"), texto.index("# Escritas: las usa con_fijos.")
    texto = texto[:i] + resumen + texto[j:]
    return texto[:texto.index("def con_fijos")] + con_fijos


def probar(sufijo, base):
    practica = (clase / f"practica{sufijo}.md").read_text("utf-8")
    solucion = (clase / f"solucion-practica{sufijo}.md").read_text("utf-8")
    publicadas = re.findall(r"^```text\n(.*?)^```$", solucion, re.M | re.S)
    funciones = next(b for b in re.findall(r"^```python\n(.*?)^```$", solucion, re.M | re.S) if "def con_fijos" in b)

    # La tabla de la práctica: veinte filas, con el rol y las palabras de cada mensaje.
    filas = re.findall(r"^\| (\d+) \| `(\w+)` \| (.*) \| (\d+) \|$", practica, re.M)[:20]
    cuenta = [len(json.dumps(m, ensure_ascii=False).split()) for m in datos["mensajes"]]
    exigir([(int(n), rol, int(p)) for n, rol, _, p in filas]
           == [(n, m["rol"], p) for n, (m, p) in enumerate(zip(datos["mensajes"], cuenta), 1)], f"{sufijo} tabla de la práctica")
    if not sufijo:
        exigir(datos["resumen"]["texto"] in practica and all(
            "texto" not in m or m["texto"].rstrip(".") in texto for m, (_, _, texto, _) in zip(datos["mensajes"], filas)),
            "los textos de la práctica tienen que ser los de conversacion.json")

    carpeta = base / f"contexto{sufijo}"
    shutil.copytree(lab / "inicial", carpeta)
    archivo = carpeta / "contexto.py"
    texto, estado = verificar(carpeta)
    exigir(estado != 0 and "12 de 13" in texto, f"{sufijo} el verificador tiene que rechazar contexto.py sin completar")
    exigir("Palabras: 356 de 145\n\nFALTA el tope se respeta\n" in correr(carpeta, "correr.py", "todo"), f"{sufijo} todo")

    completo = armar(funciones)
    archivo.write_text(completo, "utf-8")
    exigir("13 de 13" in verificar(carpeta)[0], f"{sufijo} el verificador tiene que aceptar la solución")
    exigir(len(publicadas) == 3, f"{sufijo} salidas publicadas")
    for forma, publicada in zip(("ultimo", "resumen", "fijos"), publicadas):
        exigir(correr(carpeta, "correr.py", forma) == publicada, f"{sufijo} {forma}")
    corta = "No se arma ningún contexto: lo fijo no entra en el tope\n"
    exigir(all(correr(carpeta, "correr.py", "fijos", tope) == corta for tope in ("30", "60")), f"{sufijo} lo fijo no entra")
    exigir("[5, 6]" in correr(carpeta, "-c", re.search(r'python3 -c "(.*)"', practica).group(1)), f"{sufijo} agrupar")

    # Las listas que nombra la solución.
    for fijos, entran, palabras, ultimo in (
            ("[2, 4]", "2 4 14 15 16 17 18 19 20", 126, "E-4"), ("[1, 2, 4, 8]", "1 2 4 8 15 16 17 18 19 20", 142, "E-7"),
            ("[1, 2, 6, 8, 14]", "1 2 5 6 8 14 17 18 19 20", 139, "E-4")):
        archivo.write_text(re.sub(r"^FIJOS = .*$", f"FIJOS = {fijos}", completo, flags=re.M), "utf-8")
        texto = correr(carpeta, "correr.py", "fijos", "ver")
        exigir(f"Entran: {entran}\nPalabras: {palabras} de 145\n" in texto and CUATRO_BIEN in texto
               and f"«ultimo» pide crear_tarea para {ultimo}" in texto and ("viernes" in texto) == ("14" in entran),
               f"{sufijo} fijos {fijos}")
        exigir((verificar(carpeta)[1] == 0) == ("1" in entran.split()), f"{sufijo} verificador con fijos {fijos}")

    # Una palabra más en el resumen.
    archivo.write_text(completo, "utf-8")
    charla = carpeta / "conversacion.json"
    charla.write_text(reemplazar(charla.read_text("utf-8"), "la impresora de Administración el viernes",
                                 "la impresora E-7 de Administración el viernes"), "utf-8")
    texto = correr(carpeta, "correr.py", "resumen")
    exigir("Palabras: 132 de 145" in texto and CUATRO_BIEN in texto and "«primero» pide crear_tarea para E-7" in texto,
           f"{sufijo} resumen con E-7")
    return completo


ACEPTA = {
    "con conjuntos y while": '''
import json
FIJOS = [14, 8, 6, 2, 1]
def mide(ms):
    return sum(len(json.dumps(m, ensure_ascii=False).split()) for m in ms)
def con_resumen(mensajes, tope, resumen, hasta):
    salida = [dict(rol="resumen", texto=resumen)]
    for i, m in enumerate(mensajes):
        if i >= hasta:
            salida.append(dict(m))
    if mide(salida) > tope:
        raise ValueError("no entra")
    return salida
def con_fijos(mensajes, tope, fijos):
    par = {}
    for i, m in enumerate(mensajes):
        par[i] = {i}
        if m["rol"] == "herramienta":
            par[i] = par[i - 1] = {i - 1, i}
    van = set(par[len(mensajes) - 1])
    for n in fijos:
        van |= par[n - 1]
    if mide([mensajes[i] for i in van]) > tope:
        raise ValueError("lo fijo no entra")
    i = len(mensajes) - 1
    while i >= 0:
        prueba = van | par[i]
        if mide([mensajes[k] for k in prueba]) > tope:
            break
        van = prueba
        i -= 1
    return [mensajes[i] for i in sorted(van)]
''',
    "une por id, en listas aparte": '''
from contar import contar
FIJOS = [1, 2, 4]
def con_resumen(mensajes, tope, resumen, hasta):
    contexto = [{"texto": resumen, "rol": "resumen"}, *mensajes[hasta:]]
    if contar(contexto) > tope:
        raise ValueError(tope)
    return contexto
def con_fijos(mensajes, tope, fijos):
    clave = lambda n: mensajes[n].get("id", n)
    orden = []
    for n in range(len(mensajes) - 1, -1, -1):
        if clave(n) not in orden:
            orden.append(clave(n))
    siempre = [k for k in orden if k == orden[0] or any(clave(f - 1) == k for f in fijos)]
    def arma(claves):
        return [m for n, m in enumerate(mensajes) if clave(n) in claves]
    if contar(arma(siempre)) > tope:
        raise ValueError("no entra lo fijo")
    for k in [k for k in orden if k not in siempre]:
        if contar(arma(siempre + [k])) > tope:
            return arma(siempre)
        siempre.append(k)
    return arma(siempre)
''',
}

SALE = "    return tomar(mensajes, elegidos)"
PASA = "elegidos + [grupo])) > tope:"
RECHAZA = {
    "resume y deja un mensaje de menos": ("mensajes[hasta:]", "mensajes[hasta + 1:]"),
    "resume y repite el último resumido": ("mensajes[hasta:]", "mensajes[hasta - 1:]"),
    "pone el resumen al final": ("[primero] + mensajes[hasta:]", "mensajes[hasta:] + [primero]"),
    "devuelve solo lo fijo": ("        elegidos.append(grupo)\n\n    return", "        pass\n\n    return"),
    "no pone el último grupo": (" or grupo == grupos[-1]", ""),
    "no corta si lo fijo no entra": ('raise ValueError("lo fijo no entra en el tope")', "pass"),
    "lo que llega justo queda afuera": (PASA, "elegidos + [grupo])) >= tope:"),
    "saltea el que no entra y sigue": ("            break\n        elegidos", "            continue\n        elegidos"),
    "agrega desde el más viejo": ("in reversed(grupos)", "in grupos"),
    "repite lo fijo": ("        if grupo in elegidos:\n            continue\n", ""),
    "separa el pedido del resultado": ("grupos = agrupar(mensajes)", "grupos = [[n] for n in range(1, len(mensajes) + 1)]"),
    "cuenta los fijos desde cero": ("if numero in fijos:", "if numero - 1 in fijos:"),
    "devuelve en el orden en que eligió": (SALE, "    return [mensajes[n - 1] for g in elegidos for n in g]"),
    "devuelve números en vez de mensajes": (SALE, "    return elegidos"),
    "borra de la conversación lo que no entra": (SALE, "    mensajes[:] = tomar(mensajes, elegidos)\n    return mensajes"),
    "fijos sin la tarea": ("FIJOS = [1, 2, 4, 8, 14]", "FIJOS = [1, 4]"),
    "fijos sin las reglas": ("FIJOS = [1, 2, 4, 8, 14]", "FIJOS = [2, 4]"),
}


def principal():
    with tempfile.TemporaryDirectory() as temporal:
        base = Path(temporal)
        completo = probar("", base)
        probar(".en", base)
        carpeta = base / "variantes"
        shutil.copytree(lab / "inicial", carpeta)
        archivo = carpeta / "contexto.py"
        for nombre, codigo in ACEPTA.items():
            archivo.write_text(codigo, "utf-8")
            texto, estado = verificar(carpeta)
            exigir(estado == 0, f"tiene que aceptar: {nombre}\n{texto}")
        for nombre, (viejo, nuevo) in RECHAZA.items():
            archivo.write_text(reemplazar(completo, viejo, nuevo), "utf-8")
            texto, estado = verificar(carpeta)
            exigir(estado != 0 and "FALLA" in texto, f"tiene que rechazar: {nombre}\n{texto}")
        archivo.write_text("def con_fijos(:\n", "utf-8")
        exigir("no se puede cargar" in verificar(carpeta)[0], "tiene que avisar que el archivo está mal escrito")
        archivo.unlink()
        exigir("No encuentro contexto.py" in verificar(carpeta)[0], "tiene que avisar que falta el archivo")
    if problemas:
        raise SystemExit(f"{len(problemas)} problemas")
    print(f"Todo bien: {corridas} corridas en dos idiomas, {len(ACEPTA)} versiones aceptadas y {len(RECHAZA)} rechazadas.")


principal()
