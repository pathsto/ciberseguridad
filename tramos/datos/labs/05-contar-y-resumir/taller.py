#!/usr/bin/env python3
"""Laboratorio de la clase 5 de Datos: contar y resumir por grupos.

Uso:
  python3 taller.py preparar             crea trabajo/ con la base y los archivos
  python3 taller.py consulta <archivo>   corre una consulta y muestra las filas
  python3 taller.py comprobar [nombre]   comprueba tus consultas, o una sola

Para comprobar no mira cómo está escrita la consulta. Cuenta las filas con
Python, sin SQL, y compara los resultados: primero con los datos de la clase y
después con otros, distintos en cada corrida.
Sale con 0 si todo está bien, con 1 si alguna consulta no da lo esperado y con
2 si no pudo leer algo.
"""
import random
import sqlite3
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
BASE = TRABAJO / "taller.db"
OTRA = TRABAJO / "otra.db"

PEDIDOS = {
    "por-cuenta": (
        "Cuántos intentos fallidos tuvo cada cuenta que falló al menos una vez.",
        ("cuenta", "fallos"),
    ),
    "por-hora": (
        "Cuántos intentos fallidos hubo en cada hora de cada día en que falló alguno.\n"
        "La hora se escribe con su fecha: 2026-09-14 09.",
        ("hora", "fallos"),
    ),
    "tres-o-mas": (
        "Qué cuentas fallaron tres veces o más en una misma hora de un mismo día.",
        ("cuenta", "hora", "fallos"),
    ),
    "equipos": (
        "Para cada cuenta que figura en intentos: cuántos intentos hizo, en cuántos se\n"
        "reconoció el equipo y desde cuántos equipos reconocidos distintos entró o quiso entrar.",
        ("cuenta", "intentos", "con_equipo", "equipos"),
    ),
    "con-areas": (
        "Para cada cuenta que falló al menos una vez: cuántos intentos fallidos tuvo y\n"
        "cuántas áreas puede abrir. Si no puede abrir ninguna, va 0.",
        ("cuenta", "fallos", "areas"),
    ),
    "puerta": (
        "Cuántas veces rechazó la puerta a cada tarjeta que figura en rechazos.",
        ("tarjeta", "veces_rechazada"),
    ),
}


class NoSeLee(Exception):
    pass


# --- La cuenta sin SQL, para comparar ---------------------------------------

def esperado(nombre, base):
    """Devuelve las filas que tiene que dar un pedido, contadas de a una."""
    intentos = base.execute("SELECT cuenta, momento, resultado, equipo FROM intentos").fetchall()
    fallos = [(cuenta, momento[:13]) for cuenta, momento, resultado, _ in intentos if resultado == "falla"]
    if nombre == "por-cuenta":
        return list(Counter(cuenta for cuenta, _ in fallos).items())
    if nombre == "por-hora":
        return list(Counter(hora for _, hora in fallos).items())
    if nombre == "tres-o-mas":
        return [(*grupo, n) for grupo, n in Counter(fallos).items() if n >= 3]
    if nombre == "equipos":
        filas = []
        for cuenta in {fila[0] for fila in intentos}:
            equipos = [fila[3] for fila in intentos if fila[0] == cuenta]
            conocidos = [equipo for equipo in equipos if equipo is not None]
            filas.append((cuenta, len(equipos), len(conocidos), len(set(conocidos))))
        return filas
    if nombre == "con-areas":
        areas = Counter(fila[0] for fila in base.execute("SELECT cuenta FROM permisos"))
        return [(c, n, areas[c]) for c, n in Counter(cuenta for cuenta, _ in fallos).items()]
    veces = Counter()
    for tarjeta, cantidad in base.execute("SELECT tarjeta, veces FROM rechazos"):
        veces[tarjeta] += cantidad
    return list(veces.items())


# --- Los datos ---------------------------------------------------------------

def base_de_la_clase(destino=":memory:"):
    base = sqlite3.connect(str(destino))
    base.executescript((AQUI / "base.sql").read_text(encoding="utf-8"))
    return base


