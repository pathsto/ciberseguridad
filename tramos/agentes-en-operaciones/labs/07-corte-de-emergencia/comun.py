"""Lee el turno y la predicción, y muestra el registro. No hace falta cambiarlo."""
import json
import re
import sys
from pathlib import Path

CARPETA = Path(__file__).resolve().parent
AGENTES = ("ingresos", "correo", "wifi")
FIN = 30  # el último minuto del turno

# Qué renglón del registro abre cada pendiente y cuáles lo cierran.
TIPOS = {
    "a_medias": ("empieza", ("termina",)),
    "en_cola": ("entra", ("empieza", "rechaza")),
    "bloqueo": ("bloquea", ("levanta",)),
    "autorizacion": ("autoriza", ("usa", "anula")),
    "alerta": ("llega", ("atiende",)),
}

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # en Windows, para que salgan los acentos


def leer_turno():
    return json.loads((CARPETA / "turno.json").read_text(encoding="utf-8"))


def leer_prediccion():
    """Un número por corte. En «pedir» vale también «no sé»."""
    leida = {}
    for renglon in (CARPETA / "prediccion.txt").read_text(encoding="utf-8-sig").splitlines():
        clave, dos_puntos, valor = renglon.partition(":")
        if dos_puntos and not renglon.lstrip().startswith("#"):
            valor = valor.strip().lower()
            if re.fullmatch(r"\d+", valor):
                leida[clave.strip().lower()] = int(valor)
            elif valor:
                leida[clave.strip().lower()] = "no sé"
    return leida


def mostrar(registro):
    print("min  evento    id    quién     detalle")
    for r in registro:
        detalle = r.get("detalle", "") + (f", hasta el minuto {r['vence']}" if "vence" in r else "")
        print(f"{r['minuto']:3}  {r['evento']:9} {r['id']:5} {r['quien']:9} {detalle}".rstrip())
