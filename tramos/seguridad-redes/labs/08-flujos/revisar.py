"""Arma trabajo/ y revisa lo que escribas ahí. Dice qué renglón mirar, no la respuesta.

  python3 revisar.py preparar NUMERO CARPETA
  python3 revisar.py flujos|series|todo CARPETA
"""
import csv
import io
import random
import re
import sys
from pathlib import Path

from capturas import PUERTOS, renglones
from flujos import CAMPOS, agrupar, escribir, leer_pcap

LAB = Path(__file__).resolve().parent
CAPTURA = LAB / "datos" / "captura.pcap"
FORMAS = {
    "muchos-a-uno": "many-to-one",
    "uno-a-puertos": "one-to-ports",
    "uno-a-equipos": "one-to-hosts",
    "uno-a-uno": "one-to-one",
}
VUELTAS = {"con": True, "with": True, "sin": False, "without": False}
RESPUESTAS = """\
# Parte 2. Cuántos segundos de silencio cierran un flujo, por ejemplo: silencio 90
silencio

# Parte 5. En cada serie, la forma y si hay renglones de vuelta, por ejemplo: A uno-a-uno sin
A
B
C
D
"""


# --- Las cuatro series de la ronda


def armar(numero):
    """Letra -> (forma, si hay vuelta, renglones). Sale siempre igual para el mismo número."""
    azar = random.Random(numero)
    formas = azar.sample(list(FORMAS), 3)
    formas.append(azar.choice(formas))
    azar.shuffle(formas)
    vueltas = [True, False, azar.random() < 0.5, azar.random() < 0.5]
    azar.shuffle(vueltas)
    ronda = {}
    for letra, forma, vuelta in zip("ABCD", formas, vueltas):
        cuantos = azar.randrange(12, 19)
        equipos = [f"10.8.1.{n}" for n in azar.sample(range(11, 60), 9)]
        servidores = [f"10.8.2.{n}" for n in azar.sample(range(10, 60), cuantos)]
        puerto = azar.choice(PUERTOS)
        if forma == "muchos-a-uno":
            ida = [(e, servidores[0], puerto) for e in equipos + azar.sample(equipos, cuantos - 9)]
            azar.shuffle(ida)
        elif forma == "uno-a-puertos":
            ida = [(equipos[0], servidores[0], p) for p in azar.sample(PUERTOS, cuantos)]
        elif forma == "uno-a-equipos":
            ida = [(equipos[0], s, puerto) for s in servidores]
        else:
            ida = [(equipos[0], servidores[0], puerto)] * cuantos
        ronda[letra] = forma, vuelta, renglones(azar, ida, azar.randrange(3600, 20000), vuelta)
    return ronda


def preparar(numero, carpeta):
    carpeta.mkdir(parents=True, exist_ok=True)
    (carpeta / "numero.txt").write_text(f"{numero}\n", encoding="utf-8")
    (carpeta / "respuestas.txt").write_text(RESPUESTAS, encoding="utf-8")
    (carpeta / "flujos.csv").write_text(",".join(CAMPOS) + "\n", encoding="utf-8")
    for letra, (_, _, filas) in armar(numero).items():
        with open(carpeta / f"serie-{letra}.csv", "w", encoding="utf-8", newline="") as archivo:
            escribir(filas, archivo)
    print(f"Ronda {numero} lista en {carpeta}/")


# --- Leer lo que escribió la persona


def leer_respuestas(carpeta):
    dadas = {}
    for linea in (carpeta / "respuestas.txt").read_text(encoding="utf-8-sig").splitlines():
        partes = re.split(r"[\s:=]+|\s-\s", linea.split("#")[0].strip().lower())
        partes = [p for p in partes if p and p != "-"]
        if len(partes) > 1:
            if partes[0] in dadas:
                sys.exit(f"«{partes[0]}» está dos veces en respuestas.txt. Dejá una sola.")
            dadas[partes[0]] = partes[1:]
    return dadas


def leer_hora(texto):
    """Acepta la hora sola o con fecha, con Z, +00:00 o nada. Devuelve milisegundos del día, o None."""
    m = re.fullmatch(r"(?:2026-11-04[T ])?(\d{1,2}):(\d\d):(\d\d)(?:[.,](\d{1,6}))?(?:Z|\+00:?00| ?UTC)?", texto.strip(), re.I)
    if not m:
        return None
    h, minuto, s, resto = m.groups()
    micros = int((resto or "0").ljust(6, "0"))
    return ((int(h) * 60 + int(minuto)) * 60 + int(s)) * 1_000_000 + micros


