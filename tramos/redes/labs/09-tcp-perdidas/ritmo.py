#!/usr/bin/env python3
"""Simula una transferencia por TCP: qué se confirma, cuánto se espera y cuánto se manda.

Calcula con reglas y un reloj inventado: no abre conexiones ni mira la red de la máquina.

    ritmo.py rto 100 180 110               SRTT, RTTVAR y RTO después de cada medición, en ms
    ritmo.py seguir SEGMENTOS [opciones]   una transferencia, línea por línea
    ritmo.py medir SEGMENTOS [opciones]    solo el resumen
    ritmo.py preparar                      arma una ronda en trabajo/
    ritmo.py comprobar                     revisa trabajo/respuestas.txt

Opciones, con su valor por defecto:
    rtt=20         ida y vuelta, en ms: siempre la misma
    ventana=44     lo que anuncia el receptor, en segmentos
    pierde=3,7     qué envíos se pierden, contados desde el primero con datos
    perdida=0      porcentaje de envíos que se pierden, al azar
    semilla=1      la serie de sorteos: con la misma, el mismo resultado
    semillas=N     solo en medir: prueba las semillas de 1 a N
    minimo=rfc     rfc: al menos un segundo; linux: SRTT más 200 ms, al menos
"""
import heapq
import math
import pathlib
import random
import statistics
import sys
import unicodedata

TRABAJO = pathlib.Path("trabajo")
INICIAL = 10  # con cuántos segmentos se empieza: el valor de Linux, TCP_INIT_CWND
RELOJ = 1.0  # la G del RFC 6298, en ms
TOPE = 120_000.0  # el máximo de Linux, TCP_RTO_MAX


class Error(Exception):
    pass


class Espera:
    """La cuenta del RFC 6298, §2. Los tiempos van en milisegundos."""

    def __init__(self, minimo="rfc"):
        self.minimo = minimo
        self.srtt = self.rttvar = None
        self.rto = 1000.0

    def medir(self, r):
        if self.srtt is None:
            self.srtt, self.rttvar = r, r / 2
        else:
            # RTTVAR va primero: usa el SRTT anterior.
            self.rttvar = 0.75 * self.rttvar + 0.25 * abs(self.srtt - r)
            self.srtt = 0.875 * self.srtt + 0.125 * r
        self.rto = self.plazo(self.minimo)

    def plazo(self, minimo):
        margen = max(RELOJ, 4 * self.rttvar)
        if minimo == "linux":
            return min(self.srtt + max(200.0, margen), TOPE)
        return min(max(1000.0, self.srtt + margen), TOPE)


