"""Maneja los archivos del depósito ficticio con las funciones de trabajo/claves.py.

Uso: deposito.py crear                 arma un depósito nuevo con tres archivos
     deposito.py ver                   muestra huellas y qué maestra usa cada ficha
     deposito.py abrir NOMBRE          muestra el texto de un archivo
     deposito.py cambiar-maestra       crea otra maestra y rehace todas las fichas
     deposito.py retirar MAESTRA       borra una maestra que ya no usa ninguna ficha
     deposito.py cambiar-datos NOMBRE  da a un archivo otra clave de datos (o todos)
     deposito.py copiar QUE            simula una copia robada: un NOMBRE, maestra o carpeta
     deposito.py probar-copia          muestra qué abre hoy quien se la llevó

Todo queda en trabajo/. Las dos carpetas, deposito y llavero, están en la misma
computadora solo para poder practicar: así, quien entra a una entra a la otra.
"""
import hashlib
import json
import os
import runpy
import shutil
import sys
from pathlib import Path

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

TRABAJO = Path(os.environ.get("TRABAJO", "trabajo"))
DEPOSITO, LLAVERO, AFUERA = TRABAJO / "deposito", TRABAJO / "llavero", TRABAJO / "afuera"
TEXTOS = {
    "arroyo": "cosecha 120 g; lugar: junto al vado, bajo el avellano",
    "ladera": "cosecha 340 g; lugar: bajo la encina partida",
    "umbria": "cosecha 510 g; lugar: detrás del muro caído",
}


def cargar_claves():
    archivo = TRABAJO / "claves.py"
    if not archivo.exists():
        sys.exit(f"No encuentro {archivo}. Copiá claves.py a la carpeta trabajo.")
    return runpy.run_path(str(archivo))


def huella(datos):
    return hashlib.sha256(datos).hexdigest()[:16]


def nombres():
    return sorted(uno.stem for uno in DEPOSITO.glob("*.caja"))


def leer(carpeta, nombre):
    """Lee la caja y la ficha de un archivo."""
    ficha = json.loads((carpeta / f"{nombre}.ficha").read_text(encoding="utf-8"))
    ficha["envuelta"] = bytes.fromhex(ficha["envuelta"])
    return (carpeta / f"{nombre}.caja").read_bytes(), ficha


def escribir_ficha(carpeta, nombre, ficha):
    texto = json.dumps({**ficha, "envuelta": ficha["envuelta"].hex()}, indent=2)
    (carpeta / f"{nombre}.ficha").write_text(texto + "\n", encoding="utf-8")


def leer_maestra(id_maestra):
    archivo = LLAVERO / f"{id_maestra}.clave"
    if not archivo.exists():
        sys.exit(f"La maestra {id_maestra} no está en el llavero.")
    return bytes.fromhex(archivo.read_text(encoding="utf-8"))


def crear_maestra(id_maestra):
    clave = AESGCM.generate_key(bit_length=256)
    (LLAVERO / f"{id_maestra}.clave").write_text(clave.hex(), encoding="utf-8")
    return clave


def maestra_actual():
    """La de número más alto es la que se usa para cifrar."""
    return max((uno.stem for uno in LLAVERO.glob("m*.clave")), key=lambda uno: int(uno[1:]))


def revisar_par(par, funcion):
    """Lo que devuelven guardar y cambiar_clave_de_datos, antes de escribirlo."""
    if not isinstance(par, tuple) or len(par) != 2 or not isinstance(par[0], bytes):
        sys.exit(f"Falta completar {funcion}: tiene que devolver una caja y una ficha.")
    revisar_ficha(par[1], funcion)
    return par


def revisar_ficha(ficha, funcion):
    if not isinstance(ficha, dict) or not isinstance(ficha.get("envuelta"), bytes) or "maestra" not in ficha:
        sys.exit(f"Falta completar {funcion}: la ficha lleva «maestra» y «envuelta».")
    return ficha


def pedir_nombre(nombre):
    if nombre not in nombres():
        sys.exit(f"No conozco ese archivo. Hay: {', '.join(nombres())}")
    return nombre


def crear(claves):
    pares = {}
    primera = AESGCM.generate_key(bit_length=256)
    for nombre, texto in TEXTOS.items():
        pares[nombre] = revisar_par(claves["guardar"](primera, "m1", nombre, texto), "guardar")
    for carpeta in (DEPOSITO, LLAVERO, AFUERA):
        if carpeta.exists():
            print(f"Había una carpeta {carpeta.name} de antes: la reemplazo.")
            shutil.rmtree(carpeta)
    DEPOSITO.mkdir()
    LLAVERO.mkdir()
    (LLAVERO / "m1.clave").write_text(primera.hex(), encoding="utf-8")
    for nombre, (caja, ficha) in pares.items():
        (DEPOSITO / f"{nombre}.caja").write_bytes(caja)
        escribir_ficha(DEPOSITO, nombre, ficha)
    print("Depósito creado, con la maestra m1.")


def ver(claves):
    print("archivo   huella de la caja   huella de la ficha   maestra")
    for nombre in nombres():
        caja, ficha = leer(DEPOSITO, nombre)
        de_la_ficha = huella((DEPOSITO / f"{nombre}.ficha").read_bytes())
        print(f"{nombre:<9} {huella(caja):<19} {de_la_ficha:<20} {ficha['maestra']}")
    print("en el llavero:", ", ".join(sorted(uno.stem for uno in LLAVERO.glob("m*.clave"))))


def abrir(claves, nombre):
    caja, ficha = leer(DEPOSITO, pedir_nombre(nombre))
    maestra = leer_maestra(ficha["maestra"])
    try:
        print(f"{nombre}: {claves['abrir'](maestra, nombre, caja, ficha)}")
    except InvalidTag:
        sys.exit(f"{nombre}: RECHAZADO (InvalidTag)")


