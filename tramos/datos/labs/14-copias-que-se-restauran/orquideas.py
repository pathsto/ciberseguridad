#!/usr/bin/env python3
"""Prepara las bases de la clase, usa una de ellas, corre SQL y revisa tus copias."""
import os
import sqlite3
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
BASE = TRABAJO / "orquideario.db"
GENEROS = ("Cattleya", "Miltonia", "Oncidium", "Zygopetalum")
PLANTAS = 600
FLORACIONES = 40


class Falla(Exception):
    """Algo que quien estudia puede corregir."""


def cargar(conexion):
    """El orquideario como estaba antes de la ronda 8."""
    conexion.executescript((AQUI / "crear.sql").read_text(encoding="utf-8"))
    conexion.executemany(
        "INSERT INTO plantas VALUES (?, ?, ?, 7)",
        [(i, GENEROS[i % 4], "norte" if i <= 350 else "sur") for i in range(1, PLANTAS + 1)],
    )
    conexion.executemany(
        "INSERT INTO floraciones VALUES (?, ?, ?)",
        [(i, i * 13, f"2026-09-{(i - 1) % 30 + 1:02d}") for i in range(1, FLORACIONES + 1)],
    )
    conexion.commit()


def sidreria(carpeta):
    """El caso de la parte 4: la base de hoy y tres copias."""
    carpeta.mkdir()
    trasiego_tanque = "UPDATE tanques SET litros = litros - 800 WHERE id = 1"
    trasiego_barricas = "UPDATE barricas SET litros = litros + 100 WHERE id <= 8"
    descuido = "UPDATE barricas SET manzana = 'Verde Doncella'"
    casos = {
        "lunes": (40, []),
        "martes": (46, [trasiego_tanque]),
        "miercoles": (49, [trasiego_tanque, trasiego_barricas, descuido]),
        "hoy": (52, [trasiego_tanque, trasiego_barricas, descuido]),
    }
    manzanas = ("Raxao", "Regona", "Verde Doncella")
    for nombre, (mediciones, cambios) in casos.items():
        conexion = sqlite3.connect(carpeta / f"{nombre}.db")
        conexion.executescript(
            "CREATE TABLE tanques (id INTEGER PRIMARY KEY, litros INTEGER NOT NULL CHECK (litros >= 0));"
            "CREATE TABLE barricas (id INTEGER PRIMARY KEY, manzana TEXT NOT NULL,"
            " litros INTEGER NOT NULL CHECK (litros >= 0));"
            "CREATE TABLE mediciones (id INTEGER PRIMARY KEY,"
            " barrica INTEGER NOT NULL REFERENCES barricas (id), densidad INTEGER NOT NULL);"
        )
        conexion.executemany("INSERT INTO tanques VALUES (?, ?)", [(1, 1600), (2, 700), (3, 500)])
        conexion.executemany(
            "INSERT INTO barricas VALUES (?, ?, ?)",
            [(i, manzanas[i % 3], 0 if i <= 8 else 200) for i in range(1, 25)],
        )
        conexion.executemany(
            "INSERT INTO mediciones VALUES (?, ?, ?)",
            [(i, i % 16 + 9, 1050 - i) for i in range(1, mediciones + 1)],
        )
        for cambio in cambios:
            conexion.execute(cambio)
        conexion.commit()
        conexion.close()


def nueva():
    if TRABAJO.is_symlink() or TRABAJO.exists():
        raise Falla("Ya existe trabajo/. Movela a otro lugar antes de empezar de nuevo.")
    TRABAJO.mkdir()
    conexion = sqlite3.connect(BASE)
    cargar(conexion)
    conexion.close()
    os.chmod(BASE, 0o600)
    sidreria(TRABAJO / "sidreria")
    print("Listo: trabajo/orquideario.db y las cuatro bases de trabajo/sidreria/.")


def abrir(base, modo="rw"):
    """Abre una base que ya existe: nunca crea una vacía por un nombre mal escrito."""
    base = Path(base)
    if not base.is_file():
        raise Falla(f"No existe {base}.")
    # Sin espera: si otra conexión tiene la base trabada, avisa enseguida.
    return sqlite3.connect(
        base.resolve().as_uri() + f"?mode={modo}", uri=True, timeout=0, isolation_level=None
    )


def pausa(texto):
    print(texto, flush=True)
    try:
        input("    Hacé lo tuyo en la otra terminal. Enter para seguir: ")
    except EOFError:
        raise Falla("\nSe cerró la entrada: lo que no estaba confirmado se deshace.") from None


def usar():
    """El programa del orquideario: una ronda de abono y los cambios de la tarde."""
    conexion = abrir(BASE)
    if conexion.execute("SELECT MAX(ronda) FROM plantas").fetchone()[0] != 7:
        raise Falla("La ronda 8 ya está anotada. Para repetir, mové trabajo/ y corré preparar.sh.")
    # Con poca memoria, SQLite pasa al archivo una parte de los cambios antes del COMMIT.
    conexion.execute("PRAGMA cache_size = 5")
    conexion.execute("BEGIN IMMEDIATE")
    conexion.execute("UPDATE plantas SET ronda = 8 WHERE id <= 10")
    pausa("Momento 1. Ronda 8 empezada: 10 plantas de 600, sin COMMIT.")
    conexion.execute("UPDATE plantas SET ronda = 8 WHERE id > 10")
    pausa("Momento 2. Las 600 cambiadas, sin COMMIT. El archivo está a medio escribir.")
    conexion.execute("COMMIT")
    pausa("Momento 3. COMMIT: la ronda 8 quedó guardada.")
    conexion.execute("BEGIN")
    conexion.execute("INSERT INTO plantas VALUES (601, 'Cattleya', 'sur', 8)")
    conexion.execute("DELETE FROM floraciones WHERE id = 12")
    conexion.execute("INSERT INTO floraciones VALUES (41, 601, '2026-10-03')")
    conexion.execute("COMMIT")
    conexion.close()
    print("Fin del día. Hubo otros cambios después de la ronda.")


