"""Pasa las alertas a un archivo de avisos y dice si falta el evento de prueba de alguna zona.

  python3 avisar.py CONFIG RONDA CAPTURA EVE AVISOS

Lee la captura y el eve.json de una ronda, muestra los renglones y los agrega al final de AVISOS.
Sale con 1 si falta alguna prueba.
"""
import sys
from datetime import datetime, timezone
from pathlib import Path

from leer import alertas, conexiones, hora_alerta

PRUEBA = "/prueba-del-sensor?ronda="


def leer_config(ruta):
    """«prueba SID», «alerta SID» y «zona NOMBRE DIRECCIÓN». Lo que sigue a # no cuenta."""
    config = {"prueba": [], "alerta": [], "zona": []}
    for linea in Path(ruta).read_text(encoding="utf-8").splitlines():
        partes = linea.split("#")[0].split()
        if partes and (partes[0] not in config or len(partes) != (3 if partes[0] == "zona" else 2)):
            sys.exit(f"{ruta}: no entiendo «{linea.strip()}».")
        if partes:
            config[partes[0]].append(partes[1:])
    return config


def renglones(config, ronda, captura, eve):
    todas = alertas(eve)
    pasan = {int(sid) for sid, in config["alerta"]}
    for e in todas:
        if e["alert"]["signature_id"] in pasan:
            yield (f"ALERTA  {hora_alerta(e):%Y-%m-%dT%H:%M:%SZ}  {e['src_ip']} -> {e['dest_ip']}:{e['dest_port']}"
                   f"  {e['alert']['signature_id']}  {e['alert']['signature']}")
    # La marca de la ronda evita dar por buena una prueba de otro día.
    marca = PRUEBA + ronda
    capturados = {c["origen"] for c in conexiones(captura) if c["pedido"] == "GET " + marca}
    de_prueba = {int(sid) for sid, in config["prueba"]}
    avisados = {e["src_ip"] for e in todas
                if e["alert"]["signature_id"] in de_prueba and e.get("http", {}).get("url") == marca}
    for nombre, direccion in config["zona"]:
        if direccion in avisados:
            yield f"PRUEBA  {nombre}: bien"
        elif direccion in capturados:
            yield f"FALLA   {nombre}: la prueba está en la captura, pero no hay alerta"
        else:
            yield f"FALLA   {nombre}: la prueba no está en la captura"


if __name__ == "__main__":
    if len(sys.argv) != 6:
        sys.exit(__doc__)
    config, ronda, captura, eve, avisos = sys.argv[1:]
    texto = [f"== ronda {ronda}, revisada {datetime.now(timezone.utc):%Y-%m-%dT%H:%M:%SZ}"]
    texto += renglones(leer_config(config), ronda, captura, eve)
    with open(avisos, "a", encoding="utf-8") as archivo:
        archivo.write("\n".join(texto) + "\n")
    print("\n".join(texto))
    sys.exit(any(t.startswith("FALLA") for t in texto))