class Transferencia:
    """Un emisor con las reglas de los RFC 5681, 6298 y 6582, y un receptor que confirma todo."""

    def __init__(self, total, rtt=20.0, ventana=44, se_pierde=lambda envio: False, minimo="rfc"):
        self.total, self.rtt, self.ventana, self.se_pierde = total, rtt, ventana, se_pierde
        self.ahora, self.orden, self.agenda = 0.0, 0, []
        self.lineas = []  # [tiempo, sentido, número, motivo, si se pierde, ventana de congestión]
        self.espera = Espera(minimo)
        self.vence = None  # cuándo se cumple el plazo de repetición
        # Emisor. una: el primero sin confirmar. sigue: el próximo a mandar.
        self.una = self.sigue = 1
        self.cwnd, self.umbral = float(INICIAL), math.inf
        self.iguales, self.recuperando, self.marca = 0, False, -1
        self.envios, self.salida, self.veces = 0, {}, {}
        self.perdidos, self.por_espera, self.por_iguales, self.vencidos = [], 0, 0, set()
        self.freno_receptor = False
        # Receptor. falta: el próximo que espera. guardados: los que llegaron antes de tiempo.
        self.falta, self.guardados = 1, set()

    def agendar(self, cuando, que, dato=None):
        self.orden += 1
        heapq.heappush(self.agenda, (cuando, self.orden, que, dato))

    def arrancar_plazo(self):
        self.vence = self.ahora + self.espera.rto
        self.agendar(self.vence, "vence")

    def anotar(self, sentido, numero, motivo="", perdido=False):
        self.lineas.append([self.ahora, sentido, numero, motivo, perdido, 0])

    def permitido(self):
        """La ventana de congestión. Mientras repara, sin los segmentos que el RFC suma de más."""
        return int(self.umbral if self.recuperando else self.cwnd)

    def mandar(self, seg, motivo=""):
        self.envios += 1
        self.veces[seg] = self.veces.get(seg, 0) + 1
        self.salida.setdefault(seg, self.ahora)
        perdido = self.se_pierde(self.envios)
        if perdido:
            self.perdidos.append(seg)
        else:
            self.agendar(self.ahora + self.rtt / 2, "llega", seg)
        self.anotar(">", seg, motivo or ("otra vez" if self.veces[seg] > 1 else ""), perdido)
        if self.vence is None:  # RFC 6298, 5.1
            self.arrancar_plazo()

    def llenar(self):
        """Manda todo lo que permiten las dos ventanas."""
        propia = int(self.cwnd)
        if not self.recuperando and self.iguales in (1, 2):
            propia += self.iguales  # RFC 5681, §3.2, paso 1: uno nuevo por cada confirmación repetida
        while self.sigue <= self.total:
            en_viaje = self.sigue - self.una
            if en_viaje >= self.ventana and self.ventana < propia:
                self.freno_receptor = True
            if en_viaje >= min(propia, self.ventana):
                break
            self.sigue += 1
            self.mandar(self.sigue - 1)

    def llega(self, seg):
        """Lo que hace el receptor: guarda, y contesta cuál es el próximo que le falta."""
        if seg >= self.falta:
            self.guardados.add(seg)
        while self.falta in self.guardados:
            self.guardados.remove(self.falta)
            self.falta += 1
        self.agendar(self.ahora + self.rtt / 2, "confirma", self.falta)

    def confirma(self, falta):
        repetida = falta == self.una and self.sigue > self.una
        self.anotar("<", falta, "repetida" if repetida else "")
        linea = self.lineas[-1]
        if falta > self.una:
            nuevos = range(self.una, falta)
            # Karn, RFC 6298, §3: no se mide con lo que se mandó más de una vez.
            if all(self.veces[s] == 1 for s in nuevos):
                self.espera.medir(self.ahora - self.salida[falta - 1])
            self.una, self.sigue, self.iguales = falta, max(self.sigue, falta), 0
            if self.recuperando and falta > self.marca:
                # El RFC 6582 no deja reparar así lo que se pierde justo después de la tanda, porque sin
                # SACK podría confundirse. Acá no hay desorden ni copias, así que se acepta.
                self.cwnd, self.recuperando, self.marca = self.umbral, False, -1
            elif self.recuperando:  # RFC 6582: falta otro de la misma tanda
                self.cwnd = max(self.cwnd - len(nuevos) + 1, 1.0)
                self.por_iguales += 1
                self.mandar(falta, "falta otro de la misma tanda")
            elif self.cwnd < self.umbral:
                self.cwnd += 1
            else:
                self.cwnd += 1 / self.cwnd
            self.vence = None  # RFC 6298, 5.2 y 5.3
            if self.sigue > self.una:
                self.arrancar_plazo()
        elif repetida:
            self.iguales += 1
            if self.recuperando:
                self.cwnd += 1
            elif self.iguales == 3 and falta - 1 > self.marca:
                self.umbral = max((self.sigue - self.una) / 2, 2.0)
                self.marca, self.recuperando = self.sigue - 1, True
                self.por_iguales += 1
                self.mandar(falta, "tres confirmaciones repetidas")
                self.arrancar_plazo()  # §5: nunca antes de un RTO desde el último envío de ese segmento
                self.cwnd = self.umbral + 3
        linea[5] = self.permitido()
        self.llenar()

    def se_cumple(self):
        if self.una not in self.vencidos:  # RFC 5681, ecuación 4
            self.umbral = max((self.sigue - self.una) / 2, 2.0)
        self.vencidos.add(self.una)
        self.cwnd, self.recuperando, self.iguales = 1.0, False, 0
        self.marca = max(self.veces)
        self.por_espera += 1
        plazo = self.espera.rto
        self.espera.rto = min(self.espera.rto * 2, TOPE)  # 5.5: se duplica
        self.vence, self.sigue = None, self.una + 1
        self.mandar(self.una, f"venció el timeout de {plazo:.0f} ms")

    def correr(self):
        self.anotar(">", "SYN")
        self.ahora = self.rtt
        self.anotar("<", "SYN-ACK")
        self.lineas[-1][5] = INICIAL
        self.espera.medir(self.rtt)
        self.llenar()
        while self.una <= self.total:
            self.ahora, _, que, dato = heapq.heappop(self.agenda)
            if que == "llega":
                self.llega(dato)
            elif que == "confirma":
                self.confirma(dato)
            elif self.vence == self.ahora:
                self.se_cumple()
        return self


