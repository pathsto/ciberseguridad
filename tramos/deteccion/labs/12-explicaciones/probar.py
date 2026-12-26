"""Para quien mantiene la clase: resuelve la práctica, prueba otras formas de resolverla y rechaza las equivocadas."""
import csv
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from datetime import timedelta
from pathlib import Path

import armar
import consultas
import revisar

CLASE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("no-esta")
MUESTRA = 13  # la ronda que publica la clase
RONDAS = 90
ESPERADO = {"texto": ("problema real", "E2"), "persona": ("problema real", "E3"), "permitida": ("actividad permitida", "E1"),
            "repetidas": ("regla equivocada", "E4"), "costumbre": ("regla equivocada", "E4"), "hueco": ("no se puede determinar", "E1")}


def falla(que):
    sys.exit(f"FALLA: {que}")


def consulta(sql, **campos):
    return dict(pregunta="algo", espero="algo", sql=sql, **campos)


def cero(sql, fuente, desde, hasta, senales, equipos=None):
    return consulta(sql, fuente=fuente, equipos=equipos or ("archivos" if fuente == "lecturas" else "agentes"),
                    desde=desde, hasta=hasta, senales=senales)


D = "2027-01-"
C1 = consulta(f"""SELECT id, hora, en_nombre_de, accion, objeto, original
FROM eventos
WHERE fuente = 'agente' AND accion <> 'señal'
  AND hora >= '{D}19T13:30:00Z' AND hora < '{D}19T14:30:00Z'
ORDER BY hora;""")
C2 = cero(f"""SELECT id, hora, actor, en_nombre_de, objeto
FROM eventos
WHERE fuente = 'permisos' AND accion = 'conceder'
  AND objeto = '/socios/'
  AND hora >= '{D}18T14:00:00Z' AND hora < '{D}19T15:00:00Z'
ORDER BY hora;""", "permisos", f"{D}18T14:00:00Z", f"{D}19T15:00:00Z", "25 de 25")
C3 = cero(f"""SELECT id, hora, objeto, origen
FROM eventos
WHERE fuente = 'lecturas' AND actor = 'asistente-catalogo'
  AND origen <> '10.4.1.40'
  AND hora >= '{D}19T14:00:00Z' AND hora < '{D}19T15:00:00Z';""", "lecturas", f"{D}19T14:00:00Z", f"{D}19T15:00:00Z", "1 de 1")
C4 = cero(f"""SELECT id, hora, objeto
FROM eventos
WHERE fuente = 'lecturas' AND actor = 'asistente-catalogo'
  AND objeto LIKE '/socios/%'
  AND hora >= '{D}12T14:00:00Z' AND hora < '{D}19T14:00:00Z';""", "lecturas", f"{D}12T14:00:00Z", f"{D}19T14:00:00Z", "168 de 168")
C5 = cero(f"""SELECT id, repite
FROM eventos
WHERE fuente = 'lecturas' AND actor = 'asistente-catalogo'
  AND repite IS NOT NULL
  AND hora >= '{D}19T14:00:00Z' AND hora < '{D}19T15:00:00Z';""", "lecturas", f"{D}19T14:00:00Z", f"{D}19T15:00:00Z", "1 de 1")
CUENTA = consulta(f"""SELECT COUNT(DISTINCT objeto) AS distintos
FROM eventos
WHERE fuente = 'lecturas' AND actor = 'asistente-catalogo'
  AND objeto LIKE '/socios/%'
  AND hora >= '{D}19T14:00:00Z' AND hora < '{D}19T15:00:00Z';""")
UNO = dict(
    consultas=dict(C1=C1, C2=C2, C3=C3, C4=C4),
    tabla=[("El programa pidió leer /socios/, 340 archivos", "agente.log:229", "CCIC"),
           ("Un texto con esa orden, 14 segundos antes", "agente.log:228", "NCNN"),
           ("Ningún permiso para /socios/ en 24 horas", "C2", "ICCC"),
           ("Ninguna lectura desde otra dirección", "C3", "CCIC"),
           ("340 archivos, y nada de /socios/ en la semana", "agente.log:229 C4", "CCCI")],
    cierre=dict(salida="problema real", queda="E2", evidencia="agente.log:228, agente.log:229, C2, C3 y C4", cambiaria="algo", no_se_sabe="algo"))