def base_con_otros_datos(azar):
    """Las mismas tablas con otras filas. Siempre trae los casos que confunden."""
    base = base_de_la_clase()
    for tabla in ("intentos", "permisos", "rechazos", "turnos"):
        base.execute(f"DELETE FROM {tabla}")
    sin_area, dos_horas, seguidos, sin_fallos, otra = azar.sample(
        ["abril", "carla", "dante", "emilio", "gema", "hugo", "julia", "olga"], 5)
    equipos = ["pc-1", "pc-2", "tablet"]
    dia_1, dia_2 = "2026-11-02", "2026-11-03"
    comun, tarde = azar.sample(range(8, 20), 2)
    filas = []

    def sumar(cuenta, dia, hora, resultado, cuantos, equipo="cualquiera"):
        for _ in range(cuantos):
            momento = f"{dia} {hora:02}:{azar.randrange(60):02}:{azar.randrange(60):02}"
            donde = azar.choice(equipos) if equipo == "cualquiera" else equipo
            filas.append((momento, cuenta, resultado, donde))

    # Tres o más en una hora, con el equipo sin reconocer.
    sumar(sin_area, dia_1, tarde, "falla", azar.randint(3, 5), None)
    # Tres en la misma hora, pero de dos días.
    sumar(dos_horas, dia_1, comun, "falla", 2)
    sumar(dos_horas, dia_2, comun, "falla", 1, None)
    sumar(dos_horas, dia_2, comun, "bien", azar.randint(1, 3), "pc-1")
    sumar(seguidos, dia_1, comun, "falla", 3, "pc-2")
    sumar(seguidos, dia_1, comun, "bien", 1, "tablet")
    # Cuatro intentos en una hora, sin ningún fallo.
    sumar(sin_fallos, dia_2, tarde, "bien", 4)
    sumar(otra, dia_2, tarde, "falla", azar.randint(1, 2))
    sumar(otra, dia_1, tarde, "bien", azar.randint(1, 3))
    filas.sort(key=lambda fila: fila[0])
    base.executemany(
        "INSERT INTO intentos (momento, cuenta, resultado, equipo) VALUES (?, ?, ?, ?)", filas)
    areas = ["planos", "clientes", "repuestos", "caja"]
    for cuenta, cuantas in ((dos_horas, 2), (seguidos, 3), (sin_fallos, 1), (otra, 1)):
        for area in azar.sample(areas, cuantas):
            base.execute("INSERT INTO permisos VALUES (?, ?)", (cuenta, area))
    for tarjeta in (sin_area, dos_horas, seguidos):
        for hora, veces in ((azar.randint(8, 13), azar.randint(2, 6)), (azar.randint(14, 19), 1)):
            base.execute("INSERT INTO rechazos (desde, tarjeta, veces) VALUES (?, ?, ?)",
                         (f"{dia_1} {hora:02}:00", tarjeta, veces))
    for tarjeta, turno in ((dos_horas, "mañana"), (dos_horas, "tarde"), (seguidos, "tarde")):
        base.execute("INSERT INTO turnos VALUES (?, ?)", (tarjeta, turno))
    base.commit()
    return base


# --- Las consultas -----------------------------------------------------------

def leer_consulta(ruta):
    try:
        texto = Path(ruta).read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as error:
        raise NoSeLee(f"No se pudo leer el archivo: {error}")
    if not any(linea.split("--")[0].strip() for linea in texto.splitlines()):
        raise NoSeLee("El archivo todavía no tiene una consulta.")
    return texto


def correr(base, texto):
    """Devuelve los nombres de las columnas y las filas. No deja cambiar la base."""
    base.execute("PRAGMA query_only = ON")
    try:
        cursor = base.execute(texto)
        filas = cursor.fetchall()
    # Warning es lo que daba Python hasta la versión 3.10 con dos consultas juntas.
    except (sqlite3.Error, sqlite3.Warning) as error:
        raise NoSeLee(f"SQLite no pudo correr la consulta: {error}")
    if cursor.description is None:
        raise NoSeLee("Eso no es una consulta: no devuelve filas.")
    return [columna[0] for columna in cursor.description], filas


def mostrar(columnas, filas):
    textos = [["NULL" if dato is None else str(dato) for dato in fila] for fila in filas]
    anchos = [max(map(len, columna)) for columna in zip(columnas, *textos)]
    for fila in (columnas, ["-" * ancho for ancho in anchos], *textos):
        print(" | ".join(dato.ljust(ancho) for dato, ancho in zip(fila, anchos)).rstrip())
    print(f"({len(filas)} {'fila' if len(filas) == 1 else 'filas'})")


def normalizar(nombre, filas):
    """Acepta la hora escrita como 2026-09-14 09, con T o con :00 al final."""
    if "hora" not in PEDIDOS[nombre][1]:
        return filas
    lugar = PEDIDOS[nombre][1].index("hora")
    arregladas = []
    for fila in filas:
        hora = str(fila[lugar]).replace("T", " ")
        if hora[13:] in ("", ":00", ":00:00", "h"):
            hora = hora[:13]
        arregladas.append((*fila[:lugar], hora, *fila[lugar + 1:]))
    return arregladas