def leer_flujos(carpeta):
    texto = (carpeta / "flujos.csv").read_text(encoding="utf-8-sig")
    lineas = [linea for linea in texto.splitlines() if linea.strip(" ,;\t")]
    if not lineas:
        sys.exit("flujos.csv está vacío: tiene que empezar con el renglón de los nombres de los campos.")
    separador = max(",;\t", key=lineas[0].count)
    filas = list(csv.reader(io.StringIO("\n".join(lineas)), delimiter=separador, skipinitialspace=True))
    titulos = [t.strip().lower() for t in filas[0]]
    if sorted(titulos) != sorted(CAMPOS):
        sys.exit("El primer renglón de flujos.csv tiene que traer estos nombres:\n" + ",".join(CAMPOS))
    leidas = []
    for n, fila in enumerate(filas[1:], 1):
        if len(fila) != len(CAMPOS):
            sys.exit(f"Flujo {n}: tiene {len(fila)} campos y van {len(CAMPOS)}. ¿Falta o sobra una coma?")
        f = dict(zip(titulos, (valor.strip() for valor in fila)))
        for campo in ("inicio", "fin"):
            f[campo] = leer_hora(f[campo])
            if f[campo] is None:
                sys.exit(f"Flujo {n}: no entiendo la hora de «{campo}». Va como 13:20:02.110, en UTC.")
        for campo in ("puerto_origen", "puerto_destino", "paquetes", "bytes"):
            if not re.fullmatch(r"[0-9]+", f[campo]):
                sys.exit(f"Flujo {n}: «{campo}» va en números enteros, sin puntos ni espacios.")
            f[campo] = int(f[campo])
        f["protocolo"] = {"6": "tcp", "17": "udp"}.get(f["protocolo"], f["protocolo"].lower())
        leidas.append(f)
    return leidas


def silencio_elegido(dadas):
    valor = "".join(dadas.get("silencio", [])).replace(",", ".")
    m = re.fullmatch(r"(\d{1,7}(?:\.\d{1,6})?)(?:s|seg|segundos|seconds|sec)?\.?", valor)
    if not m or float(m[1]) <= 0:
        sys.exit("Falta el silencio en respuestas.txt, en segundos y mayor que cero. Por ejemplo: silencio 90")
    return m[1]


# --- Revisar


def revisar_flujos(carpeta):
    texto = silencio_elegido(leer_respuestas(carpeta))
    esperados = agrupar(leer_pcap(CAPTURA), round(float(texto) * 1_000_000))
    dia = 86_400_000_000
    faltan = [{**f, "inicio": f["inicio"] % dia, "fin": f["fin"] % dia} for f in esperados]
    dados, claves, mal = leer_flujos(carpeta), CAMPOS[2:7], 0
    sueltos = []
    for n, f in enumerate(dados, 1):  # primero, los que están bien del todo
        if f in faltan:
            faltan.remove(f)
        else:
            sueltos.append((n, f))
    for n, f in sueltos:
        mal += 1
        parecidos = [e for e in faltan if all(e[c] == f[c] for c in claves)]
        if not parecidos:
            print(f"Flujo {n}: sobra, está repetido o alguna dirección o puerto no es de la captura.")
            continue
        cerca = max(parecidos, key=lambda e: sum(e[c] == f[c] for c in CAMPOS))
        print(f"Flujo {n}: revisá " + ", ".join(c for c in CAMPOS if cerca[c] != f[c]) + ".")
    if len(dados) < len(esperados):
        print(f"Con {texto} segundos de silencio faltan flujos: escribiste {len(dados)}.")
    if sum(f["paquetes"] for f in dados) != 30:
        print("La suma de «paquetes» no da 30: hay paquetes sin contar o contados dos veces.")
    if mal or faltan:
        print("Flujos: todavía no coincide.")
        return False
    print(f"Flujos: todo coincide, con {texto} segundos de silencio.")
    return True


def revisar_series(carpeta):
    dadas, bien = leer_respuestas(carpeta), True
    numero = int((carpeta / "numero.txt").read_text(encoding="utf-8"))
    ingles = {en: es for es, en in FORMAS.items()}
    for letra, (forma, vuelta, _) in armar(numero).items():
        dada = dadas.get(letra.lower())
        if dada:  # «uno a uno sin» también vale
            dada = ["-".join(dada[:-1]), dada[-1]]
        if not dada:
            print(f"Serie {letra}: falta.")
        elif ingles.get(dada[0], dada[0]) not in FORMAS or dada[1] not in VUELTAS:
            print(f"Serie {letra}: no entiendo «{' '.join(dada).strip()}». Va una forma y después con o sin, como: uno-a-uno sin")
        elif ingles.get(dada[0], dada[0]) != forma:
            print(f"Serie {letra}: revisá la forma. ¿Qué campo cambia de un renglón a otro, además de puerto_origen?")
        elif VUELTAS[dada[1]] != vuelta:
            print(f"Serie {letra}: revisá la vuelta. ¿Hay renglones con origen y destino cambiados de lugar?")
        else:
            continue
        bien = False
    print("Series: todo coincide." if bien else "Series: todavía no coincide.")
    return bien


if __name__ == "__main__":
    que, carpeta = sys.argv[1], Path(sys.argv[-1])
    if que == "preparar":
        preparar(int(sys.argv[2]), carpeta)
    else:
        partes = {"flujos": [revisar_flujos], "series": [revisar_series], "todo": [revisar_flujos, revisar_series]}
        try:
            resultados = [revisar(carpeta) for revisar in partes[que]]
        except (OSError, UnicodeDecodeError) as error:
            sys.exit(f"No puedo leer lo que hay en {carpeta}/: {error}")
        sys.exit(0 if all(resultados) else 1)