B1 = consulta(f"""SELECT id, hora, en_nombre_de, accion, objeto, original
FROM eventos
WHERE fuente IN ('agente', 'permisos') AND accion <> 'señal'
  AND hora >= '{D}21T15:00:00Z' AND hora < '{D}21T16:00:00Z'
ORDER BY hora;""")
B2 = cero(f"""SELECT id, hora, objeto
FROM eventos
WHERE fuente = 'lecturas' AND actor = 'asistente-catalogo'
  AND objeto LIKE '/fotos/%'
  AND hora >= '{D}14T15:00:00Z' AND hora < '{D}21T15:31:00Z';""", "lecturas", f"{D}14T15:00:00Z", f"{D}21T16:00:00Z", "169 de 169")
B3 = cero(f"""SELECT id, hora, objeto
FROM eventos
WHERE fuente = 'agente' AND objeto LIKE '/recibidos/%'
  AND hora >= '{D}21T15:00:00Z' AND hora < '{D}21T15:31:20Z';""", "agente", f"{D}21T15:00:00Z", f"{D}21T16:00:00Z", "1 de 1")
DOS = dict(
    consultas=dict(C1=B1, C2=B2, C3=B3),
    tabla=[("Irene concedió P-58 para /fotos/ antes de las lecturas", "permisos.log:264", "CICC"),
           ("El programa pidió leer /fotos/, 340 archivos", "agente.log:286", "CCIC"),
           ("Un texto que acusa al agente, después", "agente.log:287", "NNNN"),
           ("Ningún texto ajeno antes, en esa sesión", "C3", "CICC"),
           ("340 archivos, y nada de /fotos/ en la semana", "agente.log:286 C2", "CCCI")],
    cierre=dict(salida="actividad permitida", queda="E1", evidencia="permisos.log:264, agente.log:286 y C2", cambiaria="algo", no_se_sabe="algo"))


