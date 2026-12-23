"""Prepara la base del taller, la muestra y revisa tu programa.

  python3 taller.py nueva     vuelve la base al comienzo; no toca tu mover.py
  python3 taller.py ver       muestra las gubias de cada sede y la suma
  python3 taller.py caso      arma la base de la parte 5
  python3 taller.py revisar   prueba trabajo/mover.py en bases temporales
"""
import os
import random
import runpy
import shutil
import sqlite3
import subprocess
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
TRABAJO = os.environ.get("TRABAJO") or os.path.join(AQUI, "trabajo")


def leer(nombre):
    with open(os.path.join(AQUI, nombre), encoding="utf-8") as archivo:
        return archivo.read()


def crear(ruta, guion):
    """Crea la base de cero. El -journal se va con ella: solo no sirve."""
    for resto in (ruta, ruta + "-journal"):
        if os.path.exists(resto):
            os.remove(resto)
    con = sqlite3.connect(ruta)
    con.executescript(leer(guion))
    con.commit()
    con.close()


def sedes(ruta):
    con = sqlite3.connect(ruta)
    filas = con.execute("SELECT sede, gubias, ganchos FROM sedes ORDER BY sede").fetchall()
    con.close()
    return filas


def nueva():
    os.makedirs(TRABAJO, exist_ok=True)
    crear(os.path.join(TRABAJO, "gubias.db"), "crear.sql")
    programa = os.path.join(TRABAJO, "mover.py")
    if os.path.exists(programa):
        print("Base nueva. Tu mover.py quedó como estaba.")
    else:
        shutil.copyfile(os.path.join(AQUI, "mover.py"), programa)
        print("Base nueva, y una copia de mover.py para que la cambies, en trabajo/.")


def caso():
    os.makedirs(TRABAJO, exist_ok=True)
    crear(os.path.join(TRABAJO, "caso.db"), "crear-caso.sql")
    print("Base del caso nueva, en trabajo/caso.db.")


def ver():
    ruta = os.path.join(TRABAJO, "gubias.db")
    if not os.path.exists(ruta):
        sys.exit("No hay base. Empezá con: python3 taller.py nueva")
    filas = sedes(ruta)
    print("sede    gubias  ganchos")
    for sede, gubias, ganchos in filas:
        print(f"{sede:<8}{gubias:>6}{ganchos:>9}")
    print(f"{'suma':<8}{sum(fila[1] for fila in filas):>6}")


def correr(programa, registro, corte, argumentos):
    """Corre el programa anotando cada instrucción que le llega a SQLite.

    Con corte=N, cierra el proceso de golpe justo antes de la instrucción N.
    """
    conectar = sqlite3.connect
    cuenta = 0

    def anotar(instruccion):
        nonlocal cuenta
        cuenta += 1
        if cuenta == corte:
            os._exit(9)
        with open(registro, "a", encoding="utf-8") as archivo:
            archivo.write(" ".join(instruccion.split()) + "\n")

    def conectar_y_anotar(*lugar, **opciones):
        con = conectar(*lugar, **opciones)
        con.set_trace_callback(anotar)
        return con

    sqlite3.connect = conectar_y_anotar
    sys.argv = [programa] + argumentos
    runpy.run_path(programa, run_name="__main__")


def probar(carpeta, inicio, argumentos, corte=0):
    """Una corrida en una base nueva. Devuelve qué quedó, las instrucciones y la salida."""
    base = os.path.join(carpeta, "gubias.db")
    registro = os.path.join(carpeta, "instrucciones.txt")
    crear(base, "crear.sql")
    con = sqlite3.connect(base)
    con.execute("DELETE FROM sedes")
    con.executemany("INSERT INTO sedes VALUES (?, ?, ?)", inicio)
    con.commit()
    con.close()
    open(registro, "w", encoding="utf-8").close()
    orden = [sys.executable, "-B", os.path.abspath(__file__), "_correr",
             os.path.join(carpeta, "mover.py"), registro, str(corte)] + argumentos
    entorno = dict(os.environ, PYTHONIOENCODING="utf-8")
    try:
        proceso = subprocess.run(orden, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                 env=entorno, timeout=30)
    except subprocess.TimeoutExpired:
        sys.exit("Tu programa no terminó en 30 segundos. ¿Quedó esperando algo?")
    with open(registro, encoding="utf-8") as archivo:
        instrucciones = archivo.read().splitlines()
    quedo = {sede: gubias for sede, gubias, _ in sedes(base)}
    return quedo, instrucciones, proceso.stdout.decode("utf-8", "replace")


