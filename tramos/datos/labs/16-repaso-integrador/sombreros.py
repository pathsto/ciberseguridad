#!/usr/bin/env python3
"""Arma la base del taller de sombreros, corre SQL, prueba el uso de todos los días y revisa.

Acá adentro está cómo se eligen las fallas: leelo después de resolver.
"""
import random
import re
import sqlite3
import subprocess
import sys
import unicodedata
from datetime import date, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
BASE = TRABAJO / "sombrereria.db"
COLORES = (("F1", "negro"), ("F2", "gris"), ("F3", "tostado"), ("F4", "bordó"), ("F5", "verde"), ("F6", "azul"))
CLIENTES = ("Odila", "Fermín", "Ivonne", "Tadeo", "Selva")
TABLAS = ("fieltros", "clientes", "encargos", "salidas")
CAMBIOS = ("salida", "descuento", "estado")
# (rol, tabla, permiso, cómo se dio)
PERMISOS = (
    ("agente", "fieltros", "UPDATE", "UPDATE (quedan)"),
    ("informe", "salidas", "DELETE", "DELETE"),
    ("agente", "encargos", "UPDATE", "UPDATE (estado)"),
    ("mostrador", "encargos", "DELETE", "DELETE"),
    ("agente", "clientes", "SELECT", "SELECT"),
)
CAMPOS = (
    "talon_repetido", "encargo_que_sobra", "fieltro_a_medias", "cambio_que_falta",
    "rol_con_permiso_de_mas", "tabla_de_ese_permiso", "permiso_de_mas", "tabla_que_falta_en_la_copia",
)
NULO = "NULL"


class Falla(Exception):
    """Algo que quien estudia puede corregir."""


# --- La instancia -----------------------------------------------------------

def armar(numero):
    """Los datos con sus fallas y los datos sanos. El mismo número da siempre lo mismo."""
    r = random.Random(numero)

    def azar(n):
        return int(r.random() * n)

    if numero == 1:
        cambio, permiso, falta_en_copia, sobra_primero = "salida", PERMISOS[0], "salidas", True
    elif numero == 2:
        cambio, permiso, falta_en_copia, sobra_primero = "descuento", PERMISOS[1], "clientes", False
    else:
        cambio, permiso = CAMBIOS[azar(3)], PERMISOS[azar(len(PERMISOS))]
        falta_en_copia, sobra_primero = ("salidas", "clientes", "fieltros")[azar(3)], azar(2) == 0

    # Once encargos de verdad. Dos son iguales y están bien: tienen talones distintos.
    igual = azar(10)
    otros = [i for i in range(11) if i not in (igual, igual + 1)]
    for i in range(len(otros) - 1, 0, -1):
        j = azar(i + 1)
        otros[i], otros[j] = otros[j], otros[i]
    sin_talon, doble, medias = otros[:3], otros[3], otros[4]
    pendientes = {otros[2], otros[5], otros[6]}

    dia, talon, encargos = date(2026, 11, 2), 201 + azar(60), []
    for i in range(11):
        if encargos and i == igual + 1:
            nuevo = dict(encargos[-1])
        else:
            dia += timedelta(days=azar(3))
            nuevo = {"dia": dia.isoformat(), "cliente": 1 + azar(5), "fieltro": f"F{1 + azar(5)}", "piezas": 1 + azar(3)}
        nuevo["talon"] = None
        if i not in sin_talon:
            nuevo["talon"] = talon
            talon += 1
        nuevo["estado"] = "pendiente" if i in pendientes else "armado"
        # A veces se rompe una pieza en la horma y hay que sacar otra.
        rota = 1 if (i == medias and cambio == "salida") else int(azar(3) == 0)
        nuevo["salida"] = None if i in pendientes else nuevo["piezas"] + rota
        nuevo["marca"] = {doble: "doble", medias: "medias"}.get(i)
        encargos.append(nuevo)

    sobra = dict(encargos[doble], estado="pendiente", salida=None, marca="sobra")
    encargos.insert(max(0, doble - 2) if sobra_primero else min(11, doble + 3), sobra)
    for i, e in enumerate(encargos, 1):
        e["id"] = i
    por_marca = {e["marca"]: e for e in encargos if e["marca"]}
    media = por_marca["medias"]

    fieltros = []
    for codigo, color in COLORES:
        usadas = sum(e["salida"] or 0 for e in encargos if e["fieltro"] == codigo)
        fieltros.append([codigo, color, usadas + 4 + azar(8), usadas])
    fieltros = [[c, color, compradas, compradas - usadas] for c, color, compradas, usadas in fieltros]
    clientes = [[i, nombre, f"555-01{10 + azar(90)}"] for i, nombre in enumerate(CLIENTES, 1)]

    def tablas(lista):
        return {
            "fieltros": [list(f) for f in fieltros],
            "clientes": clientes,
            "encargos": [[e[c] for c in ("id", "talon", "dia", "cliente", "fieltro", "piezas", "estado")] for e in lista],
            "salidas": [[e["id"], e["salida"]] for e in lista if e["salida"]],
        }

    sana = tablas([e for e in encargos if e["marca"] != "sobra"])
    rota = tablas(encargos)
    if cambio == "salida":
        rota["salidas"] = [s for s in rota["salidas"] if s[0] != media["id"]]
    elif cambio == "estado":
        for e in rota["encargos"]:
            if e[0] == media["id"]:
                e[6] = "pendiente"
    else:
        for f in rota["fieltros"]:
            if f[0] == media["fieltro"]:
                f[3] += media["salida"]
    return {
        "numero": numero, "rota": rota, "sana": sana, "permiso": permiso,
        "sobra": por_marca["sobra"]["id"], "vale": por_marca["doble"]["id"], "media": media["id"],
        "piezas": media["salida"],
        "dictamen": dict(zip(CAMPOS, map(str, (
            sobra["talon"], por_marca["sobra"]["id"], media["fieltro"], cambio, *permiso[:3], falta_en_copia)))),
    }


