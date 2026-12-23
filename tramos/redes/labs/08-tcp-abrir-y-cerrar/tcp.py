#!/usr/bin/env python3
"""Sigue una conexión TCP en papel: calcula, no observa.

No abre conexiones ni mira la red de tu computadora.

  python3 tcp.py numeros casos/clase.txt
  python3 tcp.py conectar redes/completa.txt estudio fonoteca 20008
  python3 tcp.py preparar      arma una ronda al azar en trabajo/
  python3 tcp.py comprobar     revisa trabajo/respuestas.txt
"""
import ipaddress
import random
import re
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parent
TRABAJO = LAB / "trabajo"
TOPE = 2**32  # los números de secuencia tienen 32 bits y dan la vuelta


def lineas(archivo):
    try:
        texto = Path(archivo).read_text("utf-8")
    except OSError as error:
        sys.exit(f"No puedo leer {archivo}: {error.strerror}")
    for n, linea in enumerate(texto.splitlines(), 1):
        partes = linea.split("#")[0].split()
        if partes:
            yield n, partes


# --- Los números de una conexión


def leer_caso(archivo):
    """Devuelve los números iniciales, en orden cliente y servidor, y los pasos."""
    inicial, pasos = {}, []
    for n, partes in lineas(archivo):
        try:
            if partes[0] == "inicial":
                inicial[partes[1]] = int(partes[2]) % TOPE
            elif partes[1] == "manda":
                pasos.append((partes[0], int(partes[2])))
            elif partes[1] == "cierra":
                pasos.append((partes[0], None))
            else:
                raise ValueError
        except (IndexError, ValueError):
            sys.exit(f"{archivo}, línea {n}: no entiendo «{' '.join(partes)}»")
    if len(inicial) != 2:
        sys.exit(f"{archivo}: hacen falta dos líneas «inicial», primero la del cliente")
    ajenos = {quien for quien, _ in pasos} - set(inicial)
    if ajenos:
        sys.exit(f"{archivo}: {', '.join(sorted(ajenos))} no tiene línea «inicial»")
    return inicial, pasos


def seguir(inicial, pasos):
    """Aplica la regla: cada byte ocupa un número; SYN y FIN, uno cada uno."""
    cliente, servidor = inicial
    otro = {cliente: servidor, servidor: cliente}
    proximo = dict(inicial)
    estado = {cliente: "SYN-SENT", servidor: "LISTEN"}
    segmentos = []

    def mandar(quien, tipo, datos=0, acuse=True):
        segmentos.append({
            "de": quien, "a": otro[quien], "tipo": tipo, "datos": datos,
            "seq": proximo[quien], "ack": proximo[otro[quien]] if acuse else None})
        proximo[quien] = (proximo[quien] + datos + ("SYN" in tipo) + ("FIN" in tipo)) % TOPE

    def anotar():
        segmentos[-1]["estados"] = dict(estado)

    mandar(cliente, "SYN", acuse=False)
    estado[servidor] = "SYN-RECV"
    anotar()
    mandar(servidor, "SYN+ACK")
    estado[cliente] = "ESTAB"
    anotar()
    mandar(cliente, "ACK")
    estado[servidor] = "ESTAB"
    anotar()

    cerrados = []
    for quien, datos in pasos:
        if quien in cerrados:
            sys.exit(f"{quien} ya cerró su lado: no puede mandar más")
        if datos is not None:
            mandar(quien, "datos", datos)
            anotar()
            mandar(otro[quien], "ACK")
            anotar()
            continue
        cerrados.append(quien)
        mandar(quien, "FIN+ACK")
        if len(cerrados) == 1:
            estado[quien], estado[otro[quien]] = "FIN-WAIT-1", "CLOSE-WAIT"
            anotar()
            mandar(otro[quien], "ACK")
            estado[quien] = "FIN-WAIT-2"
            anotar()
        else:
            estado[quien], estado[otro[quien]] = "LAST-ACK", "TIME-WAIT"
            anotar()
            mandar(otro[quien], "ACK")
            estado[quien] = "(nada)"
            anotar()
    return segmentos


def tabla(segmentos, nombres, tapados=()):
    ancho = max(map(len, nombres))
    salida = [f" n  {'de':<{ancho}}  {'a':<{ancho}}  tipo     seq    ack    datos"]
    for n, s in enumerate(segmentos, 1):
        seq, ack = s["seq"], "-" if s["ack"] is None else s["ack"]
        if tapados and n > 1:  # quedan a la vista solo los dos números iniciales
            seq = "?" if (n, "seq") in tapados else seq if n == 2 else "·"
            ack = "?" if (n, "ack") in tapados else "·"
        salida.append(f"{n:>2}  {s['de']:<{ancho}}  {s['a']:<{ancho}}  {s['tipo']:<7}  "
                      f"{seq!s:<5}  {ack!s:<5}  {s['datos']}")
    return "\n".join(salida)


