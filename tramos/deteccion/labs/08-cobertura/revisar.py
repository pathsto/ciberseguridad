#!/usr/bin/env python3
"""Revisa lo que escribiste en trabajo/. Uso: python3 revisar.py mano|consulta|decision|todo

Para la consulta no mira cómo está escrita: arma la misma tabla con Python, sin SQL, y compara. Lo hace con los
datos de la clase, con esos datos sin los registros de cada equipo y con otros datos, distintos en cada corrida.
Sale con 0 si todo está bien, con 1 si algo no coincide y con 2 si algo no se pudo leer.
"""
import csv
import random
import re
import sqlite3
import sys
from collections import Counter
from datetime import date, datetime, timedelta

from cobertura import (A_MANO, ESTADOS, FORMATO, TRABAJO, TRABAJOS, NoSeLee, abrir, base_de_la_clase, estado_normal,
                       leer_consulta, tabla_de)


def esperado(base):
    """Arma la tabla sin SQL: recorre las filas de a una."""
    desde, hasta = base.execute("SELECT desde, hasta FROM periodo").fetchone()
    horas = {}
    for fuente, equipo, hora in base.execute("SELECT fuente, equipo, hora FROM eventos WHERE accion = 'señal'"):
        if desde <= hora < hasta:
            horas.setdefault((fuente, equipo), set()).add(hora[:13])
    fuente_de = dict(base.execute("SELECT hipotesis, fuente FROM hipotesis"))
    reglas = {r: (v, h) for r, v, h in base.execute("SELECT regla, version, hipotesis FROM reglas")}
    con_regla = {h for _, h in reglas.values()}
    buenas = set()
    for regla, version, equipo, debia, salio in base.execute(
            "SELECT regla, version, equipo, esperado, salio FROM pruebas"):
        if reglas[regla][0] == version and debia == "avisa" and salio == "avisa":
            buenas.add((reglas[regla][1], equipo))
    filas = []
    for hipotesis, equipo in base.execute("SELECT hipotesis, equipo FROM alcance"):
        if len(horas.get((fuente_de[hipotesis], equipo), ())) < 24:
            estado = "sin dato"
        elif hipotesis not in con_regla:
            estado = "con dato y sin regla"
        else:
            estado = "probada" if (hipotesis, equipo) in buenas else "con regla sin probar"
        filas.append((hipotesis, equipo, estado))
    return filas


def diferencias(salieron, tenian):
    """Dice qué filas mirar, sin decir qué estado va."""
    bien = {f[:2]: f[2] for f in tenian}
    lista = []
    for (hipotesis, equipo, estado), veces in Counter(salieron).items():
        if (hipotesis, equipo) not in bien:
            lista.append(f"{hipotesis} en {equipo}: no tendría que salir, no está en alcance")
        elif estado not in ESTADOS:
            lista.append(f"{hipotesis} en {equipo}: «{estado}» no es uno de los cuatro estados")
        elif estado != bien[hipotesis, equipo]:
            lista.append(f"{hipotesis} en {equipo}: revisá «{estado}»")
        elif veces > 1:
            lista.append(f"{hipotesis} en {equipo}: sale {veces} veces y va una sola")
    estan = {f[:2] for f in salieron}
    lista += [f"{h} en {e}: falta" for h, e in bien if (h, e) not in estan]
    return lista


# --- Otros datos --------------------------------------------------------------