def literal(valor):
    if valor is None:
        return NULO
    return str(valor) if isinstance(valor, int) else "'" + valor.replace("'", "''") + "'"


def cargar_sql(datos):
    lineas = []
    for tabla in TABLAS:
        for fila in datos[tabla]:
            lineas.append(f"INSERT INTO {tabla} VALUES ({', '.join(map(literal, fila))});")
    return "\n".join(lineas) + "\n"


def sql_de_postgres(caso):
    rol, tabla, _, dado = caso["permiso"]
    tablas = (AQUI / "tablas.sql").read_text(encoding="utf-8")
    con_numero = "id      integer GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY"
    if "id      integer PRIMARY KEY" not in tablas:
        raise Falla("tablas.sql cambió: no encuentro la clave de encargos.")
    tablas = tablas.replace("id      integer PRIMARY KEY", con_numero)
    return f"""-- La base del taller en PostgreSQL, con sus permisos. Leelo después de resolver.
CREATE ROLE duenio LOGIN;
CREATE ROLE mostrador LOGIN;
CREATE ROLE informe LOGIN;
CREATE ROLE agente LOGIN;
CREATE DATABASE sombrereria OWNER duenio TEMPLATE template0;
REVOKE ALL ON DATABASE sombrereria FROM PUBLIC;
GRANT CONNECT ON DATABASE sombrereria TO mostrador, informe, agente;
\\connect sombrereria duenio
{tablas}
{cargar_sql(caso['rota'])}
SELECT setval(pg_get_serial_sequence('encargos', 'id'), (SELECT max(id) FROM encargos)) \\g /dev/null
GRANT SELECT, INSERT, UPDATE ON clientes, encargos TO mostrador;
GRANT SELECT, UPDATE ON fieltros TO mostrador;
GRANT SELECT, INSERT ON salidas TO mostrador;
GRANT SELECT ON fieltros, encargos, salidas, clientes_sin_telefono TO informe;
GRANT SELECT ON fieltros, encargos, clientes_sin_telefono TO agente;
GRANT INSERT (cliente, fieltro, piezas) ON encargos TO agente;
GRANT {dado} ON {tabla} TO {rol};
"""