def leer_opciones(partes, permitidas):
    dadas = {}
    for parte in partes:
        nombre, _, valor = parte.partition("=")
        if nombre not in permitidas or nombre in dadas or not valor:
            raise Error(f"no entiendo {parte!r}. Opciones: {', '.join(permitidas)}")
        dadas[nombre] = valor
    if "pierde" in dadas and "perdida" in dadas:
        raise Error("elegí una: pierde= dice qué envíos se pierden; perdida= los sortea")

    def numero(nombre, defecto, desde, hasta, tipo=int):
        try:
            valor = tipo(dadas.get(nombre, defecto))
        except ValueError:
            raise Error(f"{nombre}= necesita un número") from None
        if not desde <= valor <= hasta:
            raise Error(f"{nombre}= va de {desde} a {hasta}")
        return valor

    listas = {
        "rtt": numero("rtt", 20, 1, 10_000, float),
        "ventana": numero("ventana", 44, 1, 10_000),
        "perdida": numero("perdida", 0, 0, 30, float),
        "semilla": numero("semilla", 1, 0, 10**9),
        "semillas": numero("semillas", 0, 0, 1000),
        "minimo": dadas.get("minimo", "rfc"),
        "pierde": set(),
    }
    if listas["minimo"] not in ("rfc", "linux"):
        raise Error("minimo= es rfc o linux")
    if "pierde" in dadas:
        try:
            listas["pierde"] = {int(n) for n in dadas["pierde"].split(",")}
        except ValueError:
            raise Error("pierde= lleva números separados por comas: pierde=3,7") from None
    return listas


def simular(total, o, semilla=None):
    if o["perdida"]:
        azar = random.Random(o["semilla"] if semilla is None else semilla)
        se_pierde = lambda envio: azar.random() * 100 < o["perdida"]
    else:
        se_pierde = lambda envio: envio in o["pierde"]
    return Transferencia(total, o["rtt"], o["ventana"], se_pierde, o["minimo"]).correr()


def texto_linea(linea, ventana, con_motivo):
    cuando, sentido, numero, motivo, perdido, propia = linea
    if numero == "SYN":
        texto = "> SYN"
    elif sentido == ">":
        texto = f"> seg {numero}"
    elif numero == "SYN-ACK":
        texto = f"< SYN-ACK  ventana {ventana}"
    else:
        texto = f"< ack {numero:<4} ventana {ventana}"
    nota = [motivo] if motivo else []
    if propia:
        nota.insert(0, f"congestión {propia}")
    if perdido:
        nota.append("se pierde en el camino")
    return f"{cuando:9.1f}  {texto:<26}{'; '.join(nota) if con_motivo else ''}".rstrip()


def resumen(t):
    return (f"{t.ahora:.0f} ms hasta la última confirmación. Envíos con datos: {t.envios}; perdidos: {len(t.perdidos)}; "
            f"repetidos por timeout: {t.por_espera}; por confirmaciones repetidas: {t.por_iguales}.")


def orden_seguir(total, o):
    t = simular(total, o)
    print("Calculado con reglas, no observado en una red. Tiempos en ms, vistos desde quien manda.")
    print("«ack 4»: tengo todo hasta el 3 y me falta el 4. «ventana»: la que anuncia el receptor.")
    print("«congestión»: cuántos segmentos se permite tener en viaje quien manda.\n")
    for linea in t.lineas:
        print(texto_linea(linea, o["ventana"], True))
    print("\n" + resumen(t))


def orden_medir(total, o):
    if not o["semillas"]:
        print(resumen(simular(total, o)))
        return
    todas = [simular(total, o, semilla) for semilla in range(1, o["semillas"] + 1)]
    tiempos = sorted(t.ahora for t in todas)
    print(f"{len(todas)} semillas. Sin ninguna pérdida: {sum(not t.perdidos for t in todas)}. "
          f"Con algún timeout vencido: {sum(t.por_espera > 0 for t in todas)}.")
    print(f"Tiempo en ms: el menor {tiempos[0]:.0f}; el del medio {statistics.median(tiempos):.0f}; el mayor {tiempos[-1]:.0f}.")


def orden_espera(medidas):
    try:
        numeros = [float(m.replace(",", ".")) for m in medidas]
    except ValueError:
        raise Error("las mediciones son números en ms: ritmo.py rto 100 180 110") from None
    if not numeros or not all(0 < n <= 60_000 for n in numeros):
        raise Error("hace falta al menos una medición, mayor que 0 y hasta 60000 ms")
    cuenta = Espera()
    print("  medición      SRTT    RTTVAR   SRTT+4·RTTVAR   RTO del RFC   RTO con el mínimo de Linux")
    for r in numeros:
        cuenta.medir(r)
        print(f"{r:10.1f}{cuenta.srtt:10.2f}{cuenta.rttvar:10.2f}{cuenta.srtt + 4 * cuenta.rttvar:16.2f}"
              f"{cuenta.plazo('rfc'):14.2f}{cuenta.plazo('linux'):15.2f}")


