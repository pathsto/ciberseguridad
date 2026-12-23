"""Arma y revisa las bases de la clase 6 de Datos. Python 3.9 o más nuevo, sin instalar nada.

    python3 titeres.py preparar                 arma trabajo/ con las bases y la plantilla
    python3 titeres.py copiar ORIGEN DESTINO    copia una base que nadie tiene abierta, sin pisar otra
    python3 titeres.py revisar pedidos          compara trabajo/copia.db y trabajo/cuentas.txt con los cinco pedidos
    python3 titeres.py revisar caso             compara trabajo/caso-corregido.db con los tres pedidos del museo
"""
import hashlib
import os
import sqlite3
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
TRABAJO = os.path.join(AQUI, "trabajo")

PLANTILLA = """\
# Una línea por pedido, con cinco números separados por espacios:
#   pedido      el número del pedido
#   select      cuántas filas mostró tu último SELECT, el que tiene el mismo WHERE que el cambio
#   returning   cuántas filas devolvió RETURNING
#   despues     cuántas filas «despues» muestra comparar.sql, al terminar ese pedido
#   antes       cuántas filas «antes» muestra comparar.sql, al terminar ese pedido
# Los dos últimos se acumulan: comparar.sql siempre mira contra la original.
# Reemplazá cada signo de pregunta.
1 ? ? ? ?
2 ? ? ? ?
3 ? ? ? ?
4 ? ? ? ?
5 ? ? ? ?
"""

COLUMNAS = ("select", "returning", "despues", "antes")

# Huellas de cada fila y de cada cuenta esperadas: alcanzan para comparar, no para leer la respuesta.
FILAS_TITERES = {
    1: "1e7adba595286e9c",
    2: "f34da4f93b44aab5",
    3: "ed9bbb9318f7c5f0",
    4: "e982180b6034252e",
    5: "9e0ed08a69438e30",
    6: "f34efc353fb74b36",
    7: "51334d84946520ff",
    8: "88f4a045178f69d1",
    9: "a43b28f0246e02e1",
    10: "e01169aa394fc69a",
    11: "9c0a31dcf25b3b1a",
    12: "b0f882f8e7a8e626",
    13: "564589736c4fb535",
    14: "35b9e322af36e0ac",
    15: "e94f5808931199f0",
    16: "69859a6dab5cd1f3",
}
FILA_NUEVA = "b0b2c4b2164b1b12"
CUENTAS = {
    1: ("ab833ea9c29c3d5f", "4f0931a30f3d303f", "bab1a977e1ff4dd9", "acf5de4e1663f1c1"),
    2: ("2bac0567f33217cf", "2da6da8573b3ae18", "37feca8b50599db4", "b97465bd7260f44a"),
    3: ("35f07c3a79c5c0db", "663d08717f2f156e", "7ca170a413df13e8", "afe7b6a60b02bfa5"),
    4: ("98e544b3bc7a03bc", "b84fd3b4dda9df78", "9c0de5189f97d926", "fb72bbdd74b8a232"),
    5: ("65fa97aa5adffe45", "572fed41090848f3", "e6791b30745836fc", "3a8f1fdffe443f41"),
}
FILAS_RADIOS = {
    1: "d2877f10a8d847f7",
    2: "84e4b322b11c465f",
    3: "3f4a0c894a23e885",
    4: "70eb7cb559b91421",
    5: "d0e9a6c84166b2f3",
    6: "a536fad24b2ff4a7",
    7: "af07336da57c7d0a",
    8: "e120fbf20eb238ab",
    9: "b7eefbef02d26b2c",
    10: "6fb0daf78afc81a8",
    11: "4ac77e22190274b5",
    12: "512e42354da5103e",
}


def huella(*valores):
    return hashlib.sha256(repr(("datos-06",) + valores).encode("utf-8")).hexdigest()[:16]


def salir(mensaje):
    print(mensaje, file=sys.stderr)
    raise SystemExit(1)


def armar(destino, *guiones):
    base = sqlite3.connect(destino)
    for guion in guiones:
        with open(os.path.join(AQUI, "datos", guion), encoding="utf-8") as archivo:
            base.executescript(archivo.read())
    base.close()


def preparar():
    if os.path.exists(TRABAJO):
        salir("Ya hay una carpeta trabajo/. Si querés empezar de nuevo, cambiale el nombre: ahí están tus respuestas.")
    os.mkdir(TRABAJO)
    for nombre, guiones in (
        ("original.db", ["titeres.sql"]),
        ("copia.db", ["titeres.sql"]),
        ("ejemplo.db", ["ejemplo.sql"]),
        ("caso-antes.db", ["radios.sql"]),
        ("caso-despues.db", ["radios.sql", "radios-cambios.sql"]),
    ):
        armar(os.path.join(TRABAJO, nombre), *guiones)
    # Solo lectura: un cambio escrito por error en estas bases falla.
    for nombre in ("original.db", "caso-antes.db", "caso-despues.db"):
        os.chmod(os.path.join(TRABAJO, nombre), 0o444)
    with open(os.path.join(TRABAJO, "cuentas.txt"), "w", encoding="utf-8") as archivo:
        archivo.write(PLANTILLA)
    print("Listo. En trabajo/ hay cinco bases y cuentas.txt.")
    print("original.db, caso-antes.db y caso-despues.db son de solo lectura.")


