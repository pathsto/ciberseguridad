"""Arma trabajo/ y revisa lo que escribas ahí. Dice qué mirar, no la respuesta.

  python3 revisar.py preparar NUMERO CARPETA
  python3 revisar.py lugares|reloj|eventos|guardar|todo CARPETA

Trae las respuestas: no lo abras antes de terminar.
"""
import random
import re
import sys
from datetime import datetime, timedelta, timezone
from itertools import combinations
from pathlib import Path

from capturas import ADELANTO

LUGARES = {"equipo": "host", "antes": "before", "despues": "after", "tunel": "tunnel"}
# Qué lugares contestan cada pregunta. probar.sh vuelve a sacar esta tabla de las capturas.
CONTESTAN = {1: {"antes", "despues"}, 2: {"tunel"}, 3: {"antes"}, 4: {"equipo"}, 5: {"antes", "despues"}, 6: {"tunel"}}
FALTAN = {7, 9, 12}  # números de «equipo» que no están en «antes»
# Lo que pide cada pregunta que contesta el par: qué registro alcanza y cuántos días.
PIDE = {1: ("cabeceras", 7), 2: ("flujos", 180), 3: ("flujos", 180), 5: ("flujos", 30), 6: ("flujos", 180)}
TIPOS = ["flujos", "cabeceras", "contenido"]  # de menos a más detalle
POR_DIA = {("antes", "flujos"): 0.02, ("antes", "cabeceras"): 1.5, ("antes", "contenido"): 25,
           ("tunel", "flujos"): 0.03, ("tunel", "cabeceras"): 1.6, ("tunel", "contenido"): 25}  # GB
DISCO = 30
LETRAS = "abcdef"

RESPUESTAS = """\
# Parte 3. Al lado de cada pregunta, los lugares que la contestan: equipo, antes, despues, tunel.
# Si no la contesta ninguno, escribí: nadie. Por ejemplo: 8 equipo tunel
1
2
3
4
5
6
# Los dos lugares que elegís y las preguntas que ese par deja sin contestar
par
quedan

# Parte 4. Cuántos segundos hay que sumarle (+) o restarle (-) a la hora de «equipo». Por ejemplo: corregir +20.5
corregir
# Los números de paquete de «equipo» que no están en «antes». Por ejemplo: faltan 2 3
faltan

# Parte 4, los eventos de eventos.txt: la hora de cada uno en UTC. Por ejemplo: g 09:15:02
a
b
c
d
e
f
# Las seis letras, del primero al último
orden
"""
GUARDAR = """\
# Parte 5. Un renglón por registro. Por ejemplo, en otra red:
# guarda pasillo flujos 15 para 8,9 lee recepcion
"""


# --- La ronda de eventos


def armar(numero):
    """Seis eventos: letra -> (micros en UTC, fuente, cómo lo escribió). Sale siempre igual para el mismo número."""
    azar = random.Random(numero)
    local = timezone(timedelta(hours=-3))
    while True:
        corre = azar.choice((-1, 1)) * azar.randrange(40, 400)
        inicio = datetime(2026, 11, 19, tzinfo=timezone.utc) + timedelta(seconds=azar.randrange(86_400))
        fuentes = ["r1", "r1", "despacho", "despacho", "romaneo", "balanza"]
        azar.shuffle(fuentes)
        momento, eventos = inicio, []
        for fuente in fuentes:
            momento += timedelta(seconds=azar.randrange(12, 75))
            if fuente == "r1":
                escrito, que = f"{momento:%Y-%m-%dT%H:%M:%SZ}", azar.choice(("10.7.1.30 > 192.0.2.80:443 SYN", "198.51.100.150 > 203.0.113.9:22 SYN"))
            elif fuente == "despacho":
                escrito, que = f"{momento + timedelta(seconds=corre):%Y-%m-%dT%H:%M:%SZ}", azar.choice(
                    ("10.7.1.20 > 10.7.1.11:6100 udp", "10.7.1.11 > 10.7.50.10:8443 FIN"))
            elif fuente == "romaneo":
                escrito, que = f"{momento.astimezone(local):%Y-%m-%dT%H:%M:%S}-03:00", "10.7.9.2 > 10.7.50.10:8443 POST /romaneos"
            else:
                escrito, que = f"{momento.astimezone(local):%Y-%m-%d %H:%M:%S}", "pesada 412"
            eventos.append((momento, fuente, escrito, que))
        mezcla = eventos[:]
        azar.shuffle(mezcla)
        # Que ordenar por la hora escrita, sin corregir nada, no alcance.
        ingenuo = sorted(mezcla, key=lambda e: re.search(r"\d\d:\d\d:\d\d", e[2])[0])
        sin_reloj = sorted(mezcla, key=lambda e: e[0] + timedelta(seconds=corre if e[1] == "despacho" else 0))
        if ingenuo != eventos and sin_reloj != eventos and mezcla != eventos:
            return inicio, corre, dict(zip(LETRAS, mezcla))