def correr(base, texto):
    """Corre un archivo .sql o un texto, y muestra las filas como la consola."""
    if texto.endswith(".sql"):
        try:
            texto = Path(texto).read_text(encoding="utf-8-sig")
        except OSError as error:
            raise Falla(f"No pude leer {texto}: {error.strerror}") from None
    conexion = abrir(base)
    pendiente = ""
    for trozo in (texto.rstrip().rstrip(";") + ";").split(";")[:-1]:
        pendiente += trozo + ";"
        if not sqlite3.complete_statement(pendiente):
            continue
        try:
            for fila in conexion.execute(pendiente):
                print("|".join("" if valor is None else str(valor) for valor in fila))
        except (sqlite3.Error, sqlite3.Warning) as error:
            raise Falla(f"Error: {error}") from None
        pendiente = ""
    conexion.close()
    if pendiente.strip():
        raise Falla("Error: la instrucción no está completa.")


def contenido(conexion):
    return {
        "plantas": set(conexion.execute("SELECT id, genero, sala, ronda FROM plantas")),
        "floraciones": set(conexion.execute("SELECT id, planta, fecha FROM floraciones")),
    }


def reglas_que_faltan(conexion):
    """Prueba filas malas sobre una copia en memoria, sin tocar el archivo."""
    memoria = sqlite3.connect(":memory:", isolation_level=None)
    conexion.backup(memoria)
    memoria.execute("PRAGMA foreign_keys = ON")
    malas = {
        "la clave de plantas": "INSERT INTO plantas VALUES (1, 'Miltonia', 'sur', 7)",
        "la sala permitida": "INSERT INTO plantas VALUES (9001, 'Miltonia', 'oeste', 7)",
        "el género obligatorio": "INSERT INTO plantas VALUES (9002, NULL, 'sur', 7)",
        "la planta que tiene que existir": "INSERT INTO floraciones VALUES (9003, 9999, '2026-10-01')",
    }
    faltan = []
    for regla, mala in malas.items():
        try:
            memoria.execute(mala)
        except sqlite3.IntegrityError:
            continue
        faltan.append(regla)
    memoria.close()
    return faltan


def problema_de(ruta, buena):
    """Qué tiene de malo una copia del momento 1. None si está bien."""
    conexion = abrir(ruta, "ro")
    try:
        if conexion.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            return "integrity_check no da ok: el archivo está dañado"
        tiene = contenido(conexion)
        rondas = {fila[3] for fila in tiene["plantas"]}
        if len(rondas) > 1:
            return "mezcla rondas: es un estado que la base nunca confirmó"
        if rondas == {8}:
            return "tiene la ronda 8: no es del momento 1"
        for tabla, filas in buena.items():
            faltan, sobran = len(filas - tiene[tabla]), len(tiene[tabla] - filas)
            if faltan or sobran:
                return f"{tabla}: faltan {faltan} filas y sobran {sobran}"
        faltan = reglas_que_faltan(conexion)
        if faltan:
            return "no hace cumplir " + ", ".join(faltan)
    except sqlite3.Error as error:
        return f"SQLite no la puede leer: {error}"
    finally:
        conexion.close()
    if os.name == "posix":
        de_mas = ruta.stat().st_mode & 0o077 & ~BASE.stat().st_mode
        if de_mas:
            return "la pueden abrir más cuentas que a la original: mirá ls -l"
    return None


def revisar():
    memoria = sqlite3.connect(":memory:")
    cargar(memoria)
    buena = contenido(memoria)
    resultados = {}
    original = abrir(BASE, "ro")
    try:
        ahora = contenido(original)
        if {fila[3] for fila in ahora["plantas"]} != {8} or len(ahora["plantas"]) != PLANTAS + 1:
            resultados["orquideario.db"] = (
                "no está como la deja el programa al terminar: ¿llegó al final, o restauraste encima?"
            )
        else:
            resultados["orquideario.db"] = None
    except sqlite3.Error as error:
        resultados["orquideario.db"] = f"SQLite no la puede leer: {error}"
    original.close()
    for nombre in ("copia-1.db", "restaurada.db"):
        ruta = TRABAJO / nombre
        if ruta.is_symlink() or (ruta.exists() and ruta.stat().st_nlink > 1):
            resultados[nombre] = "es otro nombre del mismo archivo, no una copia"
        elif not ruta.is_file():
            resultados[nombre] = "no existe todavía"
        else:
            resultados[nombre] = problema_de(ruta, buena)
    for nombre, problema in resultados.items():
        print(f"bien  {nombre}" if problema is None else f"MAL   {nombre}: {problema}")
    return 1 if any(resultados.values()) else 0


def main(argumentos):
    if argumentos == ["nueva"]:
        nueva()
    elif argumentos == ["usar"]:
        usar()
    elif argumentos == ["revisar"]:
        return revisar()
    elif len(argumentos) == 3 and argumentos[0] == "correr":
        correr(argumentos[1], argumentos[2])
    else:
        print('Uso: orquideas.py nueva | usar | correr <base> <archivo.sql o "SQL"> | revisar', file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        if hasattr(salida, "reconfigure"):
            salida.reconfigure(encoding="utf-8")
    try:
        sys.exit(main(sys.argv[1:]))
    except Falla as error:
        print(error, file=sys.stderr)
        sys.exit(2)
    except KeyboardInterrupt:
        print("\nCortado: lo que no estaba confirmado se deshace.", file=sys.stderr)
        sys.exit(130)