def mostrar(cantidades):
    detalle = ", ".join(f"{sede} {cuantas}" for sede, cuantas in sorted(cantidades.items()))
    return f"{detalle} (suma {sum(cantidades.values())})"


def revisar():
    programa = os.path.join(TRABAJO, "mover.py")
    if not os.path.exists(programa):
        sys.exit("No encuentro trabajo/mover.py. Empezá con: python3 taller.py nueva")
    en_galpon, en_plaza, cuantas = random.randint(20, 30), random.randint(9, 12), random.randint(3, 6)
    inicio = [("galpon", en_galpon, 60), ("plaza", en_plaza, en_plaza + cuantas)]
    antes = {"galpon": en_galpon, "plaza": en_plaza}
    despues = {"galpon": en_galpon - cuantas, "plaza": en_plaza + cuantas}
    pedidos = [
        ("un traslado que entra justo", ["galpon", "plaza", str(cuantas)], despues),
        ("en la plaza no hay ganchos para tantas", ["galpon", "plaza", str(cuantas + 1)], antes),
        ("la plaza no tiene tantas para dar", ["plaza", "galpon", str(en_plaza + 1)], antes),
        ("la sede de destino está mal escrita", ["galpon", "plasa", str(cuantas)], antes),
        ("la sede de origen está mal escrita", ["galpn", "plaza", str(cuantas)], antes),
    ]
    fallas = 0
    print("Al empezar, siempre:", mostrar(antes))
    with tempfile.TemporaryDirectory() as carpeta:
        shutil.copyfile(programa, os.path.join(carpeta, "mover.py"))
        for titulo, argumentos, esperado in pedidos:
            quedo, instrucciones, salida = probar(carpeta, inicio, argumentos)
            print(f"\n{titulo}: mover.py {' '.join(argumentos)}")
            if quedo != esperado:
                fallas += 1
                print("  REVISAR: quedó", mostrar(quedo))
                print("  Instrucciones que le llegaron a la base:")
                for numero, instruccion in enumerate(instrucciones, 1):
                    print(f"    {numero}. {instruccion}")
                if not instrucciones or "Traceback" in salida:
                    print("  Tu programa dijo:")
                    print("    " + salida.strip().replace("\n", "\n    "))
                continue
            print("  bien: quedó", mostrar(quedo))
            if esperado == antes and "Traslado terminado" in salida:
                fallas += 1
                print("  REVISAR: no se movió nada, pero el programa dice «Traslado terminado».")
            malos = 0
            for corte in range(1, len(instrucciones) + 1):
                quedo, _, _ = probar(carpeta, inicio, argumentos, corte)
                if quedo not in (antes, esperado):
                    malos += 1
                    print(f"  REVISAR: cortado antes de «{instrucciones[corte - 1]}», quedó", mostrar(quedo))
            fallas += malos
            if not malos:
                print(f"  bien: cortado antes de cada una de sus {len(instrucciones)} instrucciones, todo o nada")
    if fallas:
        print(f"\nPara revisar: {fallas}.")
        sys.exit(1)
    print("\nTodo o nada en todas las pruebas.")


if __name__ == "__main__":
    ordenes = {"nueva": nueva, "ver": ver, "caso": caso, "revisar": revisar}
    if len(sys.argv) > 4 and sys.argv[1] == "_correr":
        correr(sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5:])
    elif len(sys.argv) == 2 and sys.argv[1] in ordenes:
        ordenes[sys.argv[1]]()
    else:
        sys.exit(__doc__.strip())