REPARAR = """-- Primero se corre en trabajo/sombrereria.db y después, tal cual, en PostgreSQL.
-- Si algo falla, no queda ningún cambio.
BEGIN;

-- 1. El encargo que sobra.

-- 2. El cambio que quedó sin hacer.

-- 3. La regla que habría frenado la repetición. En una tabla que ya existe se agrega
--    con esta forma: CREATE UNIQUE INDEX nombre_de_la_regla ON tabla (columna);

COMMIT;
"""
PERMISOS_SQL = """-- Se corre como «duenio», en PostgreSQL.

"""


def preparar(numero):
    if TRABAJO.is_symlink() or (TRABAJO.exists() and (not TRABAJO.is_dir() or any(TRABAJO.iterdir()))):
        raise Falla("Ya existe trabajo/. Si usaste el servidor, apagalo. Después mové esa carpeta a otro lugar.")
    caso = armar(numero)
    TRABAJO.mkdir(mode=0o700, exist_ok=True)
    (TRABAJO / "pg").mkdir()
    for nombre in ("sombrereria.db", "original.db"):
        con = sqlite3.connect(TRABAJO / nombre)
        con.executescript((AQUI / "tablas.sql").read_text(encoding="utf-8") + cargar_sql(caso["rota"]))
        con.close()
    recuento = "Piezas contadas a mano en los estantes, con el taller cerrado:\n\n"
    recuento += "".join(f"{f[0]}  {f[1]:<8} {f[3]:>3}\n" for f in caso["sana"]["fieltros"])
    dictamen = "# Escribí después de cada signo igual. Los nombres van como en la base.\n"
    dictamen += "# cambio_que_falta es salida, descuento o estado.\n"
    dictamen += "# permiso_de_mas es SELECT, INSERT, UPDATE o DELETE, no la letra de \\dp.\n"
    dictamen += "".join(f"{campo}=\n" for campo in CAMPOS)
    for nombre, texto in (
        ("numero", f"{numero}\n"), ("recuento.txt", recuento), ("dictamen.txt", dictamen),
        ("reparar.sql", REPARAR), ("permisos.sql", PERMISOS_SQL), ("pg/armar.sql", sql_de_postgres(caso)),
    ):
        with open(TRABAJO / nombre, "w", encoding="utf-8", newline="\n") as archivo:
            archivo.write(texto)
    print(f"Listo: trabajo/ tiene la base número {numero}.\n")
    print(recuento, end="")


def caso_actual():
    try:
        return armar(int((TRABAJO / "numero").read_text(encoding="utf-8")))
    except FileNotFoundError:
        raise Falla("No existe trabajo/. Corré primero bash preparar.sh.") from None


# --- SQLite -----------------------------------------------------------------

def abrir(base):
    """Nunca crea una base vacía por un nombre mal escrito."""
    base = Path(base)
    if not base.is_file():
        raise Falla(f"No existe {base}.")
    con = sqlite3.connect(base.resolve().as_uri() + "?mode=rw", uri=True, isolation_level=None)
    con.execute("PRAGMA foreign_keys = ON")
    return con


def instrucciones(texto):
    """Parte un texto en instrucciones, sin las que son solo comentarios."""
    actual = ""
    for linea in texto.splitlines(keepends=True):
        for parte in re.split(r"(?<=;)", linea):
            actual += parte
            if sqlite3.complete_statement(actual):
                if re.sub(r"--[^\n]*", "", actual).strip(" \t\r\n;"):
                    yield actual.strip()
                actual = ""
    if re.sub(r"--[^\n]*", "", actual).strip():
        yield actual.strip()


def mostrar(cursor):
    if cursor.description:
        print("|".join(c[0] for c in cursor.description))
        filas = cursor.fetchall()
        for fila in filas:
            print("|".join(NULO if v is None else str(v) for v in fila))
        print(f"({len(filas)} {'fila' if len(filas) == 1 else 'filas'})")
    elif cursor.rowcount >= 0:
        print(f"(cambió {cursor.rowcount} {'fila' if cursor.rowcount == 1 else 'filas'})")