def numeros(archivo):
    inicial, pasos = leer_caso(archivo)
    segmentos = seguir(inicial, pasos)
    print(tabla(segmentos, inicial))
    print("\nEstado de cada extremo cuando el segmento ya llegó:")
    ancho = max(map(len, inicial))
    print(" n  " + "  ".join(f"{x:<{max(ancho, 10)}}" for x in inicial).rstrip())
    for n, s in enumerate(segmentos, 1):
        print(f"{n:>2}  " + "  ".join(f"{s['estados'][x]:<{max(ancho, 10)}}" for x in inicial).rstrip())
    print("\nCalculado por un programa: no es una captura.")


# --- ¿Llega el SYN? ¿Y la contestación?


def leer_red(archivo):
    equipos, actual = {}, None
    for n, partes in lineas(archivo):
        try:
            if partes[0] in ("equipo", "router"):
                actual = equipos[partes[1]] = {"reenvia": partes[0] == "router", "interfaces": [],
                                               "rutas": [], "escucha": []}
            elif partes[0] == "interfaz":
                actual["interfaces"].append(ipaddress.ip_interface(partes[1]))
            elif partes[0] == "ruta" and partes[2] == "via":
                actual["rutas"].append((ipaddress.ip_network(partes[1]), ipaddress.ip_address(partes[3])))
            elif partes[0] == "escucha":
                actual["escucha"].append(int(partes[1]))
            else:
                raise ValueError("no entiendo la línea")
        except (IndexError, TypeError, ValueError) as error:
            sys.exit(f"{archivo}, línea {n}: «{' '.join(partes)}»: {error}")
    for nombre, equipo in equipos.items():
        if not equipo["interfaces"]:
            sys.exit(f"{archivo}: a {nombre} le falta una línea «interfaz»")
    return equipos


def elegir(equipo, destino):
    """La fila del prefijo más largo: (siguiente salto, interfaz de salida) o None."""
    filas = [(i.network, None) for i in equipo["interfaces"]] + equipo["rutas"]
    filas = [f for f in filas if destino in f[0]]
    if not filas:
        return None
    red, via = max(filas, key=lambda f: f[0].prefixlen)
    salto = via or destino
    for interfaz in equipo["interfaces"]:
        if salto in interfaz.network:
            return salto, interfaz
    return None


def viajar(equipos, desde, destino):
    """Recorre equipo por equipo. Devuelve (camino, llegó, dónde y por qué se cortó)."""
    camino = [desde]
    while len(camino) <= 16:
        actual = equipos[camino[-1]]
        if any(destino == i.ip for i in actual["interfaces"]):
            return camino, True, ""
        if len(camino) > 1 and not actual["reenvia"]:
            return camino, False, f"{camino[-1]} no reenvía"
        fila = elegir(actual, destino)
        if fila is None:
            return camino, False, f"{camino[-1]} no tiene una ruta que sirva hacia {destino}"
        siguiente = [n for n, e in equipos.items() if any(fila[0] == i.ip for i in e["interfaces"])]
        if not siguiente:
            return camino, False, f"nadie tiene la dirección {fila[0]}"
        camino.append(siguiente[0])
    return camino, False, "da vueltas en un bucle"


def conectar(archivo, cliente, servidor, puerto):
    equipos = leer_red(archivo)
    for nombre in (cliente, servidor):
        if nombre not in equipos:
            sys.exit(f"{nombre} no está en {archivo}: hay {', '.join(equipos)}")
    if not puerto.isdigit():
        sys.exit(f"El puerto es un número, no «{puerto}»")
    abierto = int(puerto) in equipos[servidor]["escucha"]
    destino = equipos[servidor]["interfaces"][0].ip
    en_servidor = "LISTEN" if abierto else "nada en ese puerto"

    def linea(tipo, camino, llega, motivo):
        print(f"{tipo:<8} {' -> '.join(camino)}: {'llega' if llega else 'se corta, ' + motivo}")

    def final(programa, ss_cliente, ss_servidor):
        print(f"\nEl programa de {cliente} ve: {programa}")
        print(f"ss en {cliente}: {ss_cliente}")
        print(f"ss en {servidor}: {ss_servidor}")
        print("\nCalculado por un programa: no es una captura ni una salida de ss.")

    fila = elegir(equipos[cliente], destino)
    if fila is None:
        print(f"{'SYN':<8} no sale: {cliente} no tiene una ruta que sirva hacia {destino}")
        return final("un error de red, enseguida", "nada", en_servidor)
    camino, llega, motivo = viajar(equipos, cliente, destino)
    linea("SYN", camino, llega, motivo)
    espera = "silencio hasta el timeout, o un error de ruta si le llega un aviso"
    if not llega:
        return final(espera, "SYN-SENT mientras espera", en_servidor)

    origen = fila[1].ip
    vuelta, vuelve, motivo = viajar(equipos, servidor, origen)
    linea("SYN+ACK" if abierto else "RST", vuelta, vuelve, motivo)
    if not vuelve:
        if abierto and len(vuelta) > 1:
            en_servidor = "LISTEN y SYN-RECV; este último puede irse si le llega un aviso de que no hay ruta"
        elif abierto:
            en_servidor = "LISTEN y nada más: sin ruta para contestar, Linux no guarda el intento"
        return final("silencio hasta el timeout", "SYN-SENT mientras espera", en_servidor)
    if not abierto:
        return final("conexión rechazada, enseguida", "nada", en_servidor)
    linea("ACK", *viajar(equipos, cliente, destino))
    final("conexión aceptada", "ESTAB", "LISTEN y ESTAB")


