"""Describe lo habitual de cada equipo con sus flujos y lo compara con otro día. Solo lee archivos.

  python3 linea.py dias ARCHIVO EQUIPO                    un renglón por día
  python3 linea.py destinos ARCHIVO EQUIPO                con quién habló y cuántos días
  python3 linea.py linea ARCHIVO [--habiles]              mediana, rango y horas de cada equipo
  python3 linea.py comparar HISTORIA DIA [--habiles]      qué queda fuera de lo habitual

--habiles usa solo los días de lunes a viernes.
"""
import csv
import statistics
import sys
from datetime import date

CAMPOS = ["inicio", "fin", "origen", "puerto_origen", "destino", "puerto_destino", "protocolo", "paquetes", "bytes"]
EQUIPOS = {
    "mostrador": "10.9.1.11", "oficina": "10.9.1.12", "grabadora": "10.9.1.21", "secado": "10.9.1.31", "agente": "10.9.1.40",
    "A": "10.9.1.101", "B": "10.9.1.102", "C": "10.9.1.103", "D": "10.9.1.104",
}
SEMANA = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]


def leer(archivo):
    try:
        with open(archivo, encoding="utf-8", newline="") as abierto:
            flujos = list(csv.DictReader(abierto))
    except OSError as error:
        sys.exit(f"No puedo abrir {archivo}: {error.strerror}")
    if not flujos or list(flujos[0]) != CAMPOS:
        sys.exit(f"{archivo} no es un archivo de flujos de esta clase.")
    return flujos


def por_dia(flujos, equipo):
    """Fecha -> bytes que mandó el equipo, direcciones a las que mandó y horas UTC en que empezó algún flujo."""
    dias = {}
    for f in flujos:
        if f["origen"] == EQUIPOS[equipo]:
            dia = dias.setdefault(f["inicio"][:10], {"bytes": 0, "destinos": set(), "horas": set()})
            dia["bytes"] += int(f["bytes"])
            dia["destinos"].add(f["destino"])
            dia["horas"].add(int(f["inicio"][11:13]))
    return dict(sorted(dias.items()))


def solo_habiles(dias):
    return {fecha: dia for fecha, dia in dias.items() if date.fromisoformat(fecha).weekday() < 5}


def resumir(valores):
    return statistics.median(valores), min(valores), max(valores)


def linea_de_base(dias):
    """Lo habitual de un equipo. Una hora es habitual si aparece en la mitad de los días o más."""
    cuantos = {h: sum(h in dia["horas"] for dia in dias.values()) for h in range(24)}
    return {
        "bytes": resumir([dia["bytes"] for dia in dias.values()]),
        "destinos": resumir([len(dia["destinos"]) for dia in dias.values()]),
        "horas": {h for h, n in cuantos.items() if n * 2 >= len(dias)},
        "siempre": {h for h, n in cuantos.items() if n == len(dias)},
    }


def comparar(base, dia):
    """Medida -> dónde cayó. Solo están las que quedaron fuera de lo habitual."""
    fuera = {}
    for medida, valor in ("bytes", dia["bytes"]), ("destinos", len(dia["destinos"])):
        _, minimo, maximo = base[medida]
        if not minimo <= valor <= maximo:
            fuera[medida] = "arriba" if valor > maximo else "abajo"
    if dia["horas"] - base["horas"]:
        fuera["horas"] = "nuevas: " + horas(dia["horas"] - base["horas"])
    return fuera


# --- Mostrar


def numero(n):
    """La mediana de una cantidad par de datos sale con decimales: 4.0 se muestra 4, y 4.5 queda igual."""
    return int(n) if n == int(n) else n


def horas(conjunto):
    """{6, 12, 13, 14} -> 06 12-14"""
    tramos = []
    for h in sorted(conjunto):
        if tramos and h == tramos[-1][1] + 1:
            tramos[-1][1] = h
        else:
            tramos.append([h, h])
    return " ".join(f"{a:02}" if a == b else f"{a:02}-{b:02}" for a, b in tramos) or "ninguna"


