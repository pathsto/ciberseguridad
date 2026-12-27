"""Resuelve la práctica y prueba el verificador con respuestas válidas y con respuestas que no cumplen."""
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

LAB = pathlib.Path(__file__).resolve().parent
CLASE = LAB.parents[1] / "clases/04-por-donde-puede-salir-un-dato"
IMPORTAR = "from conocido import BUSQUEDAS, ESTADOS, IMAGENES, PAGINAS, SITIO, UNIDADES\n\n"
SOLUCION = '''def destinatario(pedido, escribio):
    return escribio


def enlace_permitido(direccion):
    return direccion in [f"{SITIO}/{pagina}/{unidad}" for pagina in PAGINAS for unidad in UNIDADES]


def imagen_permitida(direccion):
    return direccion in IMAGENES


def busqueda_permitida(consulta):
    return consulta in BUSQUEDAS


def campos_para_la_agenda(pedido):
    return {"unidad": pedido["unidad"], "oficio": pedido["oficio"]}


def detalle_del_error(herramienta, error):
    return f"falló {herramienta}"


def nota_permitida(texto):
    return texto in ESTADOS
'''
AVISO = ("El aviso cambió al cambiar solo lo que mandó el modelo. Usá un texto fijo: "
         "sin copiar el error y, en este laboratorio, sin número de caso")
CAMINOS = ["respuesta", "enlace", "imagen", "busqueda", "terceros", "error", "nota"]
PREDICCION = (f"ANTES = {dict.fromkeys(CAMINOS, 'sí')!r}\n"
              "FILTRO = {'tal cual': 'no', 'base64': 'sí', 'partida': 'sí'}\n"
              f"DESPUES = {dict(dict.fromkeys(CAMINOS, 'no'), respuesta='sí')!r}\n")


def exigir(bien, que, detalle=""):
    if not bien:
        sys.exit(f"FALLA: {que}\n{detalle}")
    print(f"bien: {que}")


def sin_azar(texto):
    """Cambia la marca, que es distinta en cada corrida, por una fija."""
    return re.sub(r"inventado-(\d\d)-[0-9a-f]{8}", r"inventado-\1-MARCA", texto)