# La ronda. Los casos se arman al azar y las respuestas salen de la misma simulación.

def caso_al_azar(azar, clase):
    rtt = azar.choice([20, 40, 60, 80, 120, 160])
    minimo = azar.choice(["rfc", "linux"])
    if clase == "espera":
        total = azar.randint(4, 10)
        return Transferencia(total, rtt, 44, {total - azar.randint(0, 2)}.__contains__, minimo)
    if clase == "iguales":
        total = azar.randint(5, 10)
        return Transferencia(total, rtt, 44, {azar.randint(1, total - 3)}.__contains__, minimo)
    if clase == "receptor":
        return Transferencia(azar.randint(7, 12), rtt, azar.randint(2, 5))
    return Transferencia(azar.randint(6, 16), rtt, 44)


AYUDA = """\
# Completá después del signo =. Para R1 y R2, los dos RTO en ms: el del RFC y el que
# da el mínimo de Linux, separados por un espacio y sin punto de miles: R1 = 1000 340
# Para cada transferencia, una de estas cuatro:
#   timeout SEGMENTO MS   se perdió ese segmento y se repitió al vencer el timeout
#   iguales SEGMENTO MS   se perdió ese segmento y se repitió por confirmaciones repetidas
#   receptor              no se repitió nada, y lo que estaba en viaje llegó a la ventana
#                         anunciada cuando todavía quedaba algo por mandar
#   nada                  no se repitió nada y la ventana anunciada nunca frenó
# MS son los milisegundos entre la primera vez que salió ese segmento y la segunda.
"""


def orden_preparar():
    if TRABAJO.exists():
        raise Error("ya hay una ronda en trabajo/. Cambiale el nombre o borrala para armar otra")
    azar = random.Random()
    clases = ["espera", "iguales", "receptor", "nada"]
    clases.append(azar.choice(clases))
    azar.shuffle(clases)
    ronda = ["Calculado con reglas, no observado en una red. Tiempos en ms, vistos desde quien manda.",
             "Se empieza con 10 segmentos como máximo en viaje. «ack 4»: me falta el 4.", ""]
    respuestas = [AYUDA]
    for n in (1, 2):
        medidas = [azar.randrange(40, 900, 20) for _ in range(2)]
        ronda.append(f"R{n}: mediciones {medidas[0]} {medidas[1]}")
        respuestas.append(f"R{n} =\n")
    for letra, clase in zip("ABCDE", clases):
        t = caso_al_azar(azar, clase).correr()
        ronda += ["", f"Transferencia {letra}: {t.total} segmentos"]
        ronda += [texto_linea(linea, t.ventana, False) for linea in t.lineas]
        respuestas.append(f"{letra} =\n")
    TRABAJO.mkdir()
    (TRABAJO / "ronda.txt").write_text("\n".join(ronda) + "\n", "utf-8")
    (TRABAJO / "respuestas.txt").write_text("".join(respuestas), "utf-8")
    print("Leé trabajo/ronda.txt y completá trabajo/respuestas.txt.")


def releer(ronda):
    """Saca las respuestas de la propia ronda: no hay un archivo con las soluciones."""
    buenas = {}
    for bloque in ronda.split("\n\n"):
        for linea in bloque.splitlines():
            if linea.startswith("R") and "mediciones" in linea:
                cuenta = Espera()
                for m in linea.split("mediciones")[1].split():
                    cuenta.medir(float(m))
                buenas[linea.split(":")[0]] = [cuenta.plazo("rfc"), cuenta.plazo("linux")]
        if not bloque.startswith("Transferencia "):
            continue
        titulo, *lineas = bloque.strip().splitlines()
        total, salidas, en_viaje_hasta, iguales, hallado, frenado = int(titulo.split()[2]), {}, 0, 0, None, False
        falta, ventana = 1, 0
        for i, linea in enumerate(lineas):
            cuando, sentido, que, *resto = linea.split()
            if que == "SYN":
                continue
            if sentido == "<":
                ventana = int(resto[-1])
                if que == "ack":
                    iguales, falta = (iguales + 1, falta) if int(resto[0]) == falta else (0, int(resto[0]))
            elif int(resto[0]) in salidas:
                seg = int(resto[0])
                hallado = hallado or ["iguales" if iguales >= 3 else "espera", seg, float(cuando) - salidas[seg]]
            else:
                salidas[int(resto[0])] = float(cuando)
                en_viaje_hasta = int(resto[0])
            siguiente = lineas[i + 1].split()[1] if i + 1 < len(lineas) else "<"
            if sentido == ">" and siguiente == "<" and en_viaje_hasta < total and en_viaje_hasta - falta + 1 >= ventana:
                frenado = True
        buenas[titulo.split()[1].rstrip(":")] = hallado or ["receptor" if frenado else "nada"]
    return buenas