def comparar(nombre, base, texto):
    """Devuelve la lista de diferencias entre la consulta y la cuenta sin SQL."""
    columnas, filas = correr(base, texto)
    pedidas = PEDIDOS[nombre][1]
    if len(columnas) != len(pedidas):
        return [f"se piden {len(pedidas)} columnas ({', '.join(pedidas)}) y salieron {len(columnas)}"]
    salieron = Counter(normalizar(nombre, filas))
    tenian = Counter(esperado(nombre, base))
    sobran, faltan = salieron - tenian, tenian - salieron
    diferencias = [f"no tendría que salir: {' | '.join('NULL' if d is None else str(d) for d in fila)}"
                   for fila in sobran]
    if faltan:
        cantidad = sum(faltan.values())
        diferencias.append("falta 1 fila" if cantidad == 1 else f"faltan {cantidad} filas")
    return diferencias


# --- Los tres usos -----------------------------------------------------------

def preparar():
    if TRABAJO.is_symlink() or (TRABAJO.exists() and (not TRABAJO.is_dir() or any(TRABAJO.iterdir()))):
        raise NoSeLee("Ya hay algo en trabajo. Guardalo en otro lugar antes de empezar de nuevo.")
    TRABAJO.mkdir(exist_ok=True)
    base_de_la_clase(BASE).close()
    for nombre, (pedido, columnas) in PEDIDOS.items():
        lineas = [f"-- {linea}" for linea in pedido.splitlines()]
        lineas.append(f"-- Columnas, en este orden: {', '.join(columnas)}")
        (TRABAJO / f"{nombre}.sql").write_text("\n".join(lineas) + "\n\n", encoding="utf-8")
    print(f"Listo: la base está en trabajo/taller.db y hay {len(PEDIDOS)} archivos .sql para completar.")
    print(f"SQLite que usa Python: {sqlite3.sqlite_version}")


def consulta(ruta):
    if not BASE.is_file():
        raise NoSeLee("No está trabajo/taller.db. Corré primero: python3 taller.py preparar")
    base = sqlite3.connect(BASE.as_uri() + "?mode=ro", uri=True)
    mostrar(*correr(base, leer_consulta(ruta)))


def comprobar(nombres):
    estado = 0
    for nombre in nombres:
        if nombre not in PEDIDOS:
            raise NoSeLee(f"«{nombre}» no es un pedido. Son: {', '.join(PEDIDOS)}.")
    for nombre in nombres:
        try:
            texto = leer_consulta(TRABAJO / f"{nombre}.sql")
            diferencias = comparar(nombre, base_de_la_clase(), texto)
            donde = "con los datos de la clase"
            if not diferencias:
                base = base_con_otros_datos(random.Random())
                diferencias = comparar(nombre, base, texto)
                if diferencias:
                    if OTRA.exists():
                        OTRA.unlink()
                    copia = sqlite3.connect(str(OTRA))
                    base.backup(copia)
                    copia.close()
                    donde = "con los datos de la clase da bien; con otros, guardados en trabajo/otra.db, no"
        except NoSeLee as error:
            print(f"MAL  {nombre}: {error}")
            estado = max(estado, 2)
            continue
        if diferencias:
            print(f"MAL  {nombre}, {donde}:")
            for diferencia in diferencias:
                print(f"       {diferencia}")
            estado = max(estado, 1)
        else:
            print(f"bien {nombre}")
    if estado == 0:
        print("Coinciden con la cuenta hecha sin SQL, con los datos de la clase y con otros.")
    return estado


def principal(argumentos):
    if argumentos == ["preparar"]:
        preparar()
        return 0
    if len(argumentos) == 2 and argumentos[0] == "consulta":
        consulta(argumentos[1])
        return 0
    if argumentos[:1] == ["comprobar"]:
        return comprobar(argumentos[1:] or list(PEDIDOS))
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    # En Windows, la terminal puede no usar UTF-8.
    for salida in (sys.stdout, sys.stderr):
        if hasattr(salida, "reconfigure"):
            salida.reconfigure(encoding="utf-8")
    try:
        sys.exit(principal(sys.argv[1:]))
    except NoSeLee as error:
        print(error, file=sys.stderr)
        sys.exit(2)