def correr(base, que):
    es_archivo = que.endswith(".sql")
    if es_archivo and not Path(que).is_file():
        raise Falla(f"No existe {que}.")
    texto = Path(que).read_text(encoding="utf-8") if es_archivo else que
    con = abrir(base)
    try:
        for instruccion in instrucciones(texto):
            if es_archivo:
                print("> " + re.sub(r"--[^\n]*", "", instruccion).strip().replace("\n", "\n  "))
            mostrar(con.execute(instruccion))
        if con.in_transaction:
            con.execute("ROLLBACK")
            raise Falla("Faltó el COMMIT: no quedó ningún cambio de esa transacción.")
    except sqlite3.Error as error:
        abierta = con.in_transaction
        con.close()
        final = " Se deshizo toda la transacción." if abierta else ""
        raise Falla(f"Error de la base: {error}.{final}") from None
    con.close()


def leer_sqlite(con):
    return {t: [list(f) for f in con.execute(f"SELECT * FROM {t} ORDER BY 1")] for t in TABLAS}


def un_pendiente(datos):
    """Un encargo que se puede armar ahora: sin salida y con piezas suficientes."""
    con_salida = {s[0] for s in datos["salidas"]}
    quedan = {f[0]: f[3] for f in datos["fieltros"]}
    for e in datos["encargos"]:
        if e[6] == "pendiente" and e[0] not in con_salida and quedan[e[4]] >= e[5]:
            return e
    raise Falla("No encuentro ningún encargo pendiente para probar: falta alguno que no tenías que borrar.")


def usos(datos):
    """Lo que el taller hace todos los días: (qué, tiene que andar, instrucciones)."""
    p = un_pendiente(datos)
    talon = next((e[1] for e in datos["encargos"] if e[1] is not None), 1)
    nuevo = "INSERT INTO encargos (talon, dia, cliente, fieltro, piezas) VALUES ({}, '2026-12-01', 2, 'F1', 2)"
    return (
        ("anotar un encargo con un talón nuevo", True, [nuevo.format(9001)]),
        ("anotar dos encargos sin talón", True, [nuevo.format(NULO)] * 2),
        ("anotar dos encargos iguales con talones distintos", True, [nuevo.format(9001), nuevo.format(9002)]),
        ("armar un encargo pendiente, con sus tres cambios", True, [
            f"INSERT INTO salidas VALUES ({p[0]}, {p[5]})",
            f"UPDATE fieltros SET quedan = quedan - {p[5]} WHERE codigo = '{p[4]}'",
            f"UPDATE encargos SET estado = 'armado' WHERE id = {p[0]}"]),
        ("anotar un encargo de un cliente que no existe", False,
         ["INSERT INTO encargos (cliente, fieltro, piezas) VALUES (99, 'F1', 1)"]),
        ("dejar piezas en negativo", False, ["UPDATE fieltros SET quedan = -1 WHERE codigo = 'F6'"]),
        ("anotar un encargo con un talón ya usado", False, [nuevo.format(talon)]),
    )


def probar_usos(con):
    """Los prueba en una copia en memoria: la base no cambia."""
    copia = sqlite3.connect(":memory:", isolation_level=None)
    con.backup(copia)
    copia.execute("PRAGMA foreign_keys = ON")
    for que, tiene_que_andar, sentencias in usos(leer_sqlite(copia)):
        copia.execute("BEGIN")
        error = None
        try:
            for sentencia in sentencias:
                copia.execute(sentencia)
        except sqlite3.IntegrityError as e:
            error = str(e)
        copia.execute("ROLLBACK")
        yield que, tiene_que_andar, error


def usar():
    con = abrir(BASE)
    for que, _, error in probar_usos(con):
        print(f"{'no entra' if error else 'entra   '}  {que}{': ' + error if error else ''}")


# --- PostgreSQL -------------------------------------------------------------

def psql(base, rol, texto, *opciones):
    try:
        socket = (TRABAJO / "pg" / "socket").read_text(encoding="utf-8").strip()
        programas = (TRABAJO / "pg" / "programas").read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        raise Falla("Falta el servidor: corré bash servidor.sh iniciar.") from None
    return subprocess.run(
        [f"{programas}/psql", "-X", "-q", "-At", "-h", socket, "-U", rol, "-d", base, *opciones],
        input=texto, capture_output=True, text=True, encoding="utf-8", check=False)