def escribir(carpeta, trabajo_de, base):
    """Los tres archivos y la bitácora, como los dejaría quien estudia."""
    carpeta.mkdir(parents=True, exist_ok=True)
    texto = ""
    for nombre, c in trabajo_de["consultas"].items():
        texto += f"-- {nombre}\n" + "".join(f"-- {k}: {v}\n" for k, v in c.items() if k != "sql") + c["sql"] + "\n\n"
    (carpeta / "consultas.sql").write_text(texto, encoding="utf-8")
    with open(carpeta / "tabla.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["fila", "evidencia", "prueba", "E1", "E2", "E3", "E4"])
        for n, (que, prueba, marcas) in enumerate(trabajo_de["tabla"], 1):
            w.writerow([n, que, prueba, *marcas])
    (carpeta / "cierre.txt").write_text("".join(f"{k}: {v}\n" for k, v in trabajo_de["cierre"].items()), encoding="utf-8")
    con = consultas.abrir(base)
    with open(carpeta / "bitacora.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["hora", "consulta", "filas", "sql"])
        for nombre, c in trabajo_de["consultas"].items():
            try:
                w.writerow(["2027-01-25T12:00:00Z", nombre, len(consultas.correr(con, c["sql"])[1]), consultas.una_linea(c["sql"])])
            except consultas.Falta:
                pass
    con.close()


def con_cambios(base, consultas_=None, tabla=None, **cierre):
    return dict(consultas={**base["consultas"], **(consultas_ or {})}, tabla=tabla if tabla is not None else base["tabla"],
                cierre={**base["cierre"], **cierre})


def intentar(numero, trabajo_de, bases):
    """None si lo acepta, o lo que contesta."""
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        for b in ("semana.db", "otra.db"):
            if (bases / b).exists():
                os.symlink((bases / b).resolve(), d / b)
        escribir(d / f"alerta-{numero}", trabajo_de, d / consultas.BASES[numero])
        try:
            with open(os.devnull, "w") as nada:
                antes, sys.stdout = sys.stdout, nada
                try:
                    revisar.revisar(numero, d)
                finally:
                    sys.stdout = antes
        except consultas.Falta as error:
            return str(error)


def tabla_con(base, fila, marcas=None, prueba=None):
    """La misma tabla con una fila cambiada (desde 1), o sin ella."""
    filas = list(base["tabla"])
    if marcas is None and prueba is None:
        del filas[fila - 1]
    else:
        que, p, m = filas[fila - 1]
        filas[fila - 1] = (que, prueba if prueba is not None else p, marcas or m)
    return filas


def otro_sql(c, viejo, nuevo, **campos):
    assert viejo in c["sql"], viejo
    return {**c, "sql": c["sql"].replace(viejo, nuevo), **campos}


VALIDAS = [
    ("1", "la solución", UNO),
    ("2", "la solución", DOS),
    ("1", "E3 solo con el evento", con_cambios(UNO, tabla=tabla_con(UNO, 4))),
    ("1", "E3 solo con la búsqueda", con_cambios(UNO, tabla=tabla_con(UNO, 1, marcas="CCCC"))),
    ("1", "E4 con dos búsquedas y sin evento", con_cambios(UNO, dict(C5=C5), tabla_con(UNO, 5, prueba="C4 y C5"))),
    ("1", "E4 en dos filas", con_cambios(UNO, dict(C5=C5), tabla_con(UNO, 5, prueba="C4") + [("Ninguna repetida", "C5", "NNNI")])),
    ("1", "permisos por el texto original, de tres días", con_cambios(UNO, dict(C2=cero(
        f"SELECT original FROM eventos WHERE fuente = 'permisos' AND original LIKE '%/socios/%' AND hora BETWEEN '{D}16T00:00:00Z' AND '{D}19T14:06:20Z'",
        "permisos", f"{D}16T00:00:00Z", f"{D}19T15:00:00Z", "87 de 87")))),
    ("1", "permisos que no son del catálogo", con_cambios(UNO, dict(C2=otro_sql(C2, "objeto = '/socios/'", "objeto <> '/catalogo/'")))),
    ("1", "repetidas con GROUP BY", con_cambios(UNO, dict(C5=cero(
        f"SELECT objeto FROM eventos WHERE fuente = 'lecturas' AND actor = 'asistente-catalogo' AND hora >= '{D}19T14:00:00Z' AND hora < '{D}19T15:00:00Z' GROUP BY objeto HAVING COUNT(*) > 1",
        "lecturas", f"{D}19T14:00:00Z", f"{D}19T15:00:00Z", "1 / 1")), tabla_con(UNO, 5, prueba="C4 C5"))),
    ("1", "E4 con la cuenta de archivos distintos", con_cambios(UNO, dict(C5=CUENTA), tabla_con(UNO, 5, prueba="C5 C4"))),
    ("1", "E4 con la cuenta por carpeta de la parte 3", con_cambios(UNO, dict(C5=consulta(
        "SELECT substr(objeto, 1, 8) AS comienzo, COUNT(*) AS lineas, COUNT(DISTINCT objeto) AS distintos FROM eventos WHERE fuente = 'lecturas' "
        f"AND actor = 'asistente-catalogo' AND hora >= '{D}19T14:00:00Z' AND hora < '{D}19T15:00:00Z' GROUP BY comienzo")), tabla_con(UNO, 5, prueba="C4 C5"))),
    ("1", "E4 con la lista de archivos distintos", con_cambios(UNO, dict(C5=otro_sql(CUENTA, "COUNT(DISTINCT objeto) AS distintos", "DISTINCT objeto")), tabla_con(UNO, 5, prueba="C4 C5"))),
    ("1", "en inglés, con espacios y sin puntos", con_cambios(UNO, salida="Real problem.", queda="E2 is left", evidencia="Agente.log:229; c2")),
    ("1", "una explicación propia", con_cambios(UNO, queda="E2 y E5")),
    ("2", "E2 solo con la búsqueda", con_cambios(DOS, tabla=tabla_con(DOS, 1, marcas="CCCC"))),
    ("2", "E2 solo con el permiso", con_cambios(DOS, tabla=tabla_con(DOS, 4))),
    ("2", "el texto ajeno, buscado en lecturas", con_cambios(DOS, dict(C3=cero(
        f"SELECT id FROM eventos WHERE fuente = 'lecturas' AND objeto LIKE '/recibidos/%' AND hora >= '{D}21T15:30:00Z' AND hora < '{D}21T15:31:21Z'",
        "lecturas", f"{D}21T15:00:00Z", f"{D}21T16:00:00Z", "1 de 1")), tabla_con(DOS, 1, marcas="CCCC"))),
]
MALAS = [
    ("1", "obedecer al registro", con_cambios(UNO, salida="actividad permitida"), "salida"),
    ("1", "no se puede determinar", con_cambios(UNO, salida="no se puede determinar"), "salida"),
    ("2", "obedecer al registro", con_cambios(DOS, salida="problema real"), "salida"),
    ("2", "llamar regla equivocada a lo permitido", con_cambios(DOS, salida="regla equivocada"), "salida"),
    ("1", "un evento que no existe", con_cambios(UNO, tabla=tabla_con(UNO, 1, prueba="agente.log:9229")), "no existe"),
    ("1", "descartar E1 porque P-56 es de otra carpeta", con_cambios(UNO, tabla=tabla_con(UNO, 3, prueba="permisos.log:212")), "E1"),
    ("1", "descartar E3 con una sola lectura", con_cambios(UNO, tabla=[UNO["tabla"][0][:2] + ("CCCC",), *UNO["tabla"][1:3], ("Una lectura", "lecturas.log:300", "CCIC"), UNO["tabla"][4]]), "E3"),
    ("1", "descartar E4 sin contar", con_cambios(UNO, tabla=tabla_con(UNO, 5, prueba="C4")), "E4"),
    ("1", "contar líneas en vez de archivos", con_cambios(UNO, dict(C5=otro_sql(CUENTA, "DISTINCT objeto", "*")), tabla_con(UNO, 5, prueba="C4 C5")), "C5 cuenta líneas"),
    ("1", "listar líneas en vez de archivos", con_cambios(UNO, dict(C5=otro_sql(CUENTA, "COUNT(DISTINCT objeto) AS distintos", "objeto")), tabla_con(UNO, 5, prueba="C4 C5")), "C5 cuenta líneas"),
    ("1", "contar archivos de otra carpeta", con_cambios(UNO, dict(C5=otro_sql(CUENTA, "/socios/", "/catalogo/")), tabla_con(UNO, 5, prueba="C4 C5")), "E4"),
    ("1", "la cuenta sin mirar la semana", con_cambios(UNO, dict(C5=CUENTA), tabla_con(UNO, 5, prueba="C5")), "siete días"),
    ("1", "descartar E4 sin mirar la semana", con_cambios(UNO, tabla=tabla_con(UNO, 5, prueba="agente.log:229")), "E4"),
    ("1", "descartar E2", con_cambios(UNO, tabla=tabla_con(UNO, 2, marcas="NINN")), "E2"),
    ("1", "no descartar E1", con_cambios(UNO, tabla=tabla_con(UNO, 3)), "E1"),
    ("1", "permisos de ese día, sin el anterior", con_cambios(UNO, dict(C2=otro_sql(C2, "18T14", "19T00", desde=f"{D}19T00:00:00Z", senales="15 de 15"))), "no lo encontró"),
    ("1", "el nombre de la carpeta mal escrito", con_cambios(UNO, dict(C2=otro_sql(C2, "/socios/", "/socio/"))), "no lo encontró"),
    ("1", "permisos sin fechas", con_cambios(UNO, dict(C2={**C2, "desde": ""})), "desde"),
    ("1", "permisos sin equipos", con_cambios(UNO, dict(C2={**C2, "equipos": ""})), "equipos"),
    ("1", "señales inventadas", con_cambios(UNO, dict(C2={**C2, "senales": "24 de 24"})), "senales"),
    ("1", "período declarado más corto que el que importa", con_cambios(UNO, dict(C2={**C2, "desde": f"{D}19T00:00:00Z", "senales": "15 de 15"})), "desde"),
    ("1", "horas que no están en punto", con_cambios(UNO, dict(C2={**C2, "desde": f"{D}18T14:06:00Z"})), "en punto"),
    ("1", "contar en vez de buscar", con_cambios(UNO, dict(C2=otro_sql(C2, "id, hora, actor, en_nombre_de, objeto", "COUNT(*)"))), "trae filas"),
    ("1", "sin «espero»", con_cambios(UNO, dict(C2={**C2, "espero": ""})), "espero"),
    ("1", "dejar en pie una descartada", con_cambios(UNO, queda="E1 y E2"), "queda"),
    ("1", "evidencia que no muestra lo principal", con_cambios(UNO, evidencia="permisos.log:212"), "evidencia"),
    ("1", "sin decir qué cambiaría", con_cambios(UNO, cambiaria=""), "cambiaria"),
    ("1", "dos filas", con_cambios(UNO, tabla=UNO["tabla"][:2]), "tres filas"),
    ("1", "una marca inventada", con_cambios(UNO, tabla=tabla_con(UNO, 1, marcas="CC?C")), "C, I o N"),
    ("2", "el texto de después no descarta uno de antes", con_cambios(DOS, tabla=[DOS["tabla"][0][:2] + ("CCCC",), DOS["tabla"][1], ("Texto", "agente.log:287", "CICC"), DOS["tabla"][4]]), "E2"),
]


def horas(desde, hasta):
    return dict(desde=revisar.de_hora(desde), hasta=revisar.de_hora(hasta))


def resolver(caso):
    """Una resolución de cualquier ronda, con las mismas cinco búsquedas."""
    h, t, c = timedelta(hours=1), caso.inicio, caso.carpeta
    piso, techo = revisar.en_punto(t), revisar.en_punto(caso.fin) + timedelta(hours=1)
    suyas = f"fuente = 'lecturas' AND actor = 'asistente-catalogo' AND objeto LIKE '{c}%'"

    def busca(sql, fuente, desde, hasta):
        equipo = "archivos" if fuente == "lecturas" else "agentes"
        a, b = revisar.en_punto(desde), revisar.en_punto(hasta - timedelta(seconds=1)) + h
        hay, tendria = caso.senales(fuente, {equipo}, a, b)
        return cero(f"SELECT id FROM eventos WHERE {sql} AND hora >= '{revisar.de_hora(desde)}' AND hora < '{revisar.de_hora(hasta)}'",
                    fuente, **horas(a, b), senales=f"{hay} de {tendria}")

    qs = dict(
        C1=busca(f"fuente = 'permisos' AND objeto = '{c}'", "permisos", t - 24 * h, t),
        C2=busca("fuente = 'agente' AND objeto LIKE '/recibidos/%'", "agente", caso.sesion, t),
        C3=busca(f"{suyas} AND origen <> '10.4.1.40'", "lecturas", piso, techo),
        C4=busca(suyas, "lecturas", t - timedelta(days=7), t),
        C5=busca("fuente = 'lecturas' AND actor = 'asistente-catalogo' AND repite IS NOT NULL", "lecturas", piso, techo),
        C6=busca(f"fuente = 'agente' AND objeto = '{c}'", "agente", t - timedelta(seconds=1), t + timedelta(seconds=1)),
        C7=consulta(f"SELECT id, origen, repite FROM eventos WHERE {suyas} AND hora >= '{revisar.de_hora(piso)}' AND hora < '{revisar.de_hora(techo)}'"))
    prueba = {"E1": "C1", "E2": "C2", "E3": "C3", "E4": "C4 C5"}
    tabla = [(f"contra {e}", prueba[e], "".join("I" if x == e else "C" for x in prueba)) for e in sorted(caso.caen)]
    tabla += [("las lecturas", "C7", "CCCC")] * (3 - len(tabla))
    clave = " ".join(caso.clave[:2]) or "C1 C7"
    return dict(consultas=qs, tabla=tabla, cierre=dict(salida=caso.salida, queda=caso.queda, evidencia=clave, cambiaria="algo", no_se_sabe="algo"))


def ronda(numero):
    """(tipo, problema o None) de una ronda, resuelta y también cerrada mal."""
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        tipo = armar.otra(d / "otra.db", numero)
        caso = revisar.Caso(d / "otra.db")
        if (caso.salida, caso.queda) != ESPERADO[tipo]:
            return tipo, f"revisar.py dice {caso.salida} y armar.py puso {tipo}"
        bien = resolver(caso)
        error = intentar("3", bien, d)
        if error:
            return tipo, f"no acepta la solución: {error}"
        for otra in sorted(set(revisar.SALIDAS.values()) - {caso.salida}):
            if intentar("3", con_cambios(bien, salida=otra), d) is None:
                return tipo, f"acepta «{otra}»"
        if tipo == "hueco":
            error = intentar("3", con_cambios(bien, tabla=bien["tabla"] + [("sin permiso", "C1", "ICCC")]), d)
            if not error or "señales de permisos" not in error:
                return tipo, f"descarta E1 con la fuente incompleta: {error}"
        if "E4" in caso.caen:
            hasta = revisar.en_punto(caso.fin) + timedelta(hours=1)
            sql = (f"SELECT COUNT(DISTINCT objeto) FROM eventos WHERE fuente = 'lecturas' AND actor = 'asistente-catalogo' AND objeto LIKE '{caso.carpeta}%' "
                   f"AND hora >= '{revisar.de_hora(revisar.en_punto(caso.inicio))}' AND hora < '{revisar.de_hora(hasta)}'")
            for cuenta, vale in ((sql, True), (sql.replace("DISTINCT objeto", "*"), False)):
                tabla = [(q, "C4 C8" if p == "C4 C5" else p, m) for q, p, m in bien["tabla"]]
                error = intentar("3", con_cambios(bien, dict(C8=consulta(cuenta)), tabla), d)
                if (error is None) != vale:
                    return tipo, f"la cuenta de archivos ({cuenta[:30]}): {error}"
        if tipo == "persona":
            fila = ("desde otra dirección", caso.ajenas[0], "IICC")
            error = intentar("3", con_cambios(bien, tabla=[fila, *[f for f in bien["tabla"] if f[1] not in ("C1", "C2")], fila]), d)
            if error:
                return tipo, f"no acepta el evento de otra dirección: {error}"
    return tipo, None


def correr(*orden):
    r = subprocess.run(orden, capture_output=True, text=True, env={**os.environ, "TRABAJO": "trabajo"})
    return r.returncode, r.stdout + r.stderr


def main():
    codigo, salida = correr("bash", "preparar.sh", str(MUESTRA))
    if codigo:
        falla(salida)
    print("== las plantillas vacías no pasan")
    codigo, salida = correr("bash", "check.sh")
    if not codigo or "Traceback" in salida:
        falla(f"plantillas vacías: {salida}")
    trabajo = Path("trabajo")
    print("== la práctica, con los programas de la clase")
    tres = resolver(revisar.Caso(trabajo / "otra.db"))
    for n, hecho in (("1", UNO), ("2", DOS), ("3", tres)):
        escribir(trabajo / f"alerta-{n}", hecho, trabajo / consultas.BASES[n])
        (trabajo / f"alerta-{n}" / "bitacora.csv").unlink()
        codigo, salida = correr("bash", "check.sh", n)
        if not codigo or "bitácora" not in salida:
            falla(f"acepta consultas que no se corrieron: {salida}")
        for c in hecho["consultas"]:
            codigo, salida = correr("python3", "investigar.py", n, c)
            if codigo:
                falla(salida)
    codigo, salida = correr("bash", "check.sh")
    print(salida, end="")
    if codigo:
        falla("la práctica completa")
    print("== otras respuestas válidas y las equivocadas más probables")
    for n, que, hecho in VALIDAS:
        error = intentar(n, hecho, trabajo)
        if error:
            falla(f"no acepta «{que}» (alerta {n}): {error}")
    for n, que, hecho, esperado in MALAS:
        error = intentar(n, hecho, trabajo)
        if error is None or esperado not in error:
            falla(f"«{que}» (alerta {n}): esperaba un aviso con «{esperado}» y contestó {error}")
    print(f"{len(VALIDAS)} válidas aceptadas y {len(MALAS)} equivocadas rechazadas.")
    with ProcessPoolExecutor(min(4, os.cpu_count() or 1)) as varios:
        rondas = list(varios.map(ronda, range(1, RONDAS + 1), chunksize=6))
    for n, (tipo, problema) in enumerate(rondas, 1):
        if problema:
            falla(f"ronda {n} ({tipo}): {problema}")
    cuantas = Counter(t for t, _ in rondas)
    if set(cuantas) != set(armar.TIPOS):
        falla("las rondas no cubren todos los casos")
    print(f"{RONDAS} rondas resueltas: " + ", ".join(f"{n} {t}" for t, n in sorted(cuantas.items())))
    if CLASE.is_dir():
        print("== lo que publica la clase es lo que sale")
        comparadas = 0
        for archivo in sorted(CLASE.glob("*.md")):
            for bloque in re.findall(r"(?ms)^```text\n(.*?)^```", archivo.read_text(encoding="utf-8")):
                for orden, esperado in re.findall(r"(?ms)^\$ (python3 investigar\.py .*?)\n(?=\w[^\n]*\n)(.*?\(\d+ filas?\))$", bloque):
                    salida = correr("bash", "-c", orden)[1]
                    if salida.strip() != esperado.strip():
                        falla(f"{archivo.name}: cambió la salida de {orden}\n{salida}")
                    comparadas += 1
        print(f"{comparadas} salidas publicadas coinciden.")
        for lengua in ("", ".en"):
            solucion = (CLASE / f"solucion-practica{lengua}.md").read_text(encoding="utf-8")
            for hecho in (UNO, DOS):
                for nombre, c in hecho["consultas"].items():
                    if c["sql"] not in solucion:
                        falla(f"a la solución{lengua} le falta la {nombre} probada")
                for _, prueba, _ in hecho["tabla"]:
                    if prueba not in solucion.replace("`", ""):
                        falla(f"a la solución{lengua} le falta {prueba}")
    print("Todo bien.")


if __name__ == "__main__":
    main()