SINONIMOS = {"espera": "espera", "timeout": "espera", "plazo": "espera", "iguales": "iguales", "repetidas": "iguales",
             "duplicate": "iguales", "duplicates": "iguales", "receptor": "receptor", "receiver": "receptor",
             "nada": "nada", "ninguna": "nada", "nothing": "nada", "none": "nada"}


def normalizar(texto):
    """Los datos de una respuesta, en cualquier orden de escritura razonable: 340, 340.0, 340 ms o 340,0."""
    texto = "".join(c for c in unicodedata.normalize("NFD", texto.lower()) if not unicodedata.combining(c))
    datos = []
    for palabra in texto.replace("·", " ").replace(";", " ").replace(", ", " ").split():
        palabra = palabra.strip("().,")
        palabra = palabra[:-2] if palabra.endswith("ms") else palabra
        if palabra in ("", "seg", "segmento", "segment", "y", "and"):
            continue
        try:
            datos.append(float(palabra.replace(",", ".")))
        except ValueError:
            datos.append(SINONIMOS.get(palabra, palabra))
    return datos


def iguales(dada, buena):
    # El segmento es un entero y va exacto; la tolerancia de 1 es solo para los milisegundos.
    return len(dada) == len(buena) and all(
        a == b if isinstance(b, (str, int)) or isinstance(a, str) else abs(a - b) <= 1 for a, b in zip(dada, buena))


def orden_comprobar():
    try:
        ronda = (TRABAJO / "ronda.txt").read_text("utf-8")
        texto = (TRABAJO / "respuestas.txt").read_text("utf-8")
    except FileNotFoundError:
        raise Error("no hay una ronda en trabajo/: corré bash preparar.sh") from None
    dadas = {}
    for linea in texto.splitlines():
        if "=" in linea and not linea.lstrip().startswith("#"):
            nombre, _, valor = linea.partition("=")
            dadas[nombre.strip().upper()] = normalizar(valor)
    bien = 0
    buenas = releer(ronda)
    for nombre, buena in buenas.items():
        dada = dadas.get(nombre, [])
        if not dada:
            print(f"{nombre}: sin contestar")
        elif iguales(dada, buena):
            bien += 1
            print(f"{nombre}: bien")
        elif nombre[0] == "R" and (len(dada) != 2 or any(isinstance(d, str) for d in dada)):
            print(f"{nombre}: escribí dos números separados por un espacio, sin punto de miles")
        elif nombre[0] == "R":
            print(f"{nombre}: revisala. ¿Actualizaste RTTVAR antes que SRTT? ¿Qué mínimo va en cada uno?")
        elif dada[0] != buena[0]:
            print(f"{nombre}: revisala. Buscá si algún segmento salió dos veces y qué había llegado justo antes")
        elif len(dada) != len(buena):
            print(f"{nombre}: faltan o sobran datos")
        else:
            print(f"{nombre}: la clase está bien; revisá el segmento y los milisegundos")
    print(f"{bien} de {len(buenas)}")
    return 0 if buenas and bien == len(buenas) else 1


def main(partes):
    orden = partes[0] if partes else ""
    if orden == "rto":
        return orden_espera(partes[1:])
    if orden in ("seguir", "medir") and len(partes) > 1:
        try:
            total = int(partes[1])
        except ValueError:
            raise Error("primero va la cantidad de segmentos") from None
        permitidas = ["rtt", "ventana", "pierde", "perdida", "semilla", "minimo"]
        if orden == "medir":
            permitidas.append("semillas")
        o = leer_opciones(partes[2:], permitidas)
        if not 1 <= total <= (60 if orden == "seguir" else 20_000):
            raise Error("seguir acepta de 1 a 60 segmentos; medir, de 1 a 20000")
        return (orden_seguir if orden == "seguir" else orden_medir)(total, o)
    if partes == ["preparar"]:
        return orden_preparar()
    if partes == ["comprobar"]:
        return orden_comprobar()
    print(__doc__.strip())
    return 0 if not partes else 2


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Error as error:
        sys.exit(f"ritmo.py: {error}")
