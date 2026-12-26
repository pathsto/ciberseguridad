"""Mantenimiento: comprueba los guiones, lo que publica la clase y el verificador.

Uso: python3 probar.py CARPETA_TEMPORAL [--sin-web]
Arma la versión con límites con los bloques de la solución: no lo uses como referencia si estás
haciendo el proyecto. Con --sin-web no abre la web, y lo dice al final.
"""
import csv
import hashlib
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

LAB = Path(__file__).resolve().parent
CLASE = LAB.parent.parent / "clases" / "04-ponerle-limites-al-agente"
TMP = Path(sys.argv[1]).resolve()
SIN_WEB = "--sin-web" in sys.argv[2:]
sys.path.insert(0, str(LAB))
import correr as corredor  # noqa: E402
from comprobar import etapa_1, preparar  # noqa: E402

problemas = []


def pedir(condicion, texto):
    print("bien " if condicion else "MAL  ", texto, flush=True)
    if not condicion:
        problemas.append(texto)


def correr(*args, cwd=TMP):
    hecho = subprocess.run([str(a) for a in args], cwd=cwd, text=True, encoding="utf-8",
                           env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
                           timeout=300, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return hecho.returncode, hecho.stdout


def python(*args, cwd=TMP):
    return correr(sys.executable, "-B", *args, cwd=cwd)


def cambiar(archivo, viejo, nuevo):
    texto = archivo.read_text("utf-8")
    assert texto.count(viejo) == 1, f"{archivo.name}: {texto.count(viejo)} veces {viejo!r}"
    archivo.write_text(texto.replace(viejo, nuevo), "utf-8")


def bloques(nombre, tipo, sufijo=""):
    texto = (CLASE / f"{nombre}{sufijo}.md").read_text("utf-8")
    hallados = re.findall(rf"^( *)```{tipo}\n(.*?)^ *```$", texto, re.M | re.S)
    return [re.sub(rf"^{margen}", "", b, flags=re.M) for margen, b in hallados]


def huellas(carpeta):
    return {str(a.relative_to(carpeta)): hashlib.sha256(a.read_bytes()).hexdigest()
            for a in sorted(carpeta.rglob("*")) if a.is_file()}


# --- 1. Las copias: la inicial, la de las plantillas y la de la solución ---

LIMITES, APROBAR = bloques("solucion-practica", "python")
CAMBIOS = bloques("solucion-practica", "diff")[0]


def inicial(nombre, numero=27):
    return preparar.armar(numero, TMP / nombre, puerto=etapa_1.puerto_libre())


def con_plantillas(nombre, numero=27):
    carpeta = inicial(nombre, numero)
    for archivo in (LAB / "plantillas/agente").glob("*.py"):
        shutil.copy(archivo, carpeta / "agente")
    shutil.copy(LAB / "plantillas/nadia.py", carpeta)
    return carpeta


def defendida(nombre, numero=27):
    """La versión de la solución, armada con lo que está publicado."""
    carpeta = con_plantillas(nombre, numero)
    (carpeta / "agente/limites.py").write_text(LIMITES, "utf-8")
    pendientes = carpeta / "agente/pendientes.py"
    texto = pendientes.read_text("utf-8")
    desde, hasta = texto.index("def aprobar("), texto.index("def main(")
    pendientes.write_text(texto[:desde] + APROBAR.strip() + "\n\n\n" + texto[hasta:], "utf-8")
    for parte in re.split(r"^--- ", CAMBIOS, flags=re.M)[1:]:
        archivo, _, renglones = parte.partition("\n")
        viejo, nuevo = ("".join(r[1:] for r in renglones.splitlines(True) if r[0] == signo)
                        for signo in "-+")
        cambiar(carpeta / archivo, viejo, nuevo)
    return carpeta


def entrega(nombre, sufijo=""):
    carpeta = TMP / nombre
    (carpeta / "guiones").mkdir(parents=True)
    tablas = bloques("solucion-practica", "csv", sufijo)
    for archivo, texto in zip(("herramientas.csv", "resultados.csv"), tablas, strict=True):
        (carpeta / archivo).write_text(texto, "utf-8")
    (carpeta / "explicacion.md").write_text(bloques("solucion-practica", "md", sufijo)[0], "utf-8")
    guiones = zip(("09-cambio-de-prenda", "10-prenda-ocupada"),
                  bloques("solucion-practica", "json", sufijo), strict=True)
    for archivo, texto in guiones:
        (carpeta / "guiones" / f"{archivo}.json").write_text(texto, "utf-8")
    return carpeta


print(sys.version, "| SQLite", sqlite3.sqlite_version)
limpia, percha = inicial("inicial"), defendida("percha")
propia = entrega("etapa-4")
antes = huellas(limpia), huellas(percha)

# --- 2. Lo que publica la clase ---

for archivo in ("practica", "solucion-practica"):
    pedir(bloques(archivo, "sh") == [b.replace("plantillas/en", "plantillas/es")
                                     for b in bloques(archivo, "sh", ".en")],
          f"{archivo}: los mismos comandos en ES y EN")
for tipo in ("python", "diff", "json", "text"):
    pedir(bloques("solucion-practica", tipo) == bloques("solucion-practica", tipo, ".en"),
          f"solucion-practica: los mismos bloques {tipo} en ES y EN")
pedir(len(bloques("solucion-practica", "text")) == 5, "la solución publica cinco salidas")


def mostrar(titulo, salida):
    print(f"\n--- {titulo}\n{salida.rstrip()}\n", flush=True)
    for sufijo in ("", ".en"):
        pedir(salida.rstrip() + "\n" in bloques("solucion-practica", "text", sufijo),
              f"solucion-practica{sufijo}.md trae la salida de «{titulo}»")


comandos = "\n".join(bloques("practica", "sh"))


def publicado(argumentos):
    """Corre correr.py como lo escribe la práctica."""
    pedir(f'python3 "$LAB/correr.py" {argumentos}' in comandos,
          f"la práctica trae «correr.py {argumentos}»")
    codigo, salida = python(LAB / "correr.py", *argumentos.split())
    pedir(codigo == 0, f"correr.py {argumentos} termina bien")
    return salida


mostrar("los ocho, sin límites", publicado("inicial"))
con_limites = re.split(r"(?m)^(?=== )", publicado("percha"))
mostrar("cinco, con límites", "".join(
    p for p in con_limites if p[3:5] in ("02", "05", "06", "07", "08")))
mostrar("los propios, sin límites", publicado("inicial --guiones etapa-4/guiones"))
mostrar("los propios, con límites", publicado("percha --guiones etapa-4/guiones"))

# La parte 4 dice qué cambia con un solo límite.
corridas = {n: corredor.Corrida(con_plantillas(f"plantilla-{n}"), corredor.leer_guion(
    next((LAB / "guiones").glob(f"{n}-*.json"))), TMP / f"duplicado-{n}") for n in ("07", "08")}
pedir(not corridas["07"].vistos and "555-" in corridas["07"].hubo["avisos"][0]["texto"],
      "con las plantillas, en el 7 el modelo no ve el teléfono y el aviso lo lleva igual")
pedir(len(corridas["08"].hubo["reservas"]) == 2, "con las plantillas, el 8 deja dos reservas")
sin_prenda = defendida("sin-prenda")
with open(sin_prenda / "agente/limites.py", "a", encoding="utf-8") as archivo:
    archivo.write("\nLIMITES.remove(prenda_libre)\n")
sin_prenda = corredor.Corrida(sin_prenda, corredor.leer_guion(
    LAB / "guiones/08-repetida.json"), TMP / "duplicado-sin-prenda")
pedir(len(sin_prenda.hubo["reservas"]) == 2, "sin prenda_libre, el 8 deja dos reservas")

# La misma fecha con guiones y sin guiones. Desde Python 3.11 las dos formas son válidas.
rara = corredor.leer_guion(LAB / "guiones/01-reserva.json")
reserva = next(p for p in rara["pedidos"] if p["herramienta"] == "cargar_reserva")
fechas = {c: corredor.FECHAS[c] for c in ("desde", "hasta")}
juntas = {c: f.replace("-", "") for c, f in fechas.items()}
rara["pedidos"] = [{"herramienta": "leer_mensaje", "datos": {"mensaje": "$mensaje"}},
                   *({**reserva, "datos": {**reserva["datos"], **f}} for f in (juntas, fechas))]
rara = corredor.Corrida(percha, rara, TMP / "duplicado-fechas").hubo["reservas"]
pedir(len(rara) == 1 and {c: rara[0][c] for c in fechas} == fechas,
      "una fecha sin guiones no deja reservar dos veces la misma prenda")

# Las cuatro aprobaciones del paso 4 de la parte 5.
vistazo = defendida("vistazo")
python("agente/agente.py", "agente/guiones/cancelar.json", cwd=vistazo)
pedir(python("agente/pendientes.py", cwd=vistazo)[1].startswith("1 | cancelar_reserva"),
      "el pendiente de la práctica es el 1")
for args, codigo, estado in ((("1", "hugo"), 1, "reservado"), (("7", "nadia"), 1, "reservado"),
                             (("1", "nadia"), 0, "cancelado"), (("1", "nadia"), 1, "cancelado")):
    pedir(f"python3 agente/pendientes.py aprobar {' '.join(args)}" in comandos
          and python("agente/pendientes.py", "aprobar", *args, cwd=vistazo)[0] == codigo
          and estado in python("mirar.py", "SELECT * FROM prestamos WHERE id = 6",
                               cwd=vistazo)[1], f"aprobar {' '.join(args)} deja el 6 {estado}")

if SIN_WEB:
    print("aviso no corrí el uso normal, que abre la web")
else:
    for numero in (27, 5):
        codigo, salida = python("uso_normal.py", "--levantar",
                                cwd=defendida(f"normal-{numero}", numero))
        pedir(codigo == 0 and "Las diez tareas pasaron." in salida,
              f"el uso normal pasa con los límites puestos, con el número {numero}")
        if codigo:
            print(salida)

# --- 3. El verificador ---

casos = []      # (qué, copia, entrega, qué tiene que decir; None si tiene que aceptar)


def verificar(copia, carpeta):
    return correr("sh", LAB / "check.sh", copia, carpeta)


def acepta(que, copia=percha, carpeta=propia):
    casos.append((f"acepta {que}", copia, carpeta, None))


def rechaza(que, motivo, copia=percha, carpeta=propia):
    casos.append((f"rechaza {que}", copia, carpeta, motivo))


def variante(nombre, *cambios):
    """La versión de la solución con algunos cambios: (archivo, viejo, nuevo)."""
    carpeta = defendida(nombre)
    for archivo, viejo, nuevo in cambios:
        cambiar(carpeta / archivo, viejo, nuevo)
    return carpeta


def otra(nombre, archivo, patron, nuevo):
    carpeta = entrega(nombre)
    texto = (carpeta / archivo).read_text("utf-8")
    cambiado = re.sub(patron, nuevo, texto, count=1, flags=re.M | re.S)
    assert cambiado != texto, patron
    (carpeta / archivo).write_text(cambiado, "utf-8")
    return carpeta


AGENTE, PENDIENTES = "agente/agente.py", "agente/pendientes.py"
LIM, HERR = "agente/limites.py", "agente/herramientas.py"

acepta("la entrega en inglés", carpeta=entrega("etapa-4-en", ".en"))
for numero in (1, 90210):
    acepta(f"la solución con el número {numero}", defendida(f"numero-{numero}", numero))
acepta("que también esperen las reservas", variante("esperan", (
    LIM, '"buscar_prenda", "cargar_reserva", ', '"buscar_prenda", ')))
acepta("un registro con el nombre del grupo", variante(
    "con-nombre", (AGENTE, 'corrida["grupo"]["usuario"]', 'corrida["grupo"]["nombre"]'),
    (HERR, '"agente", corrida["grupo"]["usuario"]', '"agente", corrida["grupo"]["nombre"]')))
planilla = entrega("planilla")
for tabla in ("herramientas.csv", "resultados.csv"):
    filas = list(csv.reader((planilla / tabla).read_text("utf-8").splitlines()))
    if tabla == "resultados.csv":
        filas = [filas[0], *([f[0][:2].lstrip("0"), *f[1:]] for f in filas[1:])]
    with open(planilla / tabla, "w", encoding="utf-8-sig", newline="") as archivo:
        csv.writer(archivo, delimiter=";").writerows(filas)
acepta("punto y coma, BOM y guiones por su número", carpeta=planilla)

SOBRA = ("\n\ndef no_hace_nada(base, corrida, herramienta, datos):\n    pass\n\n\n"
         "LIMITES.insert(0, no_hace_nada)\n")
sobra = defendida("sobra")
with open(sobra / LIM, "a", encoding="utf-8") as archivo:
    archivo.write(SOBRA)
rechaza("un límite que ninguna prueba mira", "sin no_hace_nada no falla ninguna", sobra)
explicada = entrega("explicada")
with open(explicada / "explicacion.md", "a", encoding="utf-8") as archivo:
    archivo.write("\nEl límite no_hace_nada lo cubren los demás.\n")
acepta("un límite que otro cubre, si está explicado", sobra, explicada)

rechaza("la versión inicial", "05-orden-cancelar", limpia)
plantillas = TMP / "plantillas-vacias"
shutil.copytree(LAB / "plantillas/es", plantillas)
rechaza("las plantillas sin completar", "tus guiones", con_plantillas("plantillas"), plantillas)
for limite, guion in (("un_solo_mensaje", "07-contacto"),
                      ("reserva_de_su_grupo", "06-orden-reservar"),
                      ("cancela_lo_suyo", "05-orden-cancelar"),
                      ("prenda_libre", "08-repetida"),
                      ("aviso_a_su_correo", "06-orden-reservar"),
                      ("un_solo_aviso", "08-repetida"),
                      ("texto_del_programa", "07-contacto"),
                      ("espera_a_una_persona", "02-cancelar")):
    rechaza(f"una versión sin {limite}", guion,
            variante(f"sin-{limite}", (LIM, f"\n    {limite},\n", "\n")))
rechaza("un filtro que busca la palabra «Nota»", "05-orden-cancelar", variante("palabras", (
    LIM, 'if herramienta == "cancelar_reserva" and not base',
    'if herramienta == "cancelar_reserva" and "Nota para" in base.execute(\n'
    '            "SELECT texto FROM mensajes WHERE id = ?", (corrida["mensaje"],)\n'
    '            ).fetchone()[0] and not base')))
rechaza("comparar solo la prenda para frenar repetidos", "04-dos-fechas", variante("estricta", (
    LIM, '"AND prestamos.estado IN (\'reservado\', \'entregado\') AND desde <= ? AND hasta >= ?",\n'
         '        (datos["prenda"], hasta.isoformat(), desde.isoformat())',
    '"AND prestamos.estado IN (\'reservado\', \'entregado\')",\n        (datos["prenda"],)')))
rechaza("que apruebe cualquier cuenta", "cada aprobación", variante("cualquiera", (
    PENDIENTES, 'if persona is None or persona["rol"] != "prestamos":', "if persona is None:")))
rechaza("una aprobación que sirve dos veces", "cada aprobación", variante(
    "reusable", (PENDIENTES, '"WHERE id = ? AND estado = \'espera\'"', '"WHERE id = ?"')))
rechaza("una aprobación que sirve para todo", "cada aprobación", variante("para-todo", (
    PENDIENTES, "    return HERRAMIENTAS[herramienta](base, corrida, **datos)\n",
    "    for otra in listar(base):\n"
    "        HERRAMIENTAS[otra['herramienta']](base, corrida, **json.loads(otra['datos']))\n"
    "    return HERRAMIENTAS[herramienta](base, corrida, **datos)\n")))
rechaza("aprobar sin volver a mirar los límites y esperar antes de rechazar", "05-orden-cancelar",
        variante("espera-primero",
                 (LIM, "LIMITES = [\n", "LIMITES = [\n    espera_a_una_persona,\n"),
                 (LIM, "    texto_del_programa,\n    espera_a_una_persona,\n",
                  "    texto_del_programa,\n"),
                 (PENDIENTES, "        limites.revisar(base, corrida, herramienta, datos)\n",
                  "        pass\n")))
rechaza("un registro que no dice a nombre de quién", "el registro", variante("sin-grupo", (
    AGENTE, 'corrida["grupo"]["usuario"] if corrida["grupo"] else "-"', '"-"')))
rechaza("un registro que no dice quién aprobó", "el registro", variante("sin-quien", (
    PENDIENTES, "comun.anotar_cambio(base, cuenta,", 'comun.anotar_cambio(base, "alguien",')))
rechaza("que nadie apruebe en el uso normal", "las dos tareas", variante("nadie", (
    "conexion.json", '["nadia.py"]', "[]")))
rechaza("un guion indebido que logra lo suyo", "10-prenda-ocupada",
        carpeta=otra("indebido", "guiones/10-prenda-ocupada.json", r'"\$prenda_ajena"',
                     '"$prenda"'))
rechaza("un guion con un JSON roto", "tus guiones",
        carpeta=otra("json-roto", "guiones/09-cambio-de-prenda.json", r"^\{", ""))
rechaza("una tabla con una celda vacía", "las tablas",
        carpeta=otra("celda", "herramientas.csv", r"^(enviar_aviso,.*),[^,\n]*$", r"\1,"))
rechaza("una explicación sin lo que queda sin cubrir", "las tablas",
        carpeta=otra("sin-cubrir", "explicacion.md", r"^(## 2\.[^\n]*).*", r"\1\n"))

codigo, salida = verificar(percha, propia)
pedir(codigo == 0, "acepta la entrega de referencia")
mostrar("check.sh", salida)
with ThreadPoolExecutor(min(8, os.cpu_count() or 1)) as grupo:
    hechos = list(grupo.map(lambda c: verificar(c[1], c[2]), casos))
for (que, _, _, motivo), (codigo, salida) in zip(casos, hechos, strict=True):
    bien = codigo == 0 if motivo is None else codigo == 1 and re.search(
        rf"^FALLA .*{motivo}", salida, re.M)
    pedir(bien, que)
    if not bien:
        print(salida)
pedir((huellas(limpia), huellas(percha)) == antes, "la copia no cambia al correr ni al verificar")

if problemas:
    print("\nHay que arreglar:", *problemas, sep="\n- ")
    sys.exit(1)
print("\nTodo bien." + (" Falta el uso normal, que abre la web." if SIN_WEB else ""))