def otros_datos(azar):
    """Las mismas tablas con otras filas, otro día y otros nombres. Siempre trae los casos que confunden."""
    base = base_de_la_clase()
    for tabla in ("eventos", "periodo", "equipos", "hipotesis", "alcance", "formas", "reglas", "pruebas"):
        base.execute(f"DELETE FROM {tabla}")
    inicio = datetime(2027, 1, 1) + timedelta(days=azar.randrange(300))
    base.execute("INSERT INTO periodo VALUES (?, ?)",
                 (inicio.strftime(FORMATO), (inicio + timedelta(days=1)).strftime(FORMATO)))
    equipos = azar.sample(["taller", "deposito", "caja", "sala-1", "sala-2", "porton", "archivo", "cocina"], 7)
    fuentes = ["ingresos", "red", "base"]
    base.executemany("INSERT INTO equipos VALUES (?, '')", [(e,) for e in equipos])
    numero = 0
    for fuente in fuentes:
        # Cada fuente tiene un equipo de cada clase y el resto completos.
        casos = ["nunca", "corto", "hueco", "borde"] + ["completo"] * (len(equipos) - 4)
        azar.shuffle(casos)
        for equipo, caso in zip(equipos, casos):
            falta = azar.randrange(1, 23)
            for n in range(-24, 27):
                if caso == "nunca" or (caso == "corto" and n >= falta) or (caso in ("hueco", "borde") and n == falta):
                    continue
                hora = inicio + timedelta(hours=n)
                # Al que tiene el hueco se le repite una señal: vuelve a haber 24 filas.
                veces = 2 if caso == "hueco" and n == 0 else 1
                primera = f"{fuente}.log:{numero + 1}"
                for vez in range(veces):
                    numero += 1
                    tarde = timedelta(hours=30) if caso == "completo" and n > 20 else timedelta(seconds=3 + vez)
                    base.execute(
                        "INSERT INTO eventos (id, hora, hora_llegada, fuente, equipo, accion, repite)"
                        " VALUES (?, ?, ?, ?, ?, 'señal', ?)",
                        (f"{fuente}.log:{numero}", hora.strftime(FORMATO), (hora + tarde).strftime(FORMATO), fuente, equipo,
                         primera if vez else None))
    prueba = 0
    for n in range(1, 9):
        hipotesis = f"H{n:02}"
        base.execute("INSERT INTO hipotesis VALUES (?, ?, '')", (hipotesis, fuentes[n % 3]))
        alcance = [e for e in equipos if azar.random() < 0.85] or equipos[:1]
        base.executemany("INSERT INTO alcance VALUES (?, ?)", [(hipotesis, e) for e in alcance])
        reglas = [f"R{n}", f"R{n}0"][:0 if n in (3, 4) else 2 if n in (1, 5) else 1]
        for regla in reglas:
            version = azar.randint(2, 4)
            base.execute("INSERT INTO reglas VALUES (?, ?, ?, '')", (regla, version, hipotesis))
            for equipo in equipos:
                tipo = azar.choice(["buena", "buena", "buena", "vieja", "nueva", "callada", "de mas", "fallo", None])
                if tipo is None:
                    continue
                prueba += 1
                probada = version + {"vieja": -1, "nueva": 1}.get(tipo, 0)
                debia = "no avisa" if tipo in ("callada", "de mas") else "avisa"
                salio = "no avisa" if tipo in ("callada", "fallo") else "avisa"
                base.execute("INSERT INTO pruebas VALUES (?, '2027-01-01', ?, ?, ?, ?, ?, ?)",
                             (f"P{prueba}", regla, probada, equipo, None if debia == "no avisa" else "una", debia, salio))
    base.commit()
    return base


# --- Las tres revisiones --------------------------------------------------------

def leer_csv(nombre, columnas):
    try:
        datos = (TRABAJO / nombre).read_bytes()
    except OSError as error:
        raise NoSeLee(f"No se pudo leer {nombre}: {error}")
    try:
        texto = datos.decode("utf-8-sig")
    except UnicodeDecodeError:
        texto = datos.decode("cp1252", errors="replace")  # así guardan algunas planillas de cálculo
    primera = texto.splitlines()[0] if texto.strip() else ""
    separador = max(",;\t", key=primera.count)
    filas = [[d.strip() for d in f] for f in csv.reader(texto.splitlines(), delimiter=separador) if any(map(str.strip, f))]
    if not filas or [d.lower() for d in filas[0][:len(columnas)]] != list(columnas):
        raise NoSeLee(f"{nombre}: la primera línea tiene que ser {','.join(columnas)}")
    for n, fila in enumerate(filas[1:], 2):
        if any(fila[len(columnas):]):
            raise NoSeLee(f"{nombre}, renglón {n}: hay datos de más. Si un texto lleva comas, ponelo entre comillas dobles.")
    return [(f + [""] * len(columnas))[:len(columnas)] for f in filas[1:]]


