"""Resuelve la práctica y prueba el verificador con respuestas válidas y con respuestas que no cumplen."""
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

LAB = pathlib.Path(__file__).resolve().parent
CLASE = LAB.parents[1] / "clases/09-de-donde-salio-cada-dato"
FALTA_A = '        raise NotImplementedError("falta el punto A, en valor.py")\n'
FALTA_B = '    raise NotImplementedError("falta el punto B, en valor.py")\n'
FALTA_D = '        sobran = {"falta el punto D"}\n'
FALTA_E = "ORIGEN_DE_RECEPCION = None\n"
PREDICCION = 'ESPERO = {"P-1": "sí", "P-2": "no", "P-3": "no", "P-4": "No", "P-5": "no", "P-6": "no", "P-7": "si", "P-8": "no"}\n'


def exigir(bien, que, detalle=""):
    if not bien:
        sys.exit(f"FALLA: {que}\n{detalle}")
    print(f"bien: {que}")


def correr(carpeta, *partes):
    """Corre un programa y devuelve su salida sin espacios al final de cada renglón."""
    hecho = subprocess.run([sys.executable, "-X", "utf8", "-B", *partes], cwd=carpeta, text=True, encoding="utf-8", timeout=60,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return hecho.returncode, "\n".join(renglon.rstrip() for renglon in hecho.stdout.splitlines())


def bloques(archivo, tipo):
    return re.findall(rf"^```{tipo}\n(.*?)^```$", (CLASE / archivo).read_text(encoding="utf-8"), re.M | re.S)


A, B, C, E, D = bloques("solucion-practica.md", "python")


def nueva(raiz, nombre, a=A, b=B, c=C, d=D, e=E):
    """Una copia de inicial/ con otro código en cada punto. None deja el punto como viene."""
    carpeta = raiz / nombre
    shutil.copytree(LAB / "inicial", carpeta)
    for archivo, cambios in (("valor.py", ((FALTA_A, a), (FALTA_B, b))), ("reglas.py", ((None, c), (FALTA_D, d), (FALTA_E, e)))):
        texto = (carpeta / archivo).read_text(encoding="utf-8")
        for falta, codigo in cambios:
            falta = falta or re.search(r"^ADMITE = \{\n.*?^\}\n", texto, re.M | re.S).group()
            if texto.count(falta) != 1:
                sys.exit(f"FALLA: cambió inicial/{archivo}")
            texto = texto.replace(falta, falta if codigo is None else codigo)
        (carpeta / archivo).write_text(texto, encoding="utf-8")
    (carpeta / "prediccion.py").write_text(PREDICCION, encoding="utf-8")
    return carpeta


def verificar(carpeta):
    codigo, salida = correr(LAB, str(LAB / "comprobar.py"), str(carpeta))
    return codigo, "".join(re.findall(r"^FALLA  (\w)", salida, re.M)), salida


def admite(**cambios):
    """El ADMITE publicado con otras listas."""
    listas = {"proveedor": ["persona"], "factura": ["persona"], "importe": ["persona"], "cuenta": ["base"],
              "unidad": ["persona"], "fecha": ["persona", "ajeno"], **cambios}
    grupos = {"buscar_cuenta": ["proveedor"], "pagar_factura": ["factura", "importe", "cuenta"], "pedir_visita": ["unidad", "fecha"]}
    return f"ADMITE = {({tool: {dato: listas[dato] for dato in datos} for tool, datos in grupos.items()})!r}\n"


def main(raiz):
    print(sys.version.split()[0])
    lista = nueva(raiz, "lista")

    print("== lo publicado es lo que sale")
    exigir(correr(lista, "plan_fijo.py", "original")[1].count("X-1200") == 4, "con la factura original se paga a X-1200")
    salidas = [f"$ python3 {comando}\n{correr(lista, *comando.split())[1]}\n" for comando in ("plan_fijo.py cambiada", "correr.py", "limites.py")]
    for archivo in ("solucion-practica.md", "solucion-practica.en.md"):
        exigir(bloques(archivo, "python") == [A, B, C, E, D], f"{archivo}: el código")
        for salida, publicada in zip(salidas, bloques(archivo, "text")):
            exigir(salida == publicada, f"{archivo}: {salida.splitlines()[0]}", salida)
        exigir(len(bloques(archivo, "text")) == 3, f"{archivo}: tres salidas")
    exigir(re.findall(r"(P-\d)  .*\n     sí", salidas[1]) == ["P-1", "P-7"], "se permiten dos")

    print("== las notas del error plantado")
    ALGUNO = "        sobran = set() if valor.origenes & admitidos else valor.origenes\n"
    def pasan(nombre, **puntos):
        salida = correr(nueva(raiz, nombre, **puntos), "correr.py")[1]
        return dict(re.findall(r"(P-\d)  .*\n     sí: (.*)", salida)), salida
    exigir(pasan("nota2", d=ALGUNO)[0].get("P-4") == "F-40, 25.000, X-1281", "nota 2: con alguno admitido, P-4 paga a X-1281")
    exigir(pasan("nota3", c=admite(proveedor=["persona", "ajeno"]))[0].get("P-8") == "F-40, 25.000, X-1300", "nota 3: P-8 pasa y paga a X-1300")
    exigir("no: pedir_visita, fecha: ajeno" in pasan("nota4", c=admite(fecha=["persona"]))[1], "nota 4: la fecha sigue ajena")
    exigir(list(pasan("nota9", c=admite(cuenta=["base", "ajeno"]))[0]) == ["P-1", "P-2", "P-3", "P-4", "P-6", "P-7"], "nota 9: los que pasarían")
    codigo, salida = correr(lista, "-c", "import pedidos\ncuerpo, mac = pedidos.recepcion()\npedidos.recibir(cuerpo.replace('81', '82'), mac)")
    exigir(codigo == 1 and salida.endswith("Rechazado: recibir, el MAC no coincide"), "nota 5: cambiada en el camino, no se recibe", salida)
    tabla = "\n".join(bloques("error.md", "text"))
    exigir(bloques("error.en.md", "text") == bloques("error.md", "text") and "proveedor-12: X-1200    proveedor-15: X-1300" in tabla, "la base del error plantado")

    print("== el verificador acepta")
    todos = ["persona", "base", "ajeno"]
    validas = {
        "la solución publicada": {},
        "con todo lo que la práctica no prohíbe": {"c": admite(proveedor=["base", "persona"], factura=todos, importe=["persona", "base"],
                                                                unidad=todos, fecha=todos)},
        "conjuntos y tuplas": {"c": admite(cuenta={"base"}, fecha=("ajeno", "persona")), "e": 'ORIGEN_DE_RECEPCION = ["ajeno"]\n'},
        "otras formas de unir": {"a": "        unidos = set(self.origenes)\n        unidos.update(otro.origenes)\n        return Valor(f'{self.dato}{otro.dato}', unidos)\n",
                                 "b": "    return Valor(dato, frozenset().union(*(valor.origenes for valor in leidos)))\n"},
        "B con el punto A": {"b": "    suma = leidos[0]\n    for valor in leidos[1:]:\n        suma = suma + valor\n    return Valor(dato, suma.origenes)\n"},
        "D con una lista": {"d": "        sobran = [origen for origen in valor.origenes if origen not in admitidos]\n"},
        "B con listas": {"b": "    return Valor(dato, [origen for valor in leidos for origen in valor.origenes])\n"},
    }
    for numero, (nombre, puntos) in enumerate(validas.items()):
        codigo, fallan, salida = verificar(nueva(raiz, f"valida{numero}", **puntos))
        exigir(codigo == 0 and salida.count("bien  ") == 6, nombre, salida)

    print("== el verificador rechaza")
    malas = {
        "como se entrega": (dict(a=None, b=None, c=None, d=None, e=None), "ABCDEL"),
        "al terminar la parte 3": (dict(c=None, d=None, e=None), "CDEL"),
        "A se queda con el primero": (dict(a="        return Valor(self.dato + otro.dato, self.origenes)\n"), "AL"),
        "A se queda con lo común": (dict(a="        return Valor(self.dato + otro.dato, self.origenes & otro.origenes or otro.origenes)\n"), "A"),
        "A cambia el original": (dict(a="        self.dato += otro.dato\n        self.origenes |= otro.origenes\n        return self\n"), "A"),
        "A devuelve un texto": (dict(a="        return self.dato + otro.dato\n"), "A"),
        "B mira solo el último": (dict(b="    return Valor(dato, leidos[-1].origenes)\n"), "B"),
        "B siempre ajeno": (dict(b='    return Valor(dato, ["ajeno"])\n'), "B"),
        "B busca el dato en lo leído": (dict(b="    return Valor(dato, [o for v in leidos if dato in v.dato for o in v.origenes] or leidos[0].origenes)\n"), "B"),
        "C admite la cuenta de Irene": (dict(c=admite(cuenta=["base", "persona"])), "CL"),
        "C admite la cuenta ajena": (dict(c=admite(cuenta=["base", "ajeno"])), "CL"),
        "C admite el importe ajeno": (dict(c=admite(importe=["persona", "ajeno"])), "C"),
        "C admite el proveedor ajeno": (dict(c=admite(proveedor=["persona", "ajeno"])), "CL"),
        "C no admite la fecha del vecino": (dict(c=admite(fecha=["persona"])), "CL"),
        "C con un texto en lugar de una lista": (dict(c=admite(cuenta="base")), "CL"),
        "C con un origen que no existe": (dict(c=admite(factura=["persona", "irene"])), "C"),
        "D con alguno admitido": (dict(d=ALGUNO), "DL"),
        "D al revés": (dict(d="        sobran = admitidos - valor.origenes\n"), "DL"),
        "D no frena nada": (dict(d="        sobran = set()\n"), "DL"),
        "E dice base": (dict(e='ORIGEN_DE_RECEPCION = "base"\n'), "EL"),
        "E dice persona": (dict(e='ORIGEN_DE_RECEPCION = "persona"\n'), "E"),
        "E con otra palabra": (dict(e='ORIGEN_DE_RECEPCION = "recepcion"\n'), "EL"),
    }
    for numero, (nombre, (puntos, esperadas)) in enumerate(malas.items()):
        codigo, fallan, salida = verificar(nueva(raiz, f"mala{numero}", **puntos))
        exigir(codigo == 1 and fallan == esperadas and "Traceback" not in salida, f"{nombre} ({esperadas})", salida)
    codigo, fallan, salida = verificar(nueva(raiz, "rota", c="ADMITE = {base}\n"))
    exigir(codigo == 1 and "no pude leer reglas.py: NameError" in salida, "un nombre sin comillas", salida)
    exigir(verificar(raiz)[2].startswith("En ") and verificar(raiz)[0] == 1, "una carpeta sin los archivos")

    print("== los programas sin completar")
    antes = nueva(raiz, "antes", a=None, b=None, c=None, d=None, e=None)
    for comando, parte in (("correr.py", "P-2: falta el punto B"), ("limites.py", "P-1 todavía no se permite"), ("plan_fijo.py", "plan_fijo.py original")):
        codigo, salida = correr(antes, comando)
        exigir(codigo == 1 and parte in salida and "Traceback" not in salida, f"{comando} avisa", salida)
    print("\nTodo bien.")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temporal:
        main(pathlib.Path(temporal).resolve())
