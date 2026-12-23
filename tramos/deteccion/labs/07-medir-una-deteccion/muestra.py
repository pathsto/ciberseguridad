"""Sortea 40 alertas de las 400 y muestra lo que hace falta para decidirlas.

python3 muestra.py sortear        sortea con un número al azar, y lo anota
python3 muestra.py sortear 16     sortea siempre las mismas
python3 muestra.py ver            las 40, con las tareas anotadas de esa noche
python3 muestra.py ver A017       una sola
"""
import os
import random
import re
import sqlite3
import sys
from pathlib import Path

TRABAJO = Path(os.environ.get("TRABAJO", "trabajo"))
CUANTAS = 40


def leer_claves(archivo):
    """Lee renglones «clave: valor»; los que empiezan con # no cuentan."""
    datos = {}
    for renglon in archivo.read_text(encoding="utf-8-sig").splitlines():
        if ":" in renglon and not renglon.lstrip().startswith("#"):
            clave, valor = renglon.split(":", 1)
            datos[clave.strip()] = valor.strip()
    return datos


def abrir():
    base = TRABAJO / "registros.db"
    if not base.exists():
        sys.exit(f"No encuentro {base}. Empezá con: bash preparar.sh")
    con = sqlite3.connect(f"{base.resolve().as_uri()}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


def sortear(args):
    criterio = leer_claves(TRABAJO / "criterio.txt")
    faltan = [c for c in ("util", "no", "borde") if not criterio.get(c)]
    if faltan:
        sys.exit(f"Antes de sortear, escribí tu criterio en {TRABAJO}/criterio.txt. Falta: {', '.join(faltan)}")
    destino = TRABAJO / "muestra.csv"
    if destino.exists():
        sys.exit(f"Ya sorteaste: las 40 están en {destino}. Sortear de nuevo hasta que guste el resultado no sirve.")
    if args and not re.fullmatch(r"[0-9]{1,9}", args[0]):
        sys.exit("El número del sorteo va con cifras, por ejemplo: python3 muestra.py sortear 16")
    numero = int(args[0]) if args else random.SystemRandom().randrange(100000)
    todas = [f["id"] for f in abrir().execute("SELECT id FROM alertas ORDER BY id")]
    elegidas = sorted(random.Random(numero).sample(todas, CUANTAS))
    destino.write_text("alerta,decision,por_que\n" + "".join(f"{a},,\n" for a in elegidas), encoding="utf-8")
    (TRABAJO / "sorteo.txt").write_text(f"numero: {numero}\ncriterio al sortear:\n" + "\n".join(
        f"  {c}: {v}" for c, v in criterio.items()) + "\n", encoding="utf-8")
    print(f"Sorteo {numero}: {CUANTAS} de {len(todas)} alertas, sin repetir. Decidilas en {destino}")


def corta(hora):
    return hora[5:16].replace("T", " ")


def ver(args):
    con = abrir()
    if args:
        elegidas = [a.upper() for a in args]
    elif (TRABAJO / "muestra.csv").exists():
        elegidas = re.findall(r"^(A[0-9]{3})\b", (TRABAJO / "muestra.csv").read_text(encoding="utf-8-sig"), re.M)
    else:
        sys.exit("Todavía no sorteaste: python3 muestra.py sortear")
    for alerta in elegidas:
        e = con.execute("SELECT a.id AS alerta, e.* FROM alertas a JOIN eventos e ON e.id = a.evento WHERE a.id = ?", (alerta,)).fetchone()
        if e is None:
            sys.exit(f"No hay una alerta {alerta}. Van de A001 a A400.")
        quien = e["actor"] + (f" (a pedido de {e['en_nombre_de']})" if e["en_nombre_de"] else "")
        print(f"{alerta}  {e['hora'][5:10]} {e['hora'][11:19]}  {quien}  en {e['equipo']}  {e['objeto']}")
        # Una noche va de las 23:00 a las 11:00; se muestran las tareas que caen en ella.
        tareas = con.execute(
            "SELECT * FROM tareas WHERE date(desde, '-12 hours') = date(?, '-12 hours') ORDER BY desde, id", (e["hora"],))
        for t in tareas:
            print(f"      {t['id']}  {t['cuenta']:<18}  {t['equipo']:<8}  {corta(t['desde'])} a {corta(t['hasta'])[6:]}"
                  f"  anotada {corta(t['anotada'])}  {t['que']}")


def main(args):
    if args[:1] == ["sortear"] and len(args) <= 2:
        if not (TRABAJO / "criterio.txt").exists():
            sys.exit(f"No encuentro {TRABAJO}/criterio.txt. Empezá con: bash preparar.sh")
        sortear(args[1:])
    elif args[:1] == ["ver"]:
        ver(args[1:])
    else:
        sys.exit("Uso: python3 muestra.py sortear [NÚMERO], o python3 muestra.py ver [ALERTA]")


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except BrokenPipeError:
        sys.stderr.close()