def preparar(numero, carpeta):
    inicio, corre, eventos = armar(numero)
    carpeta.mkdir(parents=True, exist_ok=True)
    (carpeta / "numero.txt").write_text(f"{numero}\n", encoding="utf-8")
    (carpeta / "respuestas.txt").write_text(RESPUESTAS, encoding="utf-8")
    (carpeta / "guardar.txt").write_text(GUARDAR, encoding="utf-8")
    renglones = [f"# Ronda {numero}. Eventos inventados de otro día. El mismo SYN, anotado por dos sensores:",
                 f"r1        {inicio:%Y-%m-%dT%H:%M:%SZ}",
                 f"despacho  {inicio + timedelta(seconds=corre):%Y-%m-%dT%H:%M:%SZ}",
                 "# Los seis eventos, desordenados: letra, quién lo anotó, la hora como la escribió y qué vio"]
    renglones += [f"{letra}  {fuente:<9} {escrito:<26} {que}" for letra, (_, fuente, escrito, que) in eventos.items()]
    (carpeta / "eventos.txt").write_text("\n".join(renglones) + "\n", encoding="utf-8")
    print(f"Ronda {numero} lista en {carpeta}/")


# --- Leer lo que escribió la persona


def leer_respuestas(carpeta):
    dadas = {}
    for linea in (carpeta / "respuestas.txt").read_text(encoding="utf-8-sig").splitlines():
        m = re.match(r"\s*([^\s:=]+)[\s:=]*(.*)", linea.split("#")[0].lower())
        if m and m[2].strip():
            clave = {"pair": "par", "left": "quedan", "fix": "corregir", "missing": "faltan", "order": "orden"}.get(m[1], m[1])
            if clave in dadas:
                sys.exit(f"«{clave}» está dos veces en respuestas.txt. Dejá una sola.")
            dadas[clave] = m[2].strip()
    return dadas


def leer_lugares(texto):
    """Devuelve el conjunto de lugares, o None si hay una palabra que no es un lugar."""
    ingles = {en: es for es, en in LUGARES.items()}
    texto = texto.replace("ú", "u").replace("é", "e")
    palabras = [p for p in re.split(r"[\s,;+]+", texto) if p not in ("", "y", "and")]
    lugares = {ingles.get(p, p) for p in palabras}
    if lugares and lugares <= {"nadie", "ninguno", "nobody", "none"}:
        return set()
    return lugares if lugares <= set(LUGARES) else None


def leer_numeros(texto):
    if re.fullmatch(r"\W*(ninguna|ninguno|none|nada)\W*", texto):
        return set()
    return {int(n) for n in re.findall(r"\d+", texto)}


# --- Revisar


def cubre(par):
    return {n for n, lugares in CONTESTAN.items() if lugares & set(par)}


def revisar_lugares(carpeta):
    dadas, mal = leer_respuestas(carpeta), []
    for n, bien in CONTESTAN.items():
        lugares = leer_lugares(dadas[str(n)]) if str(n) in dadas else None
        if str(n) not in dadas:
            mal.append(f"Pregunta {n}: falta.")
        elif lugares is None:
            mal.append(f"Pregunta {n}: no entiendo «{dadas[str(n)]}». Van equipo, antes, despues o tunel, o la palabra nadie.")
        else:
            if lugares - bien:
                mal.append(f"Pregunta {n}: sobra algún lugar. ¿Pasan por ahí todos los paquetes que hacen falta, "
                           "y se lee el dato que pide la pregunta?")
            if bien - lugares:
                mal.append(f"Pregunta {n}: falta algún lugar. Buscá en las otras capturas un paquete que la conteste.")
    mejor = max(combinations(LUGARES, 2), key=lambda par: len(cubre(par)))
    par = leer_lugares(dadas.get("par", ""))
    if not par or len(par) != 2:
        mal.append("Par: van dos lugares.")
    elif par != set(mejor):
        mal.append(f"Par: ese contesta {len(cubre(par))} de las seis, contando las que ve cualquiera de los dos. Hay otro que contesta más.")
    elif "quedan" not in dadas or leer_numeros(dadas["quedan"]) != set(CONTESTAN) - cubre(par):
        mal.append("Quedan: van los números de las preguntas que no contesta ninguno de los dos.")
    print(*mal, "Lugares: todavía no coincide." if mal else "Lugares: todo coincide.", sep="\n")
    return not mal