def preguntar(base, texto):
    salida = psql(base, "postgres", texto, "-v", "ON_ERROR_STOP=1", "-F", "\t", "-P", f"null={NULO}")
    if salida.returncode:
        raise Falla(f"No pude preguntarle a la base {base}: {salida.stderr.strip()}")
    return [linea.split("\t") for linea in salida.stdout.splitlines()]


def intentar(rol, sentencias):
    """Prueba cada una con ese rol, la deshace y devuelve su código."""
    texto = "\\o /dev/null\n" + "".join(f"BEGIN;\n{s};\n\\echo :SQLSTATE\nROLLBACK;\n" for s in sentencias)
    salida = psql("sombrereria", rol, texto)
    codigos = salida.stdout.split()
    if salida.returncode or len(codigos) != len(sentencias):
        raise Falla(f"No pude entrar como {rol}: eso no dice nada de sus permisos. {salida.stderr.strip()}")
    return codigos


def leer_postgres(base):
    datos = {}
    for tabla in TABLAS:
        filas = preguntar(base, f"SELECT * FROM {tabla} ORDER BY 1")
        datos[tabla] = [[None if v == NULO else int(v) if re.fullmatch(r"-?\d+", v) else v for v in f] for f in filas]
    return datos


def tareas(datos):
    """Lo que cada rol tiene que poder hacer."""
    p = un_pendiente(datos)
    return (
        ("mostrador", "ve los clientes con su teléfono", "SELECT * FROM clientes"),
        ("mostrador", "agrega un cliente", "INSERT INTO clientes VALUES (900, 'Prueba', '0')"),
        ("mostrador", "corrige un teléfono", "UPDATE clientes SET telefono = '0' WHERE id = 1"),
        ("mostrador", "anota un encargo", "INSERT INTO encargos (talon, cliente, fieltro, piezas) VALUES (9001, 1, 'F1', 1)"),
        ("mostrador", "marca un encargo armado", f"UPDATE encargos SET estado = 'armado' WHERE id = {p[0]}"),
        ("mostrador", "anota una salida", f"INSERT INTO salidas VALUES ({p[0]}, {p[5]})"),
        ("mostrador", "descuenta piezas", "UPDATE fieltros SET quedan = quedan - 1 WHERE codigo = 'F6'"),
        ("mostrador", "ve las salidas", "SELECT * FROM salidas"),
        ("informe", "ve los fieltros", "SELECT * FROM fieltros"),
        ("informe", "ve los encargos", "SELECT * FROM encargos"),
        ("informe", "ve las salidas", "SELECT * FROM salidas"),
        ("informe", "ve los nombres de los clientes", "SELECT * FROM clientes_sin_telefono"),
        ("agente", "ve los fieltros", "SELECT * FROM fieltros"),
        ("agente", "ve los encargos", "SELECT * FROM encargos"),
        ("agente", "ve los nombres de los clientes", "SELECT * FROM clientes_sin_telefono"),
        ("agente", "anota un encargo", "INSERT INTO encargos (cliente, fieltro, piezas) VALUES (1, 'F1', 1)"),
    )


# Cada una pide el permiso más chico posible: así aparece hasta uno sobre una sola columna.
def prohibidas():
    columnas = {
        "fieltros": ("codigo = 'F1'", "color = 'x'", "compradas = 1", "quedan = 1"),
        "clientes": ("id = 1", "nombre = 'x'", "telefono = '0'"),
        "encargos": ("id = 1", "talon = 1", "dia = '2026-12-01'", "cliente = 1", "fieltro = 'F1'", "piezas = 1", "estado = 'armado'"),
        "salidas": ("encargo = 1", "piezas = 1"),
    }
    for rol in ("mostrador", "informe", "agente"):
        for tabla in TABLAS:
            yield rol, f"DELETE FROM {tabla}"
            yield rol, f"TRUNCATE {tabla}"
            if rol != "mostrador" or tabla == "salidas":
                for columna in columnas[tabla]:
                    yield rol, f"UPDATE {tabla} SET {columna}"
            if not (rol == "mostrador" and tabla != "fieltros") and (rol, tabla) != ("agente", "encargos"):
                yield rol, f"INSERT INTO {tabla} DEFAULT VALUES"
        yield rol, "CREATE TABLE prueba (n integer)"
        yield rol, "UPDATE clientes_sin_telefono SET nombre = 'x'"
        yield rol, "DELETE FROM clientes_sin_telefono"
    yield "informe", "SELECT count(*) FROM clientes"
    yield "agente", "SELECT count(*) FROM clientes"
    yield "agente", "SELECT count(*) FROM salidas"
    for columna, valor in (("id", "900"), ("talon", "9001"), ("dia", "'2026-12-01'"), ("estado", "'armado'")):
        yield "agente", f"INSERT INTO encargos (cliente, fieltro, piezas, {columna}) VALUES (1, 'F1', 1, {valor})"


