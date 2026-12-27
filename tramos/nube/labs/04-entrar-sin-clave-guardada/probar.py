#!/usr/bin/env python3
"""Para quien mantiene la clase: entregas buenas y malas, y lo publicado contra lo que da el programa."""
import csv
import io
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

AQUI = pathlib.Path(__file__).resolve().parent
CLASE = pathlib.Path(sys.argv[1]).resolve()
SOLUCION = (AQUI / "solucion" / "tabla.csv").read_text(encoding="utf-8")
SUB = "repo:bibliotecas-calafate@41207733/catalogo@880145207:ref:refs/heads/main"
MAIN = "refs/heads/main"
IDS = {"repository_owner_id": "41207733", "repository_id": "880145207"}


def revisar(carpeta, *parte):
    r = subprocess.run(["sh", str(AQUI / "check.sh"), str(carpeta), *parte], capture_output=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def esperar(que, obtenido, codigo, *textos):
    real, salida = obtenido
    if real != codigo or any(t not in salida for t in textos) or "Traceback" in salida:
        sys.exit(f"MAL: {que}. Salió con {real} y dijo:\n{salida}")


def con_tabla(cambios=None, texto=None, codificacion="utf-8"):
    """La tabla de la solución con algunas celdas cambiadas: {(token, columna): valor}."""
    if texto is None:
        filas = list(csv.DictReader(io.StringIO(SOLUCION)))
        for (token, columna), valor in (cambios or {}).items():
            next(f for f in filas if f["token"] == token)[columna] = valor
        salida = io.StringIO()
        hoja = csv.DictWriter(salida, filas[0], lineterminator="\n")
        hoja.writeheader()
        hoja.writerows(filas)
        texto = salida.getvalue()
    (carpeta / "tabla.csv").write_bytes(texto.encode(codificacion))
    return revisar(carpeta, "tabla")


def con_condicion(condicion):
    texto = condicion if isinstance(condicion, str) else json.dumps(condicion)
    (carpeta / "condicion-mia.json").write_text(texto, encoding="utf-8")
    return revisar(carpeta, "mia")


def todas(columna, valores):
    return {(f"T{n:02}", columna): v for n, v in enumerate(valores, 1)}


def tablas():
    si_no = {"si": "yes", "no": "no"}
    filas = list(csv.DictReader(io.StringIO(SOLUCION)))
    ingles = {(f["token"], c): si_no[f[c]] for f in filas for c in ("corresponde", "comodin", "nombre", "identificadores")}
    buenas = {
        "la de la solución": {},
        "en inglés": {**ingles, ("T01", "dato"): "repository_id and repository_owner_id"},
        "Sí con acento y mayúscula": {("T01", "corresponde"): "Sí", ("T02", "corresponde"): "NO"},
        "un solo identificador": {**{(t, "dato"): "repository_id" for t in ("T01", "T07", "T09", "T08", "T03")}},
        "sub donde alcanza": {(t, "dato"): "sub" for t in ("T02", "T03", "T04", "T05", "T06", "T09", "T10")},
        "repository en otra organización y en otro repositorio": {("T03", "dato"): "`repository`", ("T04", "dato"): "repository"},
        "workflow donde alcanza": {(t, "dato"): "workflow" for t in ("T02", "T06", "T10")},
        "todos los datos que miró": {("T01", "dato"): "repository_owner_id, repository_id, ref, workflow y environment (no viene)"},
        "una predicción equivocada, con su explicación": {("T08", "nombre"): "no", ("T08", "explicacion"): "no pensé que el nombre se podía repetir"},
        "todo mal previsto y explicado": {**todas("comodin", ["no"] * 10), **todas("explicacion", ["leí la intención, no las letras"] * 10)},
    }
    for que, cambios in buenas.items():
        esperar(que, con_tabla(cambios), 0, "Esta parte está bien.")
    esperar("con punto y coma", con_tabla(texto=SOLUCION.replace(",", ";")), 0)
    renglones = SOLUCION.splitlines()
    esperar("en otro orden, con BOM y renglones vacíos", con_tabla(texto="\ufeff" + "\r\n".join(renglones[:1] + renglones[:0:-1]) + "\r\n,,,,,,\r\n"), 0)
    esperar("guardada por una planilla vieja", con_tabla(texto=SOLUCION.replace("T01,si", "T01,sí"), codificacion="cp1252"), 0)
    malas = {
        "vacía": (None, "sin completar"),
        "T08 corresponde": ({("T08", "corresponde"): "si"}, "T08: volvé a compararlo"),
        "T07 no corresponde": ({("T07", "corresponde"): "no"}, "T07: volvé a compararlo"),
        "T06 corresponde": ({("T06", "corresponde"): "si"}, "T06: volvé a compararlo"),
        "T08 por el sub, que es igual al de T01": ({("T08", "dato"): "sub"}, "T08: no corresponde, pero"),
        "T08 por el nombre": ({("T08", "dato"): "repository"}, "T08: no corresponde, pero"),
        "T01 solo por el sub": ({("T01", "dato"): "sub"}, "T01: corresponde, y"),
        "T07 solo por la rama": ({("T07", "dato"): "ref"}, "T07: corresponde, y"),
        "T05 por el identificador": ({("T05", "dato"): "repository_id"}, "T05: no corresponde, pero"),
        "un dato por el emisor": ({("T03", "dato"): "iss"}, "T03: no corresponde, pero"),
        "sin nombrar un dato": ({("T02", "dato"): "es un pull request"}, "T02: en «dato»"),
        "una diferencia sin explicar": ({("T08", "nombre"): "no"}, "T08: lo previsto en nombre"),
        "una celda que no es sí ni no": ({("T03", "comodin"): "quizás"}, "T03: en «comodin»"),
    }
    for que, (cambios, aviso) in malas.items():
        texto = (AQUI / "inicial" / "tabla.csv").read_text(encoding="utf-8") if cambios is None else None
        esperar(que, con_tabla(cambios, texto), 1, aviso)
    esperar("falta un renglón", con_tabla(texto="\n".join(renglones[:-1])), 1, "falta T10")
    esperar("un renglón repetido", con_tabla(texto=SOLUCION + renglones[1]), 1, "T01 está dos veces")
    esperar("comas sin comillas", con_tabla(texto=SOLUCION.replace("ref,si,no,no,\nT03", "ref, workflow,si,no,no,\nT03")), 1)
    esperar("otro encabezado", con_tabla(texto=SOLUCION.replace("corresponde", "vale")), 1, "el primer renglón")
    return len(buenas) + 3, len(malas) + 4


def condiciones():
    aws = "token.actions.githubusercontent.com:"
    buenas = {
        "la primera de la solución": (AQUI / "solucion" / "condicion-mia.json").read_text(encoding="utf-8"),
        "la segunda de la solución": (AQUI / "solucion" / "condicion-otra.json").read_text(encoding="utf-8"),
        "como en AWS, con destinatario": {"StringEquals": {aws + "sub": SUB, aws + "aud": "sts.amazonaws.com"}},
        "adentro de Condition": {"Condition": {"StringEquals": {"sub": SUB}}},
        "un comodín solo en el nombre": {"StringLike": {"sub": SUB.replace("bibliotecas-calafate", "*")}},
        "identificadores y sin el ambiente pruebas": {"StringEquals": {**IDS, "ref": MAIN}, "StringNotEquals": {"environment": "pruebas"}},
        "identificadores y sin el trabajo probar": {"StringEquals": {**IDS, "ref": MAIN}, "StringNotEquals": {"workflow": "probar"}},
        "sin el identificador de la organización": {"StringEquals": {"repository_id": IDS["repository_id"], "ref": MAIN, "workflow": "publicar"}},
        "identificador y final de sub": {"StringEquals": {"repository_id": IDS["repository_id"]}, "StringLike": {"sub": "*:ref:" + MAIN}},
        "StringLike sin comodines": {"StringLike": {"sub": SUB}},
        "los dos formatos, en lista": {"StringEquals": {**IDS, "sub": [SUB, "repo:bibliotecas-calafate/catalogo:ref:" + MAIN]}},
        "un número sin comillas": {"StringEquals": {"repository_id": 880145207, "ref": MAIN, "workflow": "publicar"}},
        "todos los datos": {"StringEquals": {**IDS, "sub": SUB, "repository": "bibliotecas-calafate/catalogo", "ref": MAIN, "workflow": "publicar"}},
    }
    for que, condicion in buenas.items():
        esperar(que, con_condicion(condicion), 0, "Esta parte está bien.")
    inicial = {c: (AQUI / "inicial" / f"condicion-{c}.json").read_text(encoding="utf-8") for c in ("comodin", "nombre", "identificadores")}
    malas = {
        "vacía": ({}, "entra cualquiera"),
        "la del comodín": (inicial["comodin"], "deja afuera al trabajo que publica hoy"),
        "la del nombre viejo": (inicial["nombre"], "deja entrar: T08"),
        "la de identificadores": (inicial["identificadores"], "deja entrar: el trabajo de pruebas"),
        "el nombre nuevo con comodín": ({"StringLike": {"sub": "repo:bibliotecas-calafate*"}}, "otra organización, cuyo nombre empieza igual"),
        "el nombre nuevo, sin identificadores": ({"StringEquals": {"repository": "bibliotecas-calafate/catalogo", "ref": MAIN, "workflow": "publicar"}}, "otra cuenta que tomó el nombre de hoy"),
        "identificadores y nada más": ({"StringEquals": IDS}, "un pull request"),
        "identificadores y trabajo, sin rama": ({"StringEquals": {**IDS, "workflow": "publicar"}}, "un pull request que cambia el archivo del trabajo"),
        "sub que termina en comodín": ({"StringLike": {"sub": SUB[:-len("ref:" + MAIN)] + "*"}}, "un pull request"),
        "rama con comodín al final": ({"StringLike": {"sub": SUB + "*"}}, "empieza con main"),
        "rama con comodín al principio": ({"StringEquals": {**IDS, "workflow": "publicar"}, "StringLike": {"ref": "*main"}}, "termina en main"),
        "la organización, sin el repositorio": ({"StringEquals": {"repository_owner_id": IDS["repository_owner_id"], "ref": MAIN, "workflow": "publicar"}}, "otro repositorio de la Red"),
        "un comodín en StringEquals": ({"StringEquals": {"sub": SUB[:-len("ref:" + MAIN)] + "*"}}, "deja afuera al trabajo que publica hoy"),
        "un dato que el token no trae": ({"StringEquals": {"sub": SUB, "event_name": "push"}}, "el token no trae ese dato"),
        "otra comparación": ({"StringNotLike": {"sub": "*pull_request"}}, "no lo puedo evaluar"),
        "la misma comparación dos veces": ('{"StringEquals": {"ref": "a"}, "StringEquals": {"sub": "b"}}', "está dos veces"),
        "una coma de más": ('{"StringEquals": {"sub": "x",}}', "No pude leer"),
    }
    for que, (condicion, aviso) in malas.items():
        esperar(que, con_condicion(condicion), 1, aviso)
    return len(buenas), len(malas)


def publicado():
    """Los bloques de la solución y de la consigna, contra los archivos y las salidas."""
    shutil.copy(AQUI / "solucion" / "tabla.csv", carpeta)
    shutil.copy(AQUI / "solucion" / "condicion-mia.json", carpeta)
    entrar = {}
    for nombre in ("comodin", "nombre", "identificadores"):
        r = subprocess.run([sys.executable, "-B", "entrar.py", f"condicion-{nombre}.json"], cwd=carpeta, capture_output=True, encoding="utf-8", check=True)
        entrar[nombre] = r.stdout
    codigo, todo = revisar(carpeta)
    assert codigo == 0, todo
    quieren = {
        "$ python3 entrar.py condicion-identificadores.json\n" + entrar["identificadores"],
        "$ sh check.sh .\n" + todo,
        (AQUI / "solucion" / "condicion-mia.json").read_text(encoding="utf-8"),
        (AQUI / "solucion" / "condicion-otra.json").read_text(encoding="utf-8"),
    }
    tokens = {t["id"]: t["datos"] for t in json.loads((AQUI / "inicial" / "tokens.json").read_text(encoding="utf-8"))["tokens"]}
    for idioma, si in (("", "sí"), (".en", "yes")):
        texto = (CLASE / f"solucion-practica{idioma}.md").read_text(encoding="utf-8")
        for bloque in quieren - set(re.findall(r"```\w+\n(.*?)```", texto, re.DOTALL)):
            sys.exit(f"MAL: en solucion-practica{idioma}.md no está este bloque tal cual:\n{bloque}")
        for token in tokens:
            fila = next(r for r in texto.splitlines() if r.startswith(f"| **{token}** |")).replace("*", "").split("|")
            for nombre, celda in zip(("comodin", "nombre", "identificadores"), fila[4:7]):
                if (celda.strip() == si) != (f"{token}  entra\n" in entrar[nombre]):
                    sys.exit(f"MAL: solucion-practica{idioma}.md, {token}, {nombre}")
        consigna = (CLASE / f"practica{idioma}.md").read_text(encoding="utf-8")
        for nombre in ("comodin", "nombre", "identificadores"):
            condicion = json.loads((AQUI / "inicial" / f"condicion-{nombre}.json").read_text(encoding="utf-8"))
            for partes in condicion.values():
                for dato, valor in partes.items():
                    if f"`{valor}`" not in consigna or f"`{dato}`" not in consigna:
                        sys.exit(f"MAL: practica{idioma}.md no muestra {dato} de condicion-{nombre}.json")


with tempfile.TemporaryDirectory() as temporal:
    carpeta = pathlib.Path(temporal) / "mis tokens"
    shutil.copytree(AQUI / "inicial", carpeta)
    a, b = tablas()
    print(f"Tablas: {a} buenas se aceptan y {b} malas se rechazan.")
    c, d = condiciones()
    print(f"Condiciones: {c} buenas se aceptan y {d} malas se rechazan.")
    publicado()
    print("Lo publicado es lo que dan los programas, en los dos idiomas.")
print("Todo bien.")