def cambiar_maestra(claves):
    id_nueva = f"m{int(maestra_actual()[1:]) + 1}"
    nueva = AESGCM.generate_key(bit_length=256)
    fichas = {}
    for nombre in nombres():
        _, ficha = leer(DEPOSITO, nombre)
        vieja = leer_maestra(ficha["maestra"])
        otra = claves["cambiar_maestra"](vieja, nueva, id_nueva, nombre, ficha)
        fichas[nombre] = revisar_ficha(otra, "cambiar_maestra")
    # Primero se guarda la clave nueva: una ficha sin su maestra no se puede abrir.
    (LLAVERO / f"{id_nueva}.clave").write_text(nueva.hex(), encoding="utf-8")
    for nombre, ficha in fichas.items():
        escribir_ficha(DEPOSITO, nombre, ficha)
    print(f"Maestra nueva: {id_nueva}. Fichas rehechas: {len(fichas)}.")


def retirar(claves, id_maestra):
    archivo = LLAVERO / f"{id_maestra}.clave"
    if not archivo.exists():
        sys.exit(f"La maestra {id_maestra} no está en el llavero.")
    usan = [nombre for nombre in nombres() if leer(DEPOSITO, nombre)[1]["maestra"] == id_maestra]
    if usan:
        sys.exit(f"No la borro: todavía la usan {', '.join(usan)}.")
    archivo.unlink()
    print(f"Maestra {id_maestra} borrada del llavero.")


def cambiar_datos(claves, cual):
    for nombre in nombres() if cual == "todos" else [pedir_nombre(cual)]:
        caja, ficha = leer(DEPOSITO, nombre)
        id_maestra = ficha["maestra"]
        par = claves["cambiar_clave_de_datos"](leer_maestra(id_maestra), id_maestra, nombre, caja, ficha)
        caja, ficha = revisar_par(par, "cambiar_clave_de_datos")
        (DEPOSITO / f"{nombre}.caja").write_bytes(caja)
        escribir_ficha(DEPOSITO, nombre, ficha)
        print(f"{nombre}: clave de datos nueva y caja vuelta a cifrar.")


def copiar(claves, que):
    """Simula el robo. Acá no importa cómo pasó: importa qué se llevaron."""
    if que not in ("maestra", "carpeta"):
        pedir_nombre(que)
    if AFUERA.exists():
        shutil.rmtree(AFUERA)
    AFUERA.mkdir()
    if que in ("maestra", "carpeta"):
        actual = maestra_actual()
        shutil.copy(LLAVERO / f"{actual}.clave", AFUERA / "maestra.clave")
        print(f"Copiada afuera: la maestra {actual}.")
        if que == "carpeta":
            for nombre in nombres():
                shutil.copy(DEPOSITO / f"{nombre}.caja", AFUERA)
                shutil.copy(DEPOSITO / f"{nombre}.ficha", AFUERA)
            print("Copiadas afuera: todas las cajas y las fichas de ese momento.")
    else:
        caja, ficha = leer(DEPOSITO, que)
        clave_datos = claves["descifrar"](leer_maestra(ficha["maestra"]), ficha["envuelta"], que)
        (AFUERA / f"{que}.datos").write_text(clave_datos.hex(), encoding="utf-8")
        (AFUERA / f"{que}.caja").write_bytes(caja)
        print(f"Copiadas afuera: la clave de datos de {que} y su caja.")


def claves_de_quien_copio(claves, nombre):
    """Las claves de datos que puede conseguir para ese archivo quien se llevó la copia."""
    encontradas = []
    if (AFUERA / f"{nombre}.datos").exists():
        encontradas.append(bytes.fromhex((AFUERA / f"{nombre}.datos").read_text(encoding="utf-8")))
    if (AFUERA / "maestra.clave").exists():
        maestra = bytes.fromhex((AFUERA / "maestra.clave").read_text(encoding="utf-8"))
        for carpeta in (AFUERA, DEPOSITO):
            if (carpeta / f"{nombre}.ficha").exists():
                try:
                    encontradas.append(claves["descifrar"](maestra, leer(carpeta, nombre)[1]["envuelta"], nombre))
                except InvalidTag:
                    pass
    return encontradas


def probar_copia(claves):
    if not AFUERA.exists():
        sys.exit("Nadie se llevó nada todavía. Usá primero: copiar")
    print("Supongamos que quien se llevó la copia ve también la carpeta del depósito de hoy.")
    for titulo, carpeta in (("la caja que se llevó", AFUERA), ("la caja de hoy", DEPOSITO)):
        for nombre in nombres():
            if not (carpeta / f"{nombre}.caja").exists():
                continue
            caja, resultado = (carpeta / f"{nombre}.caja").read_bytes(), "no abre"
            for clave in claves_de_quien_copio(claves, nombre):
                try:
                    resultado = "ABRE: " + claves["descifrar"](clave, caja, nombre).decode()
                    break
                except InvalidTag:
                    pass
            print(f"  {titulo:<21} {nombre:<7} {resultado}")


ORDENES = {
    "crear": (crear, 0), "ver": (ver, 0), "abrir": (abrir, 1), "cambiar-maestra": (cambiar_maestra, 0),
    "retirar": (retirar, 1), "cambiar-datos": (cambiar_datos, 1), "copiar": (copiar, 1),
    "probar-copia": (probar_copia, 0),
}

if __name__ == "__main__":
    orden, datos = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    if orden not in ORDENES or len(datos) != ORDENES[orden][1]:
        sys.exit(__doc__)
    if orden != "crear" and not DEPOSITO.exists():
        sys.exit("Todavía no hay depósito. Usá primero: crear")
    ORDENES[orden][0](cargar_claves(), *datos)
