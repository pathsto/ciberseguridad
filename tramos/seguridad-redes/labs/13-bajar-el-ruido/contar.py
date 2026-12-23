"""Aplica un cambio a una lista de avisos ya guardada y cuenta qué queda. No mira ninguna red.

  python3 contar.py ver datos/semana-1.csv
  python3 contar.py aplicar cambios/a-precisa.txt datos/semana-1.csv
"""
import csv
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

LAB = Path(__file__).resolve().parent
EQUIPOS = {
    "respaldos": "10.13.1.9",
    "gestion": "10.13.1.15",
    "taller": "10.13.1.31",
    "deposito": "10.13.1.32",
    "ventas": "10.13.1.33",
    "visitas": "10.13.1.50",
}
FORMAS = """Las formas son:
  cambio: ruta empieza /admin/
  cambio: ruta contiene /admin/
  cambio: excepto respaldos
  cambio: excepto respaldos ruta /admin/respaldo
  cambio: excepto gestion desde 11:00 hasta 20:00
  cambio: limite 1 cada 60
  cambio: apagar"""


class Aviso(Exception):
    """Un archivo que no se entiende."""


# --- Leer los datos


def leer_avisos(archivo):
    with open(archivo, encoding="utf-8", newline="") as hoja:
        avisos = list(csv.DictReader(hoja))
    for a in avisos:
        a["cuando"] = datetime.strptime(a["hora"], "%Y-%m-%dT%H:%MZ")
    return sorted(avisos, key=lambda a: a["cuando"])


def leer_problemas(archivo):
    """Los problemas de esa semana, incluidos los que no tuvieron ningún aviso."""
    lista = Path(archivo).with_name(Path(archivo).stem + "-problemas.csv")
    with open(lista, encoding="utf-8", newline="") as hoja:
        return [fila["caso"] for fila in csv.DictReader(hoja)]


def leer_fichero(archivo):
    """Un archivo de renglones «clave: valor». Los cambios se pueden repetir."""
    datos = {"cambio": []}
    for i, renglon in enumerate(Path(archivo).read_text(encoding="utf-8-sig").splitlines(), 1):
        renglon = renglon.split("#")[0].strip()
        if not renglon:
            continue
        clave, dos_puntos, valor = renglon.partition(":")
        clave = clave.strip().lower().replace("é", "e")
        if not dos_puntos:
            raise Aviso(f"{archivo}, línea {i}: falta «:». Cada renglón es «clave: valor».")
        if clave == "cambio":
            if valor.strip():
                datos["cambio"].append(entender(valor, f"{archivo}, línea {i}"))
        else:
            datos[clave] = valor.strip()
    return datos


# --- Entender un cambio


def minutos(texto, donde):
    partes = re.fullmatch(r"(\d{1,2}):(\d{2})", texto)
    if not partes or int(partes[1]) > 24 or int(partes[2]) > 59 or (partes[1] == "24" and partes[2] != "00"):
        raise Aviso(f"{donde}: «{texto}» no es una hora como 11:00.")
    return int(partes[1]) * 60 + int(partes[2])


def entender(texto, donde):
    p = texto.split()
    baja = [x.lower().replace("í", "i") for x in p]
    if baja == ["apagar"]:
        return {"tipo": "apagar"}
    if len(p) == 3 and baja[0] == "ruta" and baja[1] in ("empieza", "contiene"):
        return {"tipo": "ruta", "como": baja[1], "texto": p[2]}
    if len(p) == 4 and baja[0] == "limite" and baja[1] == "1" and baja[2] == "cada" and p[3].isdigit() and int(p[3]) > 0:
        return {"tipo": "limite", "minutos": int(p[3])}
    if len(p) >= 2 and baja[0] == "excepto":
        equipo = EQUIPOS.get(baja[1], p[1])
        if equipo not in EQUIPOS.values():
            raise Aviso(f"{donde}: no conozco el equipo «{p[1]}». Son: {', '.join(EQUIPOS)}.")
        excepto = {"tipo": "excepto", "origen": equipo, "ruta": None, "desde": None, "hasta": None}
        resto = p[2:]
        while len(resto) >= 2:
            clave, valor, resto = resto[0].lower(), resto[1], resto[2:]
            if clave not in ("ruta", "desde", "hasta") or excepto[clave] is not None:
                break
            excepto[clave] = valor if clave == "ruta" else minutos(valor, donde)
        else:
            if not resto and (excepto["desde"] is None) == (excepto["hasta"] is None):
                return excepto
    raise Aviso(f"{donde}: no entiendo «{texto.strip()}».\n{FORMAS}")


