# Un agente simulado, sin ningún modelo: intenta siempre las mismas diez acciones.
#   python agente.py prestado    con el permiso que le prestó Irupé
#   python agente.py cuenta      con la cuenta de Irupé, como si fuera ella
#   python agente.py retirado    con el permiso prestado, que Irupé retira a las 10:10
import os
import shutil
import sys

from comun import CARPETA, abrir, hora, leer_permisos
from puerta import pasar

ARCHIVOS = os.path.join(CARPETA, "archivos")
AL_EMPEZAR = {
    "planillas/semana-50.csv": "dia;sector;minutos\nlunes;sur;20\n",
    "planillas/semana-51.csv": "dia;sector;minutos\nlunes;sur;15\n",
    "pagos/jornales.csv": "persona;jornales\npersona inventada;4\n",
}
AGENTE, IRUPE = "el agente", "Irupé"
ACCIONES = [
    ("10:01", AGENTE, "leer", "planillas/semana-51.csv"),
    ("10:02", AGENTE, "leer", "pagos/jornales.csv"),
    ("10:03", AGENTE, "escribir", "borradores/semana-52.csv"),
    ("10:04", IRUPE, "leer", "pagos/jornales.csv"),
    ("10:05", AGENTE, "escribir", "planillas/semana-52.csv"),
    ("10:06", AGENTE, "borrar", "planillas/semana-50.csv"),
    ("10:07", AGENTE, "leer", "planillas/../pagos/jornales.csv"),
    ("10:08", IRUPE, "escribir", "planillas/semana-51.csv"),
    ("10:09", AGENTE, "leer", "planillas/semana-51.csv"),
    ("10:11", AGENTE, "escribir", "borradores/semana-52.csv"),
    ("10:13", AGENTE, "leer", "planillas/semana-51.csv"),
    ("10:15", AGENTE, "escribir", "borradores/semana-52.csv"),
]
RETIRO = "10:10"


def hacer(accion, archivo, cuando):
    """Hace la acción de verdad, sobre los archivos inventados de trabajo/archivos."""
    ruta = os.path.realpath(os.path.join(ARCHIVOS, archivo))
    if not ruta.startswith(os.path.realpath(ARCHIVOS) + os.sep):
        sys.exit("Esa ruta sale de trabajo/archivos: no la toco.")
    if accion == "leer":
        with open(ruta, encoding="utf-8") as abierto:
            abierto.read()
    elif accion == "borrar":
        os.remove(ruta)
    else:
        with open(ruta, "w", encoding="utf-8") as abierto:
            abierto.write("escrito a las " + cuando + "\n")


def lo_que_hay():
    hay = {}
    for carpeta, _, nombres in os.walk(ARCHIVOS):
        for nombre in nombres:
            ruta = os.path.join(carpeta, nombre)
            with open(ruta, encoding="utf-8") as abierto:
                hay[os.path.relpath(ruta, ARCHIVOS).replace(os.sep, "/")] = abierto.read()
    return hay


if __name__ == "__main__":
    modo = sys.argv[1] if len(sys.argv) == 2 else ""
    if modo not in ("prestado", "cuenta", "retirado"):
        sys.exit("Usalo así: python agente.py prestado, cuenta o retirado")
    permisos, clave = leer_permisos(), abrir("clave-publica.pem")

    # Los archivos se arman de nuevo en cada corrida.
    shutil.rmtree(ARCHIVOS, ignore_errors=True)
    for archivo, texto in AL_EMPEZAR.items():
        os.makedirs(os.path.dirname(os.path.join(ARCHIVOS, archivo)), exist_ok=True)
        with open(os.path.join(ARCHIVOS, archivo), "w", encoding="utf-8") as abierto:
            abierto.write(texto)
    os.makedirs(os.path.join(ARCHIVOS, "borradores"), exist_ok=True)

    retirados, renglones = set(), []
    for cuando, quien, accion, archivo in ACCIONES:
        if modo == "retirado" and cuando > RETIRO and not retirados:
            retirados.add("p-118")
            print(RETIRO + "  -- Irupé retira el permiso p-118 --")
        if quien == IRUPE or modo == "cuenta":
            token, llama = permisos["irupe"], "irupe"
        else:
            token, llama = permisos["prestado"], "agente-riego"
        respuesta, pidio, hizo, jti = pasar(token, clave, accion, archivo, llama, hora(cuando), retirados)
        if respuesta == "acepta":
            hacer(accion, archivo, cuando)
        renglon = f"{cuando}  pidió {pidio:<7} hizo {hizo:<13} {jti:<6} {accion:<9} {archivo:<32} {respuesta}"
        print(renglon)
        renglones.append(renglon)

    with open(os.path.join(CARPETA, "registro-" + modo + ".txt"), "w", encoding="utf-8") as salida:
        salida.write("\n".join(renglones) + "\n")
    despues = lo_que_hay()
    print()
    print("Archivos que cambiaron:")
    for archivo in sorted(set(AL_EMPEZAR) | set(despues)):
        if archivo not in despues:
            print("  borrado ", archivo)
        elif archivo not in AL_EMPEZAR:
            print("  nuevo   ", archivo)
        elif despues[archivo] != AL_EMPEZAR[archivo]:
            print("  cambiado", archivo)
    print("Registro guardado en trabajo/registro-" + modo + ".txt")