def revisar_reloj(carpeta):
    dadas, mal = leer_respuestas(carpeta), []
    m = re.fullmatch(r"([+\-−–])\s*(\d+(?:[.,]\d+)?)\s*(?:s|seg|segundos|seconds|sec)?\.?", dadas.get("corregir", ""))
    if not m:
        mal.append("Corregir: van el signo y los segundos, por ejemplo: corregir +20.5")
    else:
        valor = float(m[2].replace(",", ".")) * (1 if m[1] == "+" else -1)
        if abs(valor - ADELANTO) <= 0.5:
            mal.append("Corregir: el número está bien y el signo no. Aplicalo a un paquete de «equipo» y compará con «antes».")
        elif abs(valor + ADELANTO) > 0.5:
            mal.append("Corregir: buscá un mismo paquete en «equipo» y en «antes» y restá las dos horas, en segundos.")
    if "faltan" not in dadas:
        mal.append("Faltan: no escribiste ningún número.")
    else:
        faltan = leer_numeros(dadas["faltan"])
        if {1, 16, 17} & faltan:
            mal.append("Faltan: alguno de esos no se perdió. No pasa por «antes», que está en el router.")
        elif faltan != FALTAN:
            mal.append(f"Faltan: escribiste {len(faltan)}. Compará con el contador de «antes» y uní cada paquete por sentido, tamaño y hora corregida.")
    print(*mal, "Reloj y pérdidas: todavía no coincide." if mal else "Reloj y pérdidas: todo coincide.", sep="\n")
    return not mal


def revisar_eventos(carpeta):
    dadas, mal = leer_respuestas(carpeta), []
    _, _, eventos = armar(int((carpeta / "numero.txt").read_text(encoding="utf-8")))
    pista = {"r1": "la Z quiere decir que ya está en UTC, y ese reloj está bien",
             "despacho": "está en UTC, pero falta corregir el reloj con el SYN que vieron los dos sensores",
             "romaneo": "-03:00 quiere decir que esa hora está tres horas detrás de UTC",
             "balanza": "no dice la zona: buscala en la consigna"}
    for letra, (momento, fuente, _, _) in eventos.items():
        m = re.fullmatch(r"(?:\d{4}-\d\d-\d\d[t ]\s*)?(\d{1,2}):(\d\d):(\d\d)(?:[.,]\d+)?\s*(?:z|utc)?", dadas.get(letra, ""))
        if not m:
            mal.append(f"Evento {letra}: falta la hora, o no la entiendo. Va como 09:15:02.")
            continue
        dada = (int(m[1]) * 60 + int(m[2])) * 60 + int(m[3])
        buena = (momento.hour * 60 + momento.minute) * 60 + momento.second
        if min((dada - buena) % 86_400, (buena - dada) % 86_400) > 1:
            mal.append(f"Evento {letra}: revisá la hora. Lo anotó {fuente}: {pista[fuente]}.")
    orden = re.sub(r"[^a-z]", "", dadas.get("orden", ""))
    if orden != "".join(sorted(eventos, key=lambda letra: eventos[letra][0])):
        mal.append("Orden: van las seis letras, de la hora más temprana a la más tardía, ya corregidas. Fijate si en el medio cambia el día.")
    print(*mal, "Eventos: todavía no coincide." if mal else "Eventos: todo coincide.", sep="\n")
    return not mal