def copiar(origen, destino):
    if not os.path.isfile(origen):
        salir(f"No encuentro {origen}.")
    try:
        # No usa el permiso del origen: la copia se puede escribir aunque la original no.
        with open(origen, "rb") as leido, open(destino, "xb") as escrito:
            escrito.write(leido.read())
    except FileExistsError:
        salir(f"Ya existe {destino}. Elegí otro nombre: esta orden no pisa archivos.")
    except OSError as error:
        salir(f"No pude copiar: {error}")
    print(f"Copiada en {destino}.")


def filas(nombre, tabla):
    ruta = os.path.join(TRABAJO, nombre)
    if not os.path.isfile(ruta):
        salir(f"No encuentro trabajo/{nombre}.")
    try:
        base = sqlite3.connect(ruta)
        base.execute("PRAGMA query_only = ON")
        resultado = base.execute(f"SELECT * FROM {tabla} ORDER BY id").fetchall()
        base.close()
    except sqlite3.Error as error:
        salir(f"No pude leer la tabla {tabla} de trabajo/{nombre}: {error}")
    return resultado


def comparar_filas(obtenidas, esperadas):
    fallas = []
    vistas = {fila[0]: fila for fila in obtenidas}
    for numero, marca in esperadas.items():
        fila = vistas.get(numero)
        if marca == huella(numero, "sale"):
            if fila is not None:
                fallas.append(f"La fila {numero} sigue en la tabla y un pedido la saca.")
        elif fila is None:
            fallas.append(f"Falta la fila {numero}: ningún pedido la saca.")
        elif huella(*fila) != marca:
            fallas.append(f"La fila {numero} no quedó como dicen los pedidos.")
    return fallas


def leer_cuentas():
    leidas = {}
    fallas = []
    try:
        with open(os.path.join(TRABAJO, "cuentas.txt"), encoding="utf-8") as archivo:
            lineas = archivo.read().splitlines()
    except (OSError, UnicodeDecodeError) as error:
        salir(f"No pude leer trabajo/cuentas.txt: {error}")
    for lugar, linea in enumerate(lineas, 1):
        partes = linea.split("#")[0].split()
        if not partes:
            continue
        if "?" in partes:
            fallas.append(f"cuentas.txt, línea {lugar}: falta completar.")
        elif len(partes) != 5 or not all(p.isascii() and p.isdigit() for p in partes):
            fallas.append(f"cuentas.txt, línea {lugar}: van cinco números separados por espacios.")
        elif int(partes[0]) not in CUENTAS:
            fallas.append(f"cuentas.txt, línea {lugar}: no hay un pedido {partes[0]}.")
        elif int(partes[0]) in leidas:
            fallas.append(f"cuentas.txt, línea {lugar}: el pedido {partes[0]} está dos veces.")
        else:
            leidas[int(partes[0])] = [int(p) for p in partes[1:]]
    if not fallas:
        fallas = [f"cuentas.txt: falta el pedido {n}." for n in CUENTAS if n not in leidas]
    return leidas, fallas


def revisar_pedidos():
    armar_ref = sqlite3.connect(":memory:")
    with open(os.path.join(AQUI, "datos", "titeres.sql"), encoding="utf-8") as archivo:
        armar_ref.executescript(archivo.read())
    if filas("original.db", "titeres") != armar_ref.execute("SELECT * FROM titeres ORDER BY id").fetchall():
        salir("trabajo/original.db cambió: ya no sirve para comparar. Cambiale el nombre a trabajo/ y prepará de nuevo.")
    obtenidas = filas("copia.db", "titeres")
    fallas = comparar_filas(obtenidas, FILAS_TITERES)
    nuevas = [fila for fila in obtenidas if fila[0] not in FILAS_TITERES]
    if len(nuevas) != 1:
        fallas.append(f"Los pedidos suman una fila nueva y en la copia hay {len(nuevas)}.")
    elif huella(*nuevas[0][1:]) != FILA_NUEVA:
        fallas.append(f"La fila nueva, {nuevas[0][0]}, no quedó como dicen los pedidos.")
    leidas, de_cuentas = leer_cuentas()
    for pedido, valores in leidas.items():
        for columna, valor, marca in zip(COLUMNAS, valores, CUENTAS[pedido]):
            if huella(pedido, columna, valor) != marca:
                de_cuentas.append(f"cuentas.txt, pedido {pedido}: {columna} no es {valor}.")
    return fallas + de_cuentas


def revisar_caso():
    obtenidas = filas("caso-corregido.db", "radios")
    fallas = comparar_filas(obtenidas, FILAS_RADIOS)
    if any(fila[0] not in FILAS_RADIOS for fila in obtenidas):
        fallas.append("Hay una radio que nadie pidió sumar.")
    return fallas


def main(argumentos):
    if argumentos == ["preparar"]:
        preparar()
    elif len(argumentos) == 3 and argumentos[0] == "copiar":
        copiar(argumentos[1], argumentos[2])
    elif argumentos in (["revisar", "pedidos"], ["revisar", "caso"]):
        if not os.path.isdir(TRABAJO):
            salir("No hay una carpeta trabajo/. Empezá con: python3 titeres.py preparar")
        fallas = revisar_pedidos() if argumentos[1] == "pedidos" else revisar_caso()
        if fallas:
            print("Para revisar:")
            for falla in fallas:
                print(f"  - {falla}")
            raise SystemExit(1)
        if argumentos[1] == "pedidos":
            print("La copia quedó como dicen los cinco pedidos y las cuentas coinciden.")
        else:
            print("Las radios quedaron como dicen los tres pedidos.")
    else:
        print(__doc__)
        raise SystemExit(2)


if __name__ == "__main__":
    main(sys.argv[1:])
