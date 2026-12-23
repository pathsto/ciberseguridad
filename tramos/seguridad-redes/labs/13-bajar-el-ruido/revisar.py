"""Arma la ronda y revisa lo que escribiste en trabajo/. Las respuestas no están acá: se calculan."""
import csv
import random
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

from contar import EQUIPOS, LAB, Aviso, aplicar, correr, cuenta, leer_avisos, leer_fichero, leer_problemas

CAMBIOS = {"A": "a-precisa", "B": "b-limite", "C": "c-excepto", "D": "d-apagar"}
SEMANAS = ("datos/semana-1.csv", "datos/semana-2.csv")
TOPE = 12
DECISION, ULTIMA = date(2026, 11, 23), date(2027, 5, 23)
RESPUESTAS = """# Ronda {numero}. Escribí tres números por renglón: útiles, inútiles y perdidos.
# Por ejemplo: antes: 4 9 1
antes:
A:
B:
C:
D:
# Los números (columna n) de los avisos en que la regla se equivocó, separados por espacios.
# Si no hay ninguno, escribí: ninguno
equivocada:
"""
CAMBIO = """# Tu cambio. Podés repetir el renglón «cambio:» y borrar los que no uses.
cambio:
cambio:
motivo:
alcance:
# La fecha va como AAAA-MM-DD
revisar:
# Tres números de la semana 1: útiles, inútiles y perdidos
antes:
despues:
no ve:
"""


# --- La ronda


def sortear(numero):
    """Un día de avisos de la misma fábrica, con su lista de problemas."""
    azar = random.Random(numero)
    avisos, problemas = [], []

    def anotar(minuto, equipo, ruta, caso=""):
        avisos.append((minuto, equipo, ruta, caso))

    def problema(*pedidos):
        problemas.append(f"R{len(problemas) + 1}")
        for minuto, equipo, ruta in pedidos:
            anotar(minuto, equipo, ruta, problemas[-1])

    paginas = ["/ayuda/administrar-envios", "/ayuda/administrar-colores", "/fotos/equipo-admin.jpg"]
    panel = ["/admin/usuarios", "/admin/permisos", "/admin/precios"]
    for hora in azar.sample([15, 375, 735, 1095], azar.randint(2, 4)):
        anotar(hora, "respaldos", "/admin/respaldo")
    # Cada equipo tiene su propio horario, así dos hechos distintos no se mezclan por casualidad.
    uno, otro, tercero = azar.sample(["taller", "deposito", "ventas"], 3)
    base = azar.randint(800, 860)
    anotar(base, uno, azar.choice(paginas))
    if azar.random() < 0.6:
        problema((base + azar.randint(10, 50), uno, azar.choice(panel)))
    else:
        anotar(base + azar.randint(10, 50), uno, azar.choice(paginas))
    base = azar.randint(700, 1000)
    if azar.random() < 0.5:
        problema(*[(base + 2 * i, otro, azar.choice(panel)) for i in range(azar.randint(2, 3))])
    else:
        problema((base, otro, "/viejo" + azar.choice(panel)))
    for i in range(azar.randint(1, 2)):
        anotar(900 + 90 * i + azar.randint(0, 20), tercero, azar.choice(paginas))
    for i in range(azar.randint(1, 2)):
        anotar(860 + 20 * i + azar.randint(0, 9), "gestion", azar.choice(panel))
    if azar.random() < 0.5:
        problema((azar.randint(100, 300), "gestion", azar.choice(panel)))
    if azar.random() < 0.5:
        problema((1100 + azar.randint(0, 9), "respaldos", azar.choice(panel)))
    if azar.random() < 0.5:
        problema()  # un problema que se supo por otro lado: la regla nunca avisó
    return sorted(avisos), problemas


def preparar(numero, destino):
    destino.mkdir(parents=True)
    avisos, problemas = sortear(numero)
    medianoche = datetime(2026, 11, 18)
    with open(destino / "ronda.csv", "w", encoding="utf-8", newline="") as hoja:
        filas = csv.writer(hoja, lineterminator="\n")
        filas.writerow(["n", "hora", "origen", "ruta", "caso"])
        for n, (minuto, equipo, ruta, caso) in enumerate(avisos, 1):
            hora = medianoche + timedelta(minutes=minuto)
            filas.writerow([n, f"{hora:%Y-%m-%dT%H:%MZ}", EQUIPOS[equipo], ruta, caso])
    vistos = {caso for *_, caso in avisos}
    with open(destino / "ronda-problemas.csv", "w", encoding="utf-8", newline="") as hoja:
        filas = csv.writer(hoja, lineterminator="\n")
        filas.writerow(["caso", "como_se_supo"])
        for caso in problemas:
            filas.writerow([caso, "por un aviso" if caso in vistos else "por el registro del servidor"])
    (destino / "numero.txt").write_text(f"{numero}\n", encoding="utf-8")
    (destino / "respuestas.txt").write_text(RESPUESTAS.format(numero=numero), encoding="utf-8")
    (destino / "cambio.txt").write_text(CAMBIO, encoding="utf-8")
    print(f"Ronda {numero}: {len(avisos)} avisos en {destino.name}/ronda.csv y {len(problemas)} problemas en ronda-problemas.csv.")