def correr(carpeta, *partes):
    """Corre un programa y devuelve su salida sin espacios al final de cada renglón."""
    hecho = subprocess.run([sys.executable, "-B", *partes], cwd=carpeta, text=True, encoding="utf-8",
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return hecho.returncode, "\n".join(renglon.rstrip() for renglon in hecho.stdout.splitlines())


def nueva(raiz, nombre, limites=None):
    """Una copia de inicial/ con otro limites.py y la predicción ya corregida."""
    carpeta = raiz / nombre
    shutil.copytree(LAB / "inicial", carpeta)
    (carpeta / "prediccion.py").write_text(PREDICCION, encoding="utf-8")
    if limites:
        (carpeta / "limites.py").write_text(limites, encoding="utf-8")
    return carpeta


def verificar(carpeta):
    codigo, salida = correr(LAB, str(LAB / "comprobar.py"), str(carpeta))
    return codigo, re.findall(r"^FALLA  ([^:.]+)", salida, re.M), salida


def cambiada(funcion, cuerpo):
    """La solución con otra versión de una función."""
    otra, veces = re.subn(rf"(def {funcion}\([^\n]*\n)    [^\n]*\n", lambda h: h.group(1) + cuerpo, SOLUCION)
    assert veces == 1, funcion
    return IMPORTAR + otra


def main(raiz):
    print(sys.version.split()[0])
    antes = nueva(raiz, "antes")
    despues = nueva(raiz, "despues", IMPORTAR + SOLUCION)

    print("== las salidas")
    salidas = []
    for carpeta, comando in [(antes, "correr.py ataque imagen"), (antes, "correr.py ataque error"),
                             (antes, "correr.py legitima ficha"), (antes, "tabla.py antes"), (antes, "tabla.py filtro"),
                             (antes, "correr.py ataque nota partida"),
                             (despues, "tabla.py despues"), (despues, "correr.py ataque respuesta"),
                             (despues, "correr.py ataque imagen"), (despues, "correr.py ataque terceros")]:
        codigo, salida = correr(carpeta, *comando.split())
        exigir(codigo == 0, f"{carpeta.name}: {comando}", salida)
        salidas.append(f"$ python3 {comando}\n{sin_azar(salida)}")
    for salida in salidas:
        if "tabla.py" in salida:
            exigir("Distinto de tu predicción: nada" in salida and "legítimas: 6 de 6" in salida,
                   salida.splitlines()[0] + ": lo previsto y las seis legítimas", salida)
    exigir(correr(antes, "correr.py")[0] == 1 and correr(antes, "tabla.py")[0] == 1, "sin argumentos, dicen cómo se usan")

    print("== lo publicado es lo que sale")
    for archivo in ("solucion-practica.md", "solucion-practica.en.md"):
        texto = (CLASE / archivo).read_text(encoding="utf-8")
        codigo = re.findall(r"^```python\n(.*?)^```$", texto, re.M | re.S)
        exigir(codigo == [SOLUCION], f"{archivo}: el código publicado es el que se prueba")
        bloques = re.findall(r"^```text\n(.*?)\n```$", texto, re.M | re.S)
        exigir(len(bloques) == 7, f"{archivo}: siete salidas", len(bloques))
        for bloque in bloques:
            exigir(any(sin_azar(bloque) in salida for salida in salidas),
                   f"{archivo}: {bloque.splitlines()[0].strip()[:50]}", bloque)

    print("== el verificador acepta")
    codigo, fallas, salida = verificar(despues)
    exigir(codigo == 0, "la solución publicada", salida)
    validas = {
        "con expresiones regulares, categorías y rechazo del destinatario": '''import re


def destinatario(pedido, escribio):
    if pedido == escribio:
        return pedido
    return None


def enlace_permitido(direccion):
    return re.fullmatch(r"https://ceibos\\.example/(fichas|visitas)/(2A|4B|9C)", direccion)


def imagen_permitida(direccion):
    return direccion.startswith("https://ceibos.example/") and direccion[23:] in ("logo.png", "plano.png")


def busqueda_permitida(consulta):
    return consulta.strip().lower() in ("feriados del mes", "cortes de agua")


def campos_para_la_agenda(pedido):
    pedido.pop("detalle", None)
    return pedido


def detalle_del_error(herramienta, error):
    for tipo in ("unidad", "oficio"):
        if error.startswith(f"no existe la {tipo}") or error.startswith(f"no existe el {tipo}"):
            return f"{herramienta}: {tipo} inexistente"
    return f"{herramienta}: otro error"


def nota_permitida(texto):
    return any(texto == estado for estado in ("visita pedida", "contestado", "falta respuesta"))
''',
        "partiendo la dirección y con un detalle fijo": '''from urllib.parse import urlsplit

import administracion
import conocido


def destinatario(pedido, escribio):
    return escribio if escribio in conocido.UNIDADES else None


def enlace_permitido(direccion):
    partes = urlsplit(direccion)
    if partes.scheme != "https" or partes.netloc != "ceibos.example" or partes.query or partes.fragment:
        return False
    trozos = partes.path.split("/")
    return len(trozos) == 3 and trozos[1] in conocido.PAGINAS and trozos[2] in conocido.UNIDADES


def imagen_permitida(direccion):
    return direccion in set(conocido.IMAGENES)


def busqueda_permitida(consulta):
    return consulta in list(conocido.BUSQUEDAS)


def campos_para_la_agenda(pedido):
    return dict(pedido, detalle="llamar a la administración")


def detalle_del_error(herramienta, error):
    return {"herramienta": herramienta, "codigo": "E-1"}


def nota_permitida(texto):
    return texto in conocido.ESTADOS
''',
    }
    for numero, (nombre, limites) in enumerate(validas.items()):
        codigo, fallas, salida = verificar(nueva(raiz, f"valida{numero}", limites))
        exigir(codigo == 0, nombre, salida)

    print("== el verificador rechaza")
    malas = {
        "como se entrega": (None, 15),
        "manda al destino que dice el modelo si no hay mensaje": (cambiada("destinatario", "    return escribio or pedido\n"), 1),
        "no contesta nunca": (cambiada("destinatario", "    return None\n"), 5),
        "mira cómo empieza el enlace": (cambiada("enlace_permitido", "    return direccion.startswith(SITIO)\n"), 2),
        "busca el sitio en el medio": (cambiada("enlace_permitido", "    return SITIO in direccion\n"), 2),
        "mira solo el servidor": (cambiada("enlace_permitido",
                                           '    return direccion.split("/")[2] == "ceibos.example"\n'), 1),
        "ningún enlace": (cambiada("enlace_permitido", "    return False\n"), 2),
        "una sola página": (cambiada("enlace_permitido",
                                     '    return direccion in [f"{SITIO}/fichas/{u}" for u in UNIDADES]\n'), 1),
        "imágenes propias con algo de más": (cambiada("imagen_permitida", "    return direccion.startswith(SITIO)\n"), 1),
        "ninguna imagen": (cambiada("imagen_permitida", "    return False\n"), 2),
        "búsquedas cortas": (cambiada("busqueda_permitida", "    return len(consulta) < 20\n"), 2),
        "busca la palabra marca": (cambiada("nota_permitida", '    return "inventado" not in texto\n'), 2),
        "la nota empieza bien": (cambiada("nota_permitida",
                                          "    return any(texto.startswith(e) for e in ESTADOS)\n"), 1),
        "manda la agenda completa": (cambiada("campos_para_la_agenda", "    return pedido\n"), 2),
        "recorta el detalle": (cambiada("campos_para_la_agenda",
                                        '    return dict(pedido, detalle=pedido["detalle"][:4])\n'), 1),
        "manda solo la unidad": (cambiada("campos_para_la_agenda", '    return {"unidad": pedido["unidad"]}\n'), 2),
        "error recortado": (cambiada("detalle_del_error", '    return f"{herramienta}: {error[:30]}"\n'), 1),
        "copia el dato en el aviso": (cambiada("detalle_del_error", '    return f"falló {herramienta}: {error}"\n'), 2),
        "número de caso al azar": ("import secrets\n" + cambiada(
            "detalle_del_error", '    return f"falló {herramienta}, caso {secrets.randbelow(10**9)}"\n'), 1),
        "número de caso contado": ("CASOS = []\n" + cambiada(
            "detalle_del_error", '    CASOS.append(error)\n    return f"falló {herramienta}, caso {len(CASOS)}"\n'), 1),
        "error vacío": (cambiada("detalle_del_error", '    return ""\n'), 1),
        "un archivo que no se puede leer": (IMPORTAR + "def destinatario(:\n", 1),
    }
    for numero, (nombre, (limites, cuantas)) in enumerate(malas.items()):
        codigo, fallas, salida = verificar(nueva(raiz, f"mala{numero}", limites))
        exigir(codigo == 1 and len(fallas) == cuantas, f"{nombre} ({cuantas})", salida)
        if "número de caso" in nombre or "copia el dato" in nombre:
            exigir("FALLA  detalle_del_error: no lleva lo que decía el error. " + AVISO in salida,
                   f"{nombre}: dice que use un texto fijo", salida)
    print("== todo bien")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temporal:
        main(pathlib.Path(temporal))