# --- La ronda


def armar_ronda(azar):
    cliente, servidor = "estudio", "fonoteca"
    inicial = {cliente: azar.randrange(1100, 9000), servidor: azar.randrange(11000, 90000)}
    pedido, respuesta, resto = azar.randrange(12, 60), azar.randrange(70, 400), azar.randrange(5, 60)
    pasos = [(cliente, pedido), (servidor, respuesta)]
    primero, segundo = azar.choice([(cliente, servidor), (servidor, cliente)])
    pasos.append((primero, None))
    if azar.random() < 0.5:
        pasos.append((segundo, resto))  # todavía puede mandar: el otro cerró solo su lado
    pasos.append((segundo, None))
    return inicial, pasos


def escribir_caso(inicial, pasos):
    texto = [f"inicial {quien} {n}" for quien, n in inicial.items()]
    texto += [f"{quien} cierra" if datos is None else f"{quien} manda {datos}" for quien, datos in pasos]
    return "\n".join(texto) + "\n"


def tapar(segmentos):
    """Qué casillas se preguntan: los acuses de la apertura, los datos y todo el cierre."""
    fin = next(n for n, s in enumerate(segmentos, 1) if s["tipo"] == "FIN+ACK")
    return [(2, "ack"), (3, "seq"), (3, "ack"), (5, "ack"), (6, "seq"), (7, "ack"), (fin, "seq"),
            (fin + 1, "ack"), (len(segmentos), "seq"), (len(segmentos), "ack")]


def preparar():
    if TRABAJO.exists():
        sys.exit("Ya hay una ronda en trabajo/. Para empezar otra, cambiale el nombre a esa carpeta.")
    inicial, pasos = armar_ronda(random.SystemRandom())
    segmentos = seguir(inicial, pasos)
    tapados = tapar(segmentos)
    TRABAJO.mkdir()
    (TRABAJO / "caso.txt").write_text(
        "# Lo que pasó, en orden. No lo cambies: de acá sale la corrección.\n"
        + escribir_caso(inicial, pasos), "utf-8")
    (TRABAJO / "ronda.txt").write_text(
        "Completá cada «?» en respuestas.txt. Un «·» es un número tapado que no se pregunta.\n\n" + tabla(segmentos, inicial, tapados) + "\n", "utf-8")
    (TRABAJO / "respuestas.txt").write_text(
        "# El número de segmento, el campo y tu respuesta después del signo igual.\n"
        + "".join(f"{n}.{campo} =\n" for n, campo in tapados)
        + "# ¿Qué extremo queda en TIME-WAIT? Escribí su nombre.\ntime-wait =\n", "utf-8")
    print("Listo: leé trabajo/ronda.txt y completá trabajo/respuestas.txt.")


def comprobar():
    if not (TRABAJO / "caso.txt").is_file():
        sys.exit("No hay una ronda: corré primero «bash preparar.sh».")
    inicial, pasos = leer_caso(TRABAJO / "caso.txt")
    segmentos = seguir(inicial, pasos)
    bien = {f"{n}.{campo}": segmentos[n - 1][campo] for n, campo in tapar(segmentos)}
    bien["time-wait"] = next(q for q, datos in pasos if datos is None)
    dadas = {}
    for linea in (TRABAJO / "respuestas.txt").read_text("utf-8").splitlines():
        if "=" in linea and not linea.lstrip().startswith("#"):
            clave, valor = linea.split("=", 1)
            dadas[clave.strip().lower()] = valor.strip().lower()
    fallas = 0
    for clave, valor in bien.items():
        dada = dadas.get(clave, "")
        if isinstance(valor, int):
            dada = re.sub(r"[ ._,']", "", dada)  # 1.024 y 1 024 valen
        ok = dada == str(valor)
        fallas += not ok
        print(f"{clave}: {'bien' if ok else 'sin contestar' if not dada else 'revisala'}")
    if fallas:
        sys.exit(f"Quedan {fallas} por revisar. Contá de nuevo qué ocupa un número en cada segmento.")
    print("Todo bien. Esto no comprueba tu explicación.")


ORDENES = {"numeros": (numeros, 1), "conectar": (conectar, 4), "preparar": (preparar, 0), "comprobar": (comprobar, 0)}

if __name__ == "__main__":
    orden, args = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    if orden not in ORDENES or len(args) != ORDENES[orden][1]:
        sys.exit(__doc__.strip())
    ORDENES[orden][0](*args)