def revisar_mano():
    filas = [(h.upper(), e.lower(), estado_normal(s)) for h, e, s in leer_csv("a-mano.csv", ("hipotesis", "equipo", "estado"))]
    vacias = sum(not f[2] for f in filas)
    if vacias:
        raise NoSeLee(f"a-mano.csv: faltan {vacias} estados.")
    return diferencias(filas, [f for f in esperado(abrir()) if f[0] in A_MANO]), "la tabla a mano coincide."


def revisar_consulta():
    texto = leer_consulta(TRABAJO / "cobertura.sql")
    base = abrir()
    mal = diferencias(tabla_de(base, texto), esperado(base))
    if mal:
        return mal, ""
    for (equipo,) in base.execute("SELECT equipo FROM equipos ORDER BY equipo").fetchall():
        copia = abrir(copia=True)
        copia.execute("DELETE FROM eventos WHERE equipo = ?", (equipo,))
        mal = diferencias(tabla_de(copia, texto), esperado(copia))
        if mal:
            return [f"con los datos de la clase da bien, pero al quitar los registros de {equipo} no.",
                    f"Mirá qué cambia con: python3 cobertura.py quitar {equipo}"] + mal[:3], ""
    for _ in range(12):
        otra = otros_datos(random.SystemRandom())
        mal = diferencias(tabla_de(otra, texto), esperado(otra))
        if mal:
            destino = TRABAJO / "otra.db"
            if destino.exists():
                destino.unlink()
            guardada = sqlite3.connect(str(destino))
            otra.backup(guardada)
            guardada.close()
            return ["con los datos de la clase da bien y con otros no. Los otros quedaron en trabajo/otra.db.",
                    "¿El día o algún nombre están escritos en la consulta? El período está en la tabla periodo."] + mal[:3], ""
    return [], "la tabla sale de los datos: cambia al quitar cada equipo y sirve con otros datos."


def revisar_decision():
    filas = leer_csv("decision.csv", ("trabajo", "decision", "motivo", "revisar"))
    mal, horas, cierra = [], 0, []
    vistos = Counter(f[0].upper() for f in filas)
    mal += [f"{t}: aparece {n} veces" for t, n in vistos.items() if n > 1]
    mal += [f"{t}: no es un trabajo de la lista" for t in vistos if t not in TRABAJOS]
    mal += [f"{t}: falta" for t in TRABAJOS if t not in vistos]
    for trabajo, decision, motivo, revisar in filas:
        trabajo, decision = trabajo.upper(), decision.lower()
        if trabajo not in TRABAJOS:
            continue
        if decision in ("cerrar", "close"):
            cierra.append(trabajo)
            horas += TRABAJOS[trabajo][0]
        elif decision not in ("aceptar", "accept"):
            mal.append(f"{trabajo}: la decisión es «cerrar» o «aceptar»")
        if not re.search(r"\w", motivo):
            mal.append(f"{trabajo}: falta el motivo")
        if decision in ("aceptar", "accept"):
            try:
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", revisar) or date.fromisoformat(revisar) <= date(2026, 12, 10):
                    raise ValueError
            except ValueError:
                mal.append(f"{trabajo}: falta la fecha de revisión, posterior al 2026-12-10 y escrita así: 2027-01-15")
    if len(cierra) != 2:
        mal.append(f"elegiste {len(cierra)} para cerrar y van dos")
    if horas > 10:
        mal.append(f"{' y '.join(cierra)} suman {horas} horas y hay 10")
    return mal, "dos huecos que entran en 10 horas; los otros cinco, aceptados con motivo y fecha. Si el motivo convence, lo juzgás vos."


REVISIONES = {"mano": revisar_mano, "consulta": revisar_consulta, "decision": revisar_decision}


def main(args):
    pedido = args[0] if args else "todo"
    if len(args) > 1 or pedido not in (*REVISIONES, "todo"):
        print("Uso: bash check.sh [mano|consulta|decision]", file=sys.stderr)
        return 2
    peor = 0
    for nombre in REVISIONES if pedido == "todo" else [pedido]:
        try:
            mal, bien = REVISIONES[nombre]()
        except NoSeLee as error:
            print(f"{nombre}: {error}")
            peor = 2
            continue
        if mal:
            print(f"{nombre}: todavía no.", *mal, sep="\n  ")
            peor = max(peor, 1)
        else:
            print(f"{nombre}: bien, {bien}")
    return peor


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