def por_rol(pruebas):
    """Agrega el código a cada prueba, con una sola conexión por rol."""
    pruebas = list(pruebas)
    codigos = {rol: iter(intentar(rol, [p[-1] for p in pruebas if p[0] == rol])) for rol in dict.fromkeys(p[0] for p in pruebas)}
    return [(*p, next(codigos[p[0]])) for p in pruebas]


def usar_postgres():
    for rol, que, _, codigo in por_rol(tareas(leer_postgres("sombrereria"))):
        print(f"{codigo}  {rol}: {que}")


# --- La revisión ------------------------------------------------------------

class Informe:
    def __init__(self):
        self.pendientes = 0

    def decir(self, esta_bien, que, detalle=""):
        print(f"bien  {que}" if esta_bien else f"MAL   {que}{': ' + detalle if detalle else ''}")
        self.pendientes += not esta_bien


def simple(texto):
    sin_tildes = unicodedata.normalize("NFD", texto.strip().casefold())
    return "".join(c for c in sin_tildes if not unicodedata.combining(c)).strip("'\"«»` ")


def revisar_dictamen(caso, informe):
    puestos = {}
    archivo = TRABAJO / "dictamen.txt"
    if archivo.is_file():
        for linea in archivo.read_text(encoding="utf-8-sig").splitlines():
            if "=" in linea and not linea.lstrip().startswith("#"):
                campo, valor = linea.split("=", 1)
                puestos[campo.strip()] = simple(valor)
    for campo in CAMPOS:
        valor = puestos.get(campo, "")
        if campo == "permiso_de_mas":
            valor = valor.split("(")[0].strip()
        if not valor:
            print(f"falta {campo}")
            informe.pendientes += 1
        else:
            informe.decir(valor == simple(caso["dictamen"][campo]), campo)


def revisar_datos(caso, datos, informe, donde):
    # Quedarse con el otro de los dos repetidos vale si la salida y el estado pasaron a él.
    quedo = {e[0] for e in datos["encargos"]}
    if caso["sobra"] in quedo and caso["vale"] not in quedo:
        for tabla in ("encargos", "salidas"):
            datos[tabla] = sorted(([caso["vale"], *f[1:]] if f[0] == caso["sobra"] else f) for f in datos[tabla])
    detalles = {
        "fieltros": "no están como tendrían que quedar",
        "clientes": "cambiaron, y ninguna falla estaba ahí",
        "encargos": "no quedaron los once de verdad, con su estado",
        "salidas": "no queda una por cada encargo armado, con las piezas que salieron",
    }
    for tabla in TABLAS:
        informe.decir(sorted(datos[tabla], key=str) == sorted(caso["sana"][tabla], key=str), f"{donde}: {tabla}", detalles[tabla])


def revisar():
    caso, informe = caso_actual(), Informe()
    revisar_dictamen(caso, informe)
    con = abrir(BASE)
    revisar_datos(caso, leer_sqlite(con), informe, "SQLite")
    for que, tiene_que_andar, error in probar_usos(con):
        detalle = f"tendría que entrar y da {error}" if tiene_que_andar else "entra, y no tendría que entrar"
        informe.decir((error is None) == tiene_que_andar, f"{'entra' if tiene_que_andar else 'no entra'}: {que}", detalle)
    return informe


