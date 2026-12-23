"""Lee las capturas y los avisos de esta práctica. No mira ninguna red.

  python3 leer.py captura ARCHIVO.pcap...    qué se dijo en cada conexión
  python3 leer.py avisos CARPETA             los avisos de cada eve.json, en una tabla
"""
import json
import struct
import sys
from ipaddress import ip_address
from pathlib import Path


def paquetes(ruta):
    datos = Path(ruta).read_bytes()
    if datos[:4] != b"\xd4\xc3\xb2\xa1":
        sys.exit(f"{ruta}: no es una captura de esta práctica.")
    lugar = 24
    while lugar < len(datos):
        largo = struct.unpack("<I", datos[lugar + 8:lugar + 12])[0]
        trama = datos[lugar + 16:lugar + 16 + largo]
        lugar += 16 + largo
        ip = trama[14:]
        tcp = ip[(ip[0] & 15) * 4:struct.unpack("!H", ip[2:4])[0]]
        origen = f"{ip_address(ip[12:16])}:{struct.unpack('!H', tcp[:2])[0]}"
        destino = f"{ip_address(ip[16:20])}:{struct.unpack('!H', tcp[2:4])[0]}"
        yield origen, destino, tcp[13], tcp[(tcp[12] >> 4) * 4:]


def captura(ruta):
    todos = list(paquetes(ruta))
    print(f"== {ruta}")
    con_apertura = todos[0][2] & 0x12 == 0x02
    print("apertura: " + ("sí, desde el SYN" if con_apertura else "no está en la captura"))
    for origen, destino, _, datos in todos:
        if not datos:
            continue
        print(f"{origen} -> {destino}")
        try:
            texto = datos.decode("utf-8")
            assert "\0" not in texto
        except (UnicodeDecodeError, AssertionError):
            print(f"    [{len(datos)} bytes que no se leen como texto]")
            continue
        for linea in texto.splitlines():
            print(("    " + linea).rstrip())


def eventos(archivo):
    with open(archivo, encoding="utf-8") as lineas:
        return [json.loads(linea) for linea in lineas if linea.strip()]


def avisos(carpeta):
    """Nombre de la captura -> sus avisos, en orden."""
    encontrados = {}
    for archivo in sorted(Path(carpeta).glob("*/eve.json*")):
        encontrados[archivo.parent.name] = [e for e in eventos(archivo) if e["event_type"] == "alert"]
    if not encontrados:
        sys.exit(f"No encuentro ningún eve.json en {carpeta}.")
    return encontrados


def tabla(carpeta):
    for nombre, lista in avisos(carpeta).items():
        print(f"{nombre}: " + (f"avisos: {len(lista)}" if lista else "sin avisos"))
        for e in lista:
            print(f"    {e['src_ip']}:{e['src_port']} -> {e['dest_ip']}:{e['dest_port']}"
                  f"  {e['alert']['signature_id']}  {e['alert']['action']}  {e['alert']['signature']}")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("captura", "avisos"):
        sys.exit(__doc__)
    try:
        for ruta in sys.argv[2:]:
            captura(ruta) if sys.argv[1] == "captura" else tabla(ruta)
    except OSError as error:
        sys.exit(f"No puedo abrir {error.filename}. ¿Estás en la carpeta del laboratorio?")