def revisar_guardar(carpeta):
    mal, cubiertas, espacio, leidos = [], set(), 0.0, 0
    ingles = {**{en: es for es, en in LUGARES.items()}, "flows": "flujos", "headers": "cabeceras", "content": "contenido", "contents": "contenido"}
    for linea in (carpeta / "guardar.txt").read_text(encoding="utf-8-sig").splitlines():
        linea = linea.split("#")[0].strip().lower().replace("ú", "u")
        if not linea:
            continue
        leidos += 1
        m = re.fullmatch(r"(?:guarda|keep)\s+(\w+)\s+(\w+)\s+(\d+)(?:\s*(?:dias|días|days))?\s+(?:para|for)\s+((?:[\d,\s]|y|and)+?)\s+(?:lee|read by|reads)\s+(\S.*)", linea)
        if not m:
            mal.append(f"Renglón {leidos}: no lo entiendo. Va así: guarda LUGAR REGISTRO DÍAS para PREGUNTAS lee QUIÉN")
            continue
        lugar, tipo, dias = ingles.get(m[1], m[1]), ingles.get(m[2], m[2]), int(m[3])
        preguntas = {int(n) for n in re.findall(r"\d+", m[4])}
        if (lugar, tipo) not in POR_DIA:
            mal.append(f"Renglón {leidos}: el lugar tiene que ser uno de los dos elegidos, y el registro, flujos, cabeceras o contenido.")
            continue
        espacio += POR_DIA[lugar, tipo] * dias
        ajenas = {n for n in preguntas if n not in PIDE or lugar not in CONTESTAN[n]}
        if ajenas or not preguntas:
            mal.append(f"Renglón {leidos}: desde ese lugar no se contesta la pregunta {', '.join(map(str, sorted(ajenas)))}.")
            continue
        if tipo == "contenido":
            mal.append(f"Renglón {leidos}: ninguna de esas preguntas necesita el contenido.")
            continue
        if not any(TIPOS.index(PIDE[n][0]) == TIPOS.index(tipo) for n in preguntas):
            mal.append(f"Renglón {leidos}: " + ("ese registro no alcanza. ¿Qué dato que pide la pregunta no está en un flujo?" if tipo == "flujos"
                                                else "alcanza con flujos para lo que nombra ese renglón."))
            continue
        if tipo == "flujos" and any(PIDE[n][0] == "cabeceras" for n in preguntas):
            mal.append(f"Renglón {leidos}: los flujos no alcanzan para una de esas preguntas. ¿Qué dato que pide no está en un flujo?")
        # Un renglón se guarda por las preguntas que necesitan justo ese registro.
        tope = max(PIDE[n][1] for n in preguntas if PIDE[n][0] == tipo)
        if dias > tope:
            mal.append(f"Renglón {leidos}: son más días que los que pide la pregunta más larga que justifica ese registro.")
        if re.fullmatch(r"(todos|todas|todo el mundo|cualquiera|everyone|everybody|anyone|all)\b.*", m[5]):
            mal.append(f"Renglón {leidos}: decí qué puesto lo lee, no «{m[5]}».")
        cubiertas |= {n for n in preguntas if dias >= PIDE[n][1] and TIPOS.index(tipo) >= TIPOS.index(PIDE[n][0])}
    faltan = sorted(set(PIDE) - cubiertas)
    if faltan:
        mal.append(f"Sin cubrir todos los días que pide: pregunta {', '.join(map(str, faltan))}.")
    if leidos:
        print(f"Ocupa {espacio:.1f} GB de los {DISCO} del disco.")
    if espacio > DISCO:
        mal.append("No entra en el disco.")
    print(*mal, "Guardar: todavía no coincide." if mal else "Guardar: cumple las reglas del caso.", sep="\n")
    return not mal


if __name__ == "__main__":
    que, carpeta = sys.argv[1], Path(sys.argv[-1])
    if que == "preparar":
        preparar(int(sys.argv[2]), carpeta)
    else:
        partes = {"lugares": revisar_lugares, "reloj": revisar_reloj, "eventos": revisar_eventos, "guardar": revisar_guardar}
        elegidas = partes.values() if que == "todo" else [partes[que]]
        try:
            resultados = [revisar(carpeta) for revisar in elegidas]
        except (OSError, UnicodeDecodeError, ValueError) as error:
            sys.exit(f"No puedo leer lo que hay en {carpeta}/: {error}")
        sys.exit(0 if all(resultados) else 1)
