"""Inventa las dos series de la parte 5 y los registros de cada ronda. Para quien mantiene la clase.

  python3 rondas.py CARPETA      escribe rafaga.csv y largos.csv
"""
import csv
import random
import string
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

CONSULTAS = ["id", "hora", "cliente", "nombre", "tipo", "resultado", "respuestas", "ttl"]
PRESTAMOS = ["id", "inicio", "fin", "direccion", "mac", "equipo"]
FLUJOS = ["id", "inicio", "fin", "origen", "puerto_origen", "destino", "puerto_destino", "protocolo", "paquetes", "bytes"]
LOCAL = timezone(timedelta(hours=-3))


def utc(hora):
    return hora.astimezone(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def escribir(archivo, campos, filas):
    with open(archivo, "w", encoding="utf-8", newline="") as salida:
        tabla = csv.DictWriter(salida, campos, lineterminator="\n")
        tabla.writeheader()
        tabla.writerows(filas)


# --- Las dos series


def serie(azar, letra, cliente, hora, cuantas, pausa, nombre):
    filas = []
    for n in range(1, cuantas + 1):
        quien, encontrado = nombre(n)
        filas.append({"id": f"{letra}{n:02d}", "hora": utc(hora), "cliente": cliente, "nombre": quien, "tipo": "A",
                      "resultado": "NOERROR" if encontrado else "NXDOMAIN",
                      "respuestas": encontrado or "", "ttl": 300 if encontrado else ""})
        hora += timedelta(seconds=azar.uniform(*pausa))
    return filas


def series(carpeta):
    azar = random.Random(9)
    dia = datetime(2026, 11, 18, tzinfo=timezone.utc)
    letras = lambda n: "".join(azar.choice(string.ascii_lowercase) for _ in range(azar.randint(9, 14))) + ".example"
    huella = lambda n: ("".join(azar.choice("0123456789abcdef") for _ in range(40)) + ".fichas.example",
                        "127.0.0.2" if n in (9, 17) else "")
    escribir(carpeta / "rafaga.csv", CONSULTAS, serie(
        azar, "R", "10.7.1.34", dia.replace(hour=17, minute=12, second=5, microsecond=218000), 36, (1.2, 3.4),
        lambda n: (letras(n), "")))
    escribir(carpeta / "largos.csv", CONSULTAS, serie(
        azar, "L", "10.7.1.40", dia.replace(hour=15, minute=2, second=11, microsecond=640000), 24, (6, 16), huella))


# --- Una ronda: cinco consultas para cruzar

TEMAS = ["envases", "gas", "etiquetas", "fletes", "banco", "clima", "avisos", "fotos", "turnos", "cajones", "tapas", "agenda"]
EQUIPOS = ["taller", "mostrador", "deposito", "camion", "laboratorio", "archivo", "caja", "lavado", "tablet-2", "notebook-3"]
SITUACIONES = ["con", "sin", "otro-turno", "otro-equipo", "no-existe", "varias"]


def ronda(numero):
    """Devuelve (consultas, prestamos, flujos, situaciones). Sale siempre igual para el mismo número.

    con: se conecta y le contestan. sin: intenta y no vuelve nada. no-existe: NXDOMAIN.
    otro-turno: a esa dirección fue la misma IP, pero antes, cuando era de otro equipo.
    otro-equipo: a esa dirección fue otro equipo. varias: la respuesta trae dos direcciones.
    """
    azar = random.Random(numero)
    dia = datetime(2026, 11, 19, tzinfo=LOCAL)
    equipos = azar.sample(EQUIPOS, 9)
    macs = [f"00:00:5e:00:53:{n:02x}" for n in azar.sample(range(16, 250), 9)]
    ips = [f"10.7.1.{n}" for n in azar.sample(range(20, 90), 5)]

    # Cuatro direcciones cambian de equipo al mediodía. La última es del mismo equipo todo el día.
    prestamos, turnos = [], {}
    def prestar(ip, quien, desde, hasta):
        desde, hasta = (dia + timedelta(minutes=azar.uniform(*d), seconds=azar.randrange(60)) for d in (desde, hasta))
        p = {"inicio": desde.replace(microsecond=0), "fin": hasta.replace(microsecond=0),
             "direccion": ip, "mac": macs[quien], "equipo": equipos[quien]}
        prestamos.append(p)
        turnos.setdefault(ip, []).append(p)
    for n, ip in enumerate(ips[:4]):
        prestar(ip, 2 * n, (460, 490), (690, 720))
        prestar(ip, 2 * n + 1, (760, 790), (1050, 1080))
    prestar(ips[4], 8, (460, 490), (1050, 1080))

    situaciones = ["otro-turno"] + azar.sample([s for s in SITUACIONES if s != "otro-turno"], 4)
    azar.shuffle(situaciones)
    lugares = azar.sample([(ip, t) for ip in ips[:4] for t in (0, 1)], 8)
    servidores = [f"{red}.{n}" for red in ("192.0.2", "198.51.100", "203.0.113") for n in range(10, 250)]
    servidores = azar.sample(servidores, 20)
    temas = azar.sample(TEMAS, 8)
    consultas, flujos = [], []

    def preguntar(hora, ip, nombre, direcciones):
        c = {"hora": hora, "cliente": ip, "nombre": nombre, "tipo": "A",
             "resultado": "NOERROR" if direcciones else "NXDOMAIN",
             "respuestas": " ".join(direcciones), "ttl": azar.choice([60, 300, 3600]) if direcciones else ""}
        consultas.append(c)
        return c

    def conectar(hora, ip, servidor, vuelta):
        puerto = azar.randrange(32768, 60999)
        dura = timedelta(seconds=azar.uniform(2, 40)) if vuelta else timedelta(seconds=3, milliseconds=azar.randrange(10, 60))
        paquetes = azar.randrange(12, 60) if vuelta else 3
        comun = {"protocolo": "tcp"}
        flujos.append({**comun, "inicio": hora, "fin": hora + dura, "origen": ip, "puerto_origen": puerto,
                       "destino": servidor, "puerto_destino": 443, "paquetes": paquetes,
                       "bytes": paquetes * azar.randrange(120, 260) if vuelta else 180})
        if vuelta:
            demora = timedelta(milliseconds=azar.randrange(20, 80))
            flujos.append({**comun, "inicio": hora + demora, "fin": hora + dura - timedelta(milliseconds=8), "origen": servidor,
                           "puerto_origen": 443, "destino": ip, "puerto_destino": puerto, "paquetes": paquetes + 4,
                           "bytes": (paquetes + 4) * azar.randrange(500, 1100)})

    def en(turno, desde=0.45, hasta=0.85):
        return turno["inicio"] + (turno["fin"] - turno["inicio"]) * azar.uniform(desde, hasta)

    pedidas = []
    # «otro-turno» necesita que la IP haya sido de otro antes: va siempre a la tarde.
    tarde = next(x for x in lugares if x[1] == 1)
    lugares.remove(tarde)
    for situacion in situaciones:
        ip, t = tarde if situacion == "otro-turno" else lugares.pop()
        turno, tema, servidor = turnos[ip][t], temas.pop(), servidores.pop()
        hora, un_rato = en(turno), timedelta(seconds=azar.uniform(0.4, 3))
        direcciones = {"no-existe": [], "varias": [servidores.pop(), servidor]}.get(situacion, [servidor])
        if situacion == "varias":
            azar.shuffle(direcciones)
        c = preguntar(hora, ip, tema + ("-viejo.soderia.test" if situacion == "no-existe" else ".example"), direcciones)
        pedidas.append((c, situacion))
        if situacion in ("con", "sin", "varias"):
            conectar(hora + un_rato, ip, servidor, situacion != "sin")
        elif situacion == "otro-turno":
            antes = en(turnos[ip][0], 0.2, 0.4)
            preguntar(antes, ip, c["nombre"], direcciones)
            conectar(antes + un_rato, ip, servidor, True)
        elif situacion == "otro-equipo":
            despues = hora + timedelta(seconds=azar.uniform(5, 50))
            preguntar(despues, ips[4], c["nombre"], direcciones)
            conectar(despues + un_rato, ips[4], servidor, True)
    # Dos conexiones que nadie pide cruzar.
    for tema in temas[:2]:
        servidor, hora = servidores.pop(), en(turnos[ips[4]][0], 0.1, 0.9)
        preguntar(hora, ips[4], tema + ".example", [servidor])
        conectar(hora + timedelta(seconds=azar.uniform(0.4, 3)), ips[4], servidor, True)

    for letra, filas, clave in (("C", consultas, "hora"), ("P", prestamos, "inicio"), ("F", flujos, "inicio")):
        filas.sort(key=lambda f: f[clave])
        for n, f in enumerate(filas, 101):
            f["id"] = f"{letra}{n}"
            for campo in ("hora", "inicio", "fin"):
                if campo in f:
                    f[campo] = f[campo].isoformat() if letra == "P" else utc(f[campo])
    return consultas, prestamos, flujos, {c["id"]: s for c, s in sorted(pedidas, key=lambda x: x[0]["id"])}


if __name__ == "__main__":
    series(Path(sys.argv[1]))