def mostrar_dias(dias):
    print("fecha       día       bytes  destinos  horas UTC")
    for fecha, dia in dias.items():
        nombre = SEMANA[date.fromisoformat(fecha).weekday()]
        print(f"{fecha}  {nombre}  {dia['bytes']:>10}  {len(dia['destinos']):>8}  {horas(dia['horas'])}")


def mostrar_destinos(flujos, equipo):
    grupos = {}
    for f in flujos:
        if f["origen"] == EQUIPOS[equipo]:
            grupos.setdefault((f["destino"], f["puerto_destino"], f["protocolo"]), []).append(f)
    print("destino                  prot  días  flujos       bytes  horas UTC")
    for (destino, puerto, protocolo), suyos in sorted(grupos.items(), key=lambda g: (-len({f["inicio"][:10] for f in g[1]}), g[0])):
        dias = len({f["inicio"][:10] for f in suyos})
        momentos = horas({int(f["inicio"][11:13]) for f in suyos})
        print(f"{destino + ':' + puerto:<23}  {protocolo:<4}  {dias:>4}  {len(suyos):>6}  {sum(int(f['bytes']) for f in suyos):>10}  {momentos}")


def mostrar_linea(historia, filtro):
    print("equipo     medida    días     mediana      mínimo      máximo")
    for equipo in EQUIPOS:
        dias = filtro(por_dia(historia, equipo))
        if dias:
            base = linea_de_base(dias)
            for medida in "bytes", "destinos":
                print(f"{equipo:<9}  {medida:<8}  {len(dias):>4}  " + "  ".join(f"{numero(n):>10}" for n in base[medida]))
            print(f"{equipo:<9}  horas     {len(dias):>4}  {horas(base['horas'])}")


def mostrar_comparacion(historia, nuevo, filtro):
    for equipo in EQUIPOS:
        hoy, antes = por_dia(nuevo, equipo), filtro(por_dia(historia, equipo))
        if not hoy:
            continue
        dia = next(iter(hoy.values()))
        print(equipo)
        if not antes:
            print(f"  sin historia: no hay con qué comparar. Mandó {dia['bytes']} bytes a {len(dia['destinos'])} destinos, horas {horas(dia['horas'])}")
            continue
        base = linea_de_base(antes)
        fuera = comparar(base, dia)
        for medida, valor in ("bytes", dia["bytes"]), ("destinos", len(dia["destinos"])):
            donde = f"FUERA, {fuera[medida]}" if medida in fuera else "dentro"
            print(f"  {medida:<8}  {valor:>10}  {donde:<13}  mediana {numero(base[medida][0])}, rango {base[medida][1]} a {base[medida][2]}")
        faltan = base["siempre"] - dia["horas"]
        print("  horas     " + (f"FUERA, {fuera['horas']}" if "horas" in fuera else "dentro") + (f"; faltan: {horas(faltan)}" if faltan else ""))


def main(args):
    filtro = solo_habiles if "--habiles" in args else (lambda dias: dias)
    args = [a for a in args if a != "--habiles"]
    if len(args) == 3 and args[0] in ("dias", "destinos"):
        if args[2] not in EQUIPOS:
            sys.exit(f"No conozco el equipo «{args[2]}». Están: {', '.join(EQUIPOS)}")
        flujos = leer(args[1])
        if not por_dia(flujos, args[2]):
            sys.exit(f"{args[2]} no aparece en {args[1]}.")
        if args[0] == "dias":
            mostrar_dias(filtro(por_dia(flujos, args[2])))
        else:
            mostrar_destinos(flujos, args[2])
    elif len(args) == 2 and args[0] == "linea":
        mostrar_linea(leer(args[1]), filtro)
    elif len(args) == 3 and args[0] == "comparar":
        mostrar_comparacion(leer(args[1]), leer(args[2]), filtro)
    else:
        sys.exit(__doc__.strip())


if __name__ == "__main__":
    main(sys.argv[1:])