FORMA = {
    "tablas y vistas, con su dueño": """SELECT relname, relkind, relowner::regrole FROM pg_class
        WHERE relnamespace = 'public'::regnamespace AND relkind IN ('r', 'v')""",
    "columnas": """SELECT table_name, column_name, data_type, is_nullable, column_default FROM information_schema.columns
        WHERE table_schema = 'public'""",
    "restricciones": """SELECT conrelid::regclass, contype, pg_get_constraintdef(oid) FROM pg_constraint
        WHERE connamespace = 'public'::regnamespace""",
    "índices": "SELECT indexdef FROM pg_indexes WHERE schemaname = 'public'",
    "permisos": """SELECT relname, '', grantee::regrole, privilege_type FROM pg_class, aclexplode(relacl)
        WHERE relnamespace = 'public'::regnamespace AND relkind IN ('r', 'v')
        UNION ALL SELECT relname, attname, grantee::regrole, privilege_type FROM pg_class
        JOIN pg_attribute ON attrelid = pg_class.oid, aclexplode(attacl)
        WHERE relnamespace = 'public'::regnamespace""",
}


def revisar_postgres():
    caso, informe = caso_actual(), Informe()
    datos = leer_postgres("sombrereria")
    revisar_datos(caso, leer_postgres("sombrereria"), informe, "PostgreSQL")
    talones = [e[1] for e in datos["encargos"] if e[1] is not None]
    otro = "INSERT INTO encargos (talon, cliente, fieltro, piezas) VALUES ({}, 1, 'F1', 1)"
    codigos = intentar("mostrador", [otro.format(talones[0]), f"{otro.format(NULO)}; {otro.format(NULO)}"])
    informe.decir(codigos[0] == "23505", "no entra: un talón ya usado", f"dio {codigos[0]}")
    informe.decir(codigos[1] == "00000", "entran: dos encargos sin talón", f"dio {codigos[1]}")
    for rol, que, _, codigo in por_rol(tareas(datos)):
        informe.decir(codigo == "00000", f"{rol} {que}", f"dio {codigo}")
    de_mas = [f"{rol}: {sql} ({codigo})" for rol, sql, codigo in por_rol(prohibidas())
              if codigo not in ("42501", "55000")]
    informe.decir(not de_mas, "ningún rol puede hacer algo que nadie pidió", "; ".join(de_mas))

    if preguntar("postgres", "SELECT 1 FROM pg_database WHERE datname = 'ensayo2'") == []:
        print("falta la base ensayo2: todavía no restauraste una copia nueva")
        informe.pendientes += 1
        return informe
    for que, consulta in FORMA.items():
        informe.decir(sorted(preguntar("sombrereria", consulta)) == sorted(preguntar("ensayo2", consulta)),
                      f"ensayo2, {que}", "no es igual a sombrereria")
    hay = {f[0] for f in preguntar("ensayo2", FORMA["tablas y vistas, con su dueño"])}
    for tabla in TABLAS:
        esta_igual = tabla in hay and preguntar("ensayo2", f"SELECT * FROM {tabla} ORDER BY 1") == preguntar(
            "sombrereria", f"SELECT * FROM {tabla} ORDER BY 1")
        informe.decir(esta_igual, f"ensayo2, filas de {tabla}", "no son las de sombrereria")
    return informe


def terminar(informe):
    print("Está todo." if not informe.pendientes else f"Quedan {informe.pendientes} para mirar.")
    return 1 if informe.pendientes else 0


def main(argumentos):
    try:
        if argumentos[:1] == ["preparar"] and len(argumentos) <= 2:
            numero = argumentos[1] if len(argumentos) == 2 else "1"
            if not re.fullmatch(r"[1-9][0-9]{0,8}", numero):
                raise Falla("El número de base tiene que ser un entero mayor que cero.")
            return preparar(int(numero))
        if argumentos[:1] == ["correr"] and len(argumentos) == 3:
            return correr(argumentos[1], argumentos[2])
        if argumentos == ["usar"]:
            return usar()
        if argumentos == ["usar", "postgres"]:
            return usar_postgres()
        if argumentos == ["revisar"]:
            return terminar(revisar())
        if argumentos == ["revisar", "postgres"]:
            return terminar(revisar_postgres())
    except (Falla, OSError, sqlite3.Error) as error:
        print(error, file=sys.stderr)
        return 1
    print("Uso: python3 sombreros.py preparar [número] | correr <base> <archivo.sql o instrucción> "
          "| usar [postgres] | revisar [postgres]", file=sys.stderr)
    return 2


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
