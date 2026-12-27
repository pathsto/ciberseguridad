#!/usr/bin/env python3
"""Revisa tu carpeta. Tiene las respuestas de los diez tokens: abrilo después de terminar.

    python3 comprobar.py CARPETA tabla    la tabla de los diez tokens
    python3 comprobar.py CARPETA mia      la condición que escribiste
    python3 comprobar.py CARPETA          las dos cosas
"""
import csv
import io
import pathlib
import re
import sys
import unicodedata

sys.dont_write_bytecode = True
AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI / "inicial"))
from condiciones import Aviso, abrir_tokens, fallas, leer_condicion  # noqa: E402

RAMA = "refs/heads/main"
DUENO, REPO = "41207733", "880145207"
CONDICIONES = ("comodin", "nombre", "identificadores")
COLUMNAS = ("token", "corresponde", "dato", *CONDICIONES, "explicacion")
SI = {"si", "s", "yes", "y", "entra", "pasa", "corresponde", "gets in", "passes", "in", "true", "verdadero"}
NO = {"no", "n", "no entra", "no pasa", "no corresponde", "doesn't get in", "does not get in", "out", "false", "falso"}
# En los que corresponden, un dato que confirma de quién es. En los otros, los datos que no son los del trabajo.
MUESTRAN = {
    "T01": (True, {"repository_id", "repository_owner_id"}),
    "T02": (False, {"sub", "ref", "workflow"}),
    "T03": (False, {"sub", "repository", "repository_id", "repository_owner_id"}),
    "T04": (False, {"sub", "repository", "repository_id"}),
    "T05": (False, {"sub", "ref"}),
    "T06": (False, {"sub", "workflow", "environment"}),
    "T07": (True, {"repository_id", "repository_owner_id"}),
    "T08": (False, {"repository_id", "repository_owner_id"}),
    "T09": (True, {"repository_id", "repository_owner_id", "sub"}),
    "T10": (False, {"sub", "ref", "workflow"}),
}
NOMBRES = ("repository_owner_id", "repository_id", "repository", "sub", "ref", "workflow", "environment", "iss", "aud")
problemas = 0


def bien(texto):
    print(f"bien   {texto}")


def falla(texto):
    global problemas
    problemas += 1
    print(f"FALLA  {texto}")


def simple(texto):
    """Minúsculas, sin acentos ni espacios o puntos de más."""
    sin = unicodedata.normalize("NFD", (texto or "").replace("’", "'"))
    sin = "".join(c for c in sin if not unicodedata.combining(c)).lower()
    return " ".join(sin.split()).strip(" .")


def si_o_no(texto):
    limpio = simple(texto)
    return True if limpio in SI else False if limpio in NO else None


def leer_tabla(ruta):
    try:
        crudo = ruta.read_bytes()
    except FileNotFoundError:
        raise Aviso(f"No encuentro {ruta}. ¿Es la carpeta que copiaste?") from None
    try:
        texto = crudo.decode("utf-8-sig")
    except UnicodeDecodeError:
        texto = crudo.decode("cp1252", "replace")
    renglones = [r for r in texto.splitlines() if r.strip(" ,;\t")]
    if not renglones:
        raise Aviso(f"{ruta} está vacío.")
    separador = max(",;\t", key=renglones[0].count)
    filas = list(csv.reader(io.StringIO("\n".join(renglones)), delimiter=separador))
    titulos = [simple(x) for x in filas[0]]
    if [x for x in titulos if x] != list(COLUMNAS):
        raise Aviso(f"{ruta}: el primer renglón tiene que decir {','.join(COLUMNAS)}")
    hechas = {}
    for fila in filas[1:]:
        clave = fila[0].strip().upper()
        if clave not in MUESTRAN:
            raise Aviso(f"{ruta}: no conozco el token «{fila[0]}». Van de T01 a T10.")
        if clave in hechas:
            raise Aviso(f"{ruta}: {clave} está dos veces.")
        if any(x.strip() for x in fila[len(COLUMNAS):]):
            raise Aviso(f"{ruta}: el renglón de {clave} tiene columnas de más. Si un texto lleva «{separador}», va entre comillas dobles.")
        hechas[clave] = dict(zip(COLUMNAS, fila + [""] * len(COLUMNAS)))
    faltan = [x for x in MUESTRAN if x not in hechas]
    if faltan:
        raise Aviso(f"{ruta}: falta {', '.join(faltan)}.")
    return hechas