# --- Aplicar un cambio


def exceptuado(aviso, e):
    if aviso["origen"] != e["origen"] or (e["ruta"] and aviso["ruta"] != e["ruta"]):
        return False
    if e["desde"] is None:
        return True
    hora = aviso["cuando"].hour * 60 + aviso["cuando"].minute
    if e["desde"] <= e["hasta"]:
        return e["desde"] <= hora < e["hasta"]
    return hora >= e["desde"] or hora < e["hasta"]  # un horario que cruza la medianoche


def aplicar(cambios, avisos):
    """Primero la regla, después las excepciones y al final el límite."""
    if any(c["tipo"] == "apagar" for c in cambios):
        return []
    quedan = avisos
    for c in cambios:
        if c["tipo"] == "ruta":
            coincide = str.startswith if c["como"] == "empieza" else str.__contains__
            quedan = [a for a in quedan if coincide(a["ruta"], c["texto"])]
        elif c["tipo"] == "excepto":
            quedan = [a for a in quedan if not exceptuado(a, c)]
    for c in cambios:
        if c["tipo"] == "limite":
            ultimo, pasan = {}, []
            for a in quedan:
                # Se cuenta desde el último aviso que salió, no desde el último que se calló.
                previo = ultimo.get(a["origen"])
                if previo is None or a["cuando"] - previo >= timedelta(minutes=c["minutos"]):
                    ultimo[a["origen"]] = a["cuando"]
                    pasan.append(a)
            quedan = pasan
    return quedan


def cuenta(avisos, problemas):
    """Avisos útiles, avisos inútiles y problemas que quedaron sin ningún aviso."""
    utiles = [a for a in avisos if a["caso"]]
    vistos = {a["caso"] for a in utiles}
    return len(utiles), len(avisos) - len(utiles), [p for p in problemas if p not in vistos]


# --- Mostrar


def renglon(nombre, valores):
    utiles, inutiles, perdidos = valores
    return f"{nombre:<9}{utiles:>7}{inutiles:>10}{len(perdidos):>10}   {' '.join(perdidos) or '-'}"


def mostrar(antes, despues=None):
    print(f"{'':<9}{'útiles':>7}{'inútiles':>10}{'perdidos':>10}   cuáles")
    print(renglon("antes", antes))
    if despues:
        print(renglon("después", despues))


def ver(archivo):
    print(" n  hora UTC          equipo     ruta                        caso")
    for a in leer_avisos(archivo):
        dia = "lun mar mié jue vie sáb dom".split()[a["cuando"].weekday()]
        equipo = next(n for n, ip in EQUIPOS.items() if ip == a["origen"])
        print(f"{a['n']:>2}  {dia} {a['cuando']:%d/%m %H:%M}   {equipo:<10} {a['ruta']:<27} {a['caso'] or '-'}")


def comando_aplicar(cambio, archivo):
    cambios = leer_fichero(cambio)["cambio"]
    if not cambios:
        raise Aviso(f"{cambio} no tiene ningún renglón «cambio:» completo.\n{FORMAS}")
    avisos, problemas = leer_avisos(archivo), leer_problemas(archivo)
    quedan = aplicar(cambios, avisos)
    mostrar(cuenta(avisos, problemas), cuenta(quedan, problemas))
    numeros = {a["n"] for a in quedan}
    callados = [a["n"] for a in avisos if a["n"] not in numeros and a["caso"]]
    print(f"avisos útiles que se callan: {' '.join(callados) or 'ninguno'}")


def main(args):
    if len(args) == 2 and args[0] == "ver":
        ver(args[1])
    elif len(args) == 3 and args[0] == "aplicar":
        comando_aplicar(args[1], args[2])
    else:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    return 0


def correr(principal):
    try:
        return principal(sys.argv[1:])
    except Aviso as aviso:
        print(aviso, file=sys.stderr)
    except FileNotFoundError as falta:
        print(f"No encuentro {falta.filename}.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(correr(main))