def esperado(destino):
    """Los tres números de cada cambio y los avisos en que la regla se equivocó."""
    archivo = destino / "ronda.csv"
    avisos, problemas = leer_avisos(archivo), leer_problemas(archivo)
    cuentas = {"antes": cuenta(avisos, problemas)}
    for letra, nombre in CAMBIOS.items():
        cambios = leer_fichero(LAB / "cambios" / f"{nombre}.txt")["cambio"]
        cuentas[letra] = cuenta(aplicar(cambios, avisos), problemas)
    # La regla dice «pedido a la administración»: se equivoca si la ruta no es de la administración.
    equivocadas = {int(a["n"]) for a in avisos if "/admin/" not in a["ruta"]}
    return {k: (u, i, len(p)) for k, (u, i, p) in cuentas.items()}, equivocadas


def numeros(texto):
    return [int(x) for x in re.findall(r"\b\d+\b", texto or "")]


def revisar_ronda(destino):
    cuentas, equivocadas = esperado(destino)
    dadas = {k.lower(): v for k, v in leer_fichero(destino / "respuestas.txt").items()}
    bien = True
    for clave, valores in cuentas.items():
        escrito = numeros(dadas.get(clave.lower()))
        if len(escrito) != 3:
            print(f"FALTA    {clave}: van tres números, útiles, inútiles y perdidos")
            bien = False
            continue
        mal = [n for n, a, b in zip(("útiles", "inútiles", "perdidos"), escrito, valores) if a != b]
        print(f"REVISAR  {clave}: {', '.join(mal)}" if mal else f"bien     {clave}")
        bien = bien and not mal
    texto = dadas.get("equivocada", "")
    if not texto:
        print("FALTA    equivocada: los números de los avisos, o «ninguno»")
        bien = False
    else:
        marcadas = set(numeros(texto))
        sobran, faltan = marcadas - equivocadas, equivocadas - marcadas
        if sobran:
            print(f"REVISAR  equivocada: hay {len(sobran)} de más. Mirá si la ruta es de la administración")
        if faltan:
            print(f"REVISAR  equivocada: {'falta' if len(faltan) == 1 else 'faltan'} {len(faltan)}")
        if not sobran and not faltan:
            print("bien     equivocada")
        bien = bien and not sobran and not faltan
    print("Ronda: todo coincide." if bien else "Ronda: hay algo para revisar.")
    return bien


# --- El cambio elegido


def revisar_cambio(destino):
    ficha = leer_fichero(destino / "cambio.txt")
    if not ficha["cambio"]:
        print("FALTA    cambio: no hay ningún renglón «cambio:» completo")
        return False
    bien = True

    def nota(ok, texto):
        nonlocal bien
        print(f"{'bien   ' if ok else 'REVISAR'}  {texto}")
        bien = bien and ok

    medidas = []
    for i, semana in enumerate(SEMANAS, 1):
        avisos, problemas = leer_avisos(LAB / semana), leer_problemas(LAB / semana)
        antes, despues = cuenta(avisos, problemas), cuenta(aplicar(ficha["cambio"], avisos), problemas)
        medidas.append((antes, despues))
        total = despues[0] + despues[1]
        nota(total <= TOPE, f"semana {i}: quedan {total} avisos; el tope es {TOPE}")
        nuevos = [p for p in despues[2] if p not in antes[2]]
        nota(not nuevos, f"semana {i}: " + (f"se deja de ver {' '.join(nuevos)}" if nuevos else "no se pierde ningún caso que la regla ya viera"))
    for clave, valores in zip(("antes", "despues"), medidas[0]):
        escrito, real = numeros(ficha.get(clave)), [valores[0], valores[1], len(valores[2])]
        nota(escrito == real, f"{clave}: los tres números de la semana 1" + ("" if escrito == real else " no son los que da tu cambio"))
    for clave in ("motivo", "alcance", "no ve"):
        nota(bool(ficha.get(clave)), f"{clave}: " + ("está escrito" if ficha.get(clave) else "falta"))
    try:
        fecha = datetime.strptime(ficha.get("revisar", ""), "%Y-%m-%d").date()
        nota(DECISION < fecha <= ULTIMA, f"revisar: {fecha}" + ("" if DECISION < fecha <= ULTIMA else f" tiene que ser posterior al {DECISION} y no pasar del {ULTIMA}"))
    except ValueError:
        nota(False, "revisar: va una fecha como 2027-02-01")
    print("Cambio: cumple lo que se puede contar. El motivo y el alcance los juzgás vos." if bien else "Cambio: hay algo para revisar.")
    return bien


def main(args):
    if len(args) == 3 and args[0] == "preparar":
        preparar(int(args[1]), Path(args[2]))
        return 0
    if len(args) == 2 and args[0] in ("ronda", "cambio", "todo"):
        partes = {"ronda": [revisar_ronda], "cambio": [revisar_cambio], "todo": [revisar_ronda, revisar_cambio]}
        return 0 if all([parte(Path(args[1])) for parte in partes[args[0]]]) else 1
    raise Aviso("Uso: bash check.sh, bash check.sh ronda o bash check.sh cambio")


if __name__ == "__main__":
    sys.exit(correr(main))