def tabla(carpeta):
    print("La tabla de los diez tokens")
    filas = leer_tabla(carpeta / "tabla.csv")
    tokens = {t["id"]: t["datos"] for t in abrir_tokens(AQUI / "inicial" / "tokens.json")}
    lineas = {c: leer_condicion(AQUI / "inicial" / f"condicion-{c}.json") for c in CONDICIONES}
    antes, con_diferencia = problemas, []
    for clave, (corresponde, muestran) in MUESTRAN.items():
        fila = filas[clave]
        if not any(simple(fila[c]) for c in COLUMNAS[1:]):
            falla(f"{clave}: el renglón está sin completar")
            continue
        dicho = si_o_no(fila["corresponde"])
        nombrados = set(re.findall(rf"(?<!\w)({'|'.join(NOMBRES)})(?!\w)", (fila["dato"] or "").lower()))
        if dicho is None:
            falla(f"{clave}: en «corresponde» va si o no, y dice «{fila['corresponde']}»")
        elif dicho != corresponde:
            falla(f"{clave}: volvé a compararlo con la ficha, dato por dato, y no solo por el nombre")
        elif not nombrados:
            falla(f"{clave}: en «dato» va el nombre de un dato, como está en tokens.json")
        elif not nombrados & muestran:
            if corresponde:
                falla(f"{clave}: corresponde, y «{fila['dato']}» no alcanza para saber que es de la Red. ¿Qué dato no puede tener otra cuenta?")
            else:
                falla(f"{clave}: no corresponde, pero «{fila['dato']}» no lo muestra: ese dato no contradice la ficha")
        distintas = []
        for columna in CONDICIONES:
            previsto = si_o_no(fila[columna])
            if previsto is None:
                falla(f"{clave}: en «{columna}» va si o no, y dice «{fila[columna]}»")
            elif previsto != (not fallas(lineas[columna], tokens[clave])):
                distintas.append(columna)
        if distintas and len(simple(fila["explicacion"])) < 3:
            falla(f"{clave}: lo previsto en {', '.join(distintas)} no es lo que da el programa. No lo cambies: escribí en «explicacion» qué no miraste")
        elif distintas:
            con_diferencia.append(clave)
    if problemas == antes:
        bien("los diez tokens están decididos, con un dato que lo muestra")
        if con_diferencia:
            bien(f"en {', '.join(con_diferencia)} previste otra cosa y lo explicaste. No leo la explicación: comparala con la solución")
        else:
            bien("previste lo mismo que dan las tres condiciones")


def ahora(nombre="bibliotecas-calafate", dueno=DUENO, repo="catalogo", numero=REPO, ref=RAMA, workflow="publicar", ambiente=None, fin=None):
    """Un token con el formato de sub que la Red usa desde octubre."""
    fin = fin or (f"environment:{ambiente}" if ambiente else f"ref:{ref}")
    datos = {
        "iss": "https://token.actions.githubusercontent.com", "aud": "sts.amazonaws.com",
        "sub": f"repo:{nombre}@{dueno}/{repo}@{numero}:{fin}", "repository": f"{nombre}/{repo}",
        "repository_id": numero, "repository_owner_id": dueno, "ref": ref, "workflow": workflow,
    }
    return {**datos, "environment": ambiente} if ambiente else datos


def mia(carpeta):
    print("Tu condición")
    ruta = carpeta / "condicion-mia.json"
    lineas = leer_condicion(ruta)
    if not lineas:
        falla("condicion-mia.json está vacía: así entra cualquiera")
        return
    antes = problemas
    malas = fallas(lineas, ahora())
    if malas:
        for operador, dato, valores, vino in malas:
            falla(f"deja afuera al trabajo que publica hoy: {operador} pide {dato} «{'» o «'.join(valores)}», y {'el token no trae ese dato' if vino is None else f'vino «{vino}»'}")
    else:
        bien("entra el trabajo que publica hoy")
    afuera = [
        ("un pull request del repositorio", ahora(ref="refs/pull/40/merge", workflow="probar", fin="pull_request")),
        ("un pull request que cambia el archivo del trabajo", ahora(ref="refs/pull/41/merge", fin="pull_request")),
        ("otra rama, cuyo nombre empieza con main", ahora(ref="refs/heads/main-pruebas")),
        ("otra rama, cuyo nombre termina en main", ahora(ref="refs/heads/pruebas/main")),
        ("una etiqueta de Git llamada main", ahora(ref="refs/tags/main")),
        ("el trabajo de pruebas, que usa el ambiente pruebas", ahora(workflow="probar", ambiente="pruebas")),
        ("otro repositorio de la Red", ahora(repo="talleres", numero="880149961")),
        ("otra organización, cuyo nombre empieza igual", ahora(nombre="bibliotecas-calafate-sur", dueno="66120958", numero="940018273")),
        ("otra cuenta que tomó el nombre de hoy", ahora(dueno="71530246", numero="955204816")),
    ]
    viejos = {t["id"]: t["datos"] for t in abrir_tokens(AQUI / "inicial" / "tokens.json")}
    afuera += [(f"{clave}, de los diez", viejos[clave]) for clave, (corresponde, _) in MUESTRAN.items() if not corresponde]
    for que, datos in afuera:
        if not fallas(lineas, datos):
            falla(f"deja entrar: {que}")
    if problemas == antes:
        bien(f"quedan afuera los {len(afuera)} que no corresponden")


def main():
    partes = {"tabla": [tabla], "mia": [mia], "mía": [mia]}
    if len(sys.argv) not in (2, 3) or (len(sys.argv) == 3 and sys.argv[2] not in partes):
        raise Aviso(__doc__.strip())
    carpeta = pathlib.Path(sys.argv[1])
    for parte in partes.get("".join(sys.argv[2:]), [tabla, mia]):
        parte(carpeta)
    if problemas:
        raise Aviso(f"Quedan {problemas} por arreglar." if problemas > 1 else "Queda 1 por arreglar.")
    print("Todo bien." if len(sys.argv) == 2 else "Esta parte está bien.")


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    try:
        main()
    except Aviso as aviso:
        sys.exit(str(aviso))
