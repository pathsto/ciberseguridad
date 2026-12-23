"""Arma una red nueva y compara un inventario con los archivos de una red.

Uso: python3 red.py armar [número]        crea trabajo/, con la plantilla de la clase y una red sorteada
     python3 red.py revisar clase|ronda   compara lo que escribiste con los archivos
"""
import ipaddress
import random
import re
import secrets
import sys
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
REDES = {"clase": AQUI / "red", "ronda": TRABAJO / "ronda"}
NADIE = {"nadie", "ninguna", "nobody", "none"}


class NoSeLee(Exception):
    pass


# ---- Leer los archivos de una red ----

def renglones(archivo):
    try:
        texto = archivo.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as error:
        raise NoSeLee(f"No pude leer {archivo.name}: {error}") from None
    for numero, renglon in enumerate(texto.splitlines(), 1):
        if renglon.strip() and not renglon.lstrip().startswith("#"):
            yield numero, renglon.strip()


def campos(renglon):
    return [parte.strip() for parte in renglon.split("|")]


def simple(texto):
    """En minúsculas, sin acentos ni comillas de más: «Hugo», «hugo» y «`Hugo`» son lo mismo."""
    texto = unicodedata.normalize("NFD", texto.strip().strip("`«»\"'").lower())
    return "".join(letra for letra in texto if not unicodedata.combining(letra))


def solo_local(direccion):
    direccion = direccion.split("%")[0].strip("[]")
    return direccion != "*" and ipaddress.ip_address(direccion).is_loopback


def leer_red(carpeta):
    """Todo sale de los archivos: acá no hay ninguna respuesta anotada."""
    plano = {}
    for _, renglon in renglones(carpeta / "plano.txt"):
        nombre, direccion, mac, duenio, _ = campos(renglon)
        plano[nombre] = {"direccion": direccion, "mac": mac, "duenio": duenio}

    servicios = {}
    for archivo in sorted((carpeta / "ss").glob("*.txt")):
        for _, renglon in renglones(archivo):
            partes = renglon.split()
            if partes[0] not in ("tcp", "udp"):
                continue
            direccion, puerto = partes[4].rsplit(":", 1)
            clave = (archivo.stem, partes[0], int(puerto))
            este = servicios.setdefault(clave, {"programa": partes[6].split('"')[1], "alcance": "local", "tareas": set()})
            # Un servicio puede escuchar en varias direcciones: alcanza con que una dé a la red.
            if not solo_local(direccion):
                este["alcance"] = "red"

    for _, renglon in renglones(carpeta / "tareas.txt"):
        tarea, _, _, equipos, usa = campos(renglon)
        programa, puerto = re.search(r"\((\w+)\)$", usa), re.search(r":(\d+)$", usa)
        for (equipo, _, numero), este in servicios.items():
            if equipo in re.split(r"[\s,]+", equipos) and (
                programa and programa[1] == este["programa"] or puerto and int(puerto[1]) == numero
            ):
                este["tareas"].add(tarea.lower())

    prestamos = {mac: direccion for _, r in renglones(carpeta / "dhcp.leases") for _, mac, direccion, *_ in [r.split()]}
    vecinos = {p[2]: p[0] for _, r in renglones(carpeta / "vecinos.txt") for p in [r.split()] if "lladdr" in p}
    abiertos = {(p[2], int(p[3])) for _, r in renglones(carpeta / "intentos.txt") for p in [r.split()] if p[-1] == "succeeded!"}
    return {"plano": plano, "servicios": servicios, "prestamos": prestamos, "vecinos": vecinos, "abiertos": abiertos}


def hallazgos_de(red):
    conocidas = {datos["mac"] for datos in red["plano"].values()}
    vistos = {**red["prestamos"], **red["vecinos"]}
    ajenos = [
        (direccion, {nombre for nombre, tabla in (("dhcp.leases", red["prestamos"]), ("vecinos.txt", red["vecinos"])) if mac in tabla})
        for mac, direccion in vistos.items() if mac not in conocidas
    ]
    sobran = [
        clave for clave, este in red["servicios"].items()
        if este["alcance"] == "red" and not este["tareas"]
    ]
    mudados = [
        (nombre, vistos[datos["mac"]]) for nombre, datos in red["plano"].items()
        if vistos.get(datos["mac"], datos["direccion"]) != datos["direccion"]
    ]
    return ajenos, sobran, mudados


# ---- Comparar ----

def leer_puerto(texto):
    partes = re.fullmatch(r"(tcp|udp)\s*[/: ]\s*(\d+)|(\d+)\s*[/: ]\s*(tcp|udp)", simple(texto))
    if not partes:
        return None
    return (partes[1] or partes[4], int(partes[2] or partes[3]))


def revisar_inventario(archivo, red):
    fallas, vistos = [], set()
    for numero, renglon in renglones(archivo):
        partes = campos(renglon)
        if len(partes) != 5:
            raise NoSeLee(f"{archivo.name}, renglón {numero}: se esperan cinco campos separados por «|»")
        equipo, puerto, alcance, tareas, duenio = partes
        leido = leer_puerto(puerto)
        if not leido:
            raise NoSeLee(f"{archivo.name}, renglón {numero}: el puerto se escribe como tcp/22 o udp/53")
        clave, nombre = (simple(equipo), *leido), f"{equipo} {leido[0]}/{leido[1]}"
        este = red["servicios"].get(clave)
        if not este:
            fallas.append(f"{nombre}: no está en los archivos de ss/")
            continue
        if clave in vistos:
            fallas.append(f"{nombre}: está dos veces. Un servicio va en un renglón, aunque escuche en varias direcciones")
            continue
        vistos.add(clave)
        alcance = {"network": "red"}.get(simple(alcance), simple(alcance))
        if alcance not in ("local", "red"):
            raise NoSeLee(f"{archivo.name}, renglón {numero}: el alcance es «local» o «red»")
        if alcance != este["alcance"]:
            fallas.append(f"{nombre}: el alcance no coincide con ss/{clave[0]}.txt")
        anotadas = set(re.findall(r"t\d+", simple(tareas)))
        if not anotadas and simple(tareas) not in NADIE:
            raise NoSeLee(f"{archivo.name}, renglón {numero}: las tareas se escriben como T1 T2, o «nadie»")
        if anotadas != este["tareas"]:
            fallas.append(f"{nombre}: las tareas no coinciden con tareas.txt")
        if simple(duenio) != simple(red["plano"][clave[0]]["duenio"]):
            fallas.append(f"{nombre}: el dueño no es el que dice plano.txt")
    for equipo in red["plano"]:
        faltan = sum(1 for clave in red["servicios"] if clave[0] == equipo and clave not in vistos)
        if faltan:
            fallas.append(f"{equipo}: servicios de ss/{equipo}.txt sin anotar: {faltan}")
    return fallas


def archivo_citado(texto):
    """Acepta «archivos», «archivos.txt» y «ss/archivos.txt»."""
    return re.sub(r"\.(txt|leases)$", "", simple(texto).replace("\\", "/").split("/")[-1])


def revisar_hallazgos(archivo, red):
    ajenos, sobran, mudados = hallazgos_de(red)
    fallas, leidos = [], {}
    for numero, renglon in renglones(archivo):
        nombre, *resto = campos(renglon)
        leidos[simple(nombre)] = [r for r in resto if r]

    def pedir(nombre, cuantos):
        datos = leidos.get(simple(nombre))
        if datos is None:
            raise NoSeLee(f"{archivo.name}: falta el renglón «{nombre}»")
        if len(datos) != cuantos or "?" in datos:
            fallas.append(f"{nombre}: falta completarlo, con {cuantos} datos")
            return None
        return datos

    datos = pedir("equipo sin plano", 3)
    if datos:
        direccion, fuentes = ajenos[0]
        if datos[0].strip("`") != direccion:
            fallas.append("equipo sin plano: esa dirección no es la de un equipo que falte en el plano. Compará también la MAC")
        elif {archivo_citado(d) for d in datos[1:]} != {archivo_citado(f) for f in fuentes}:
            fallas.append("equipo sin plano: la dirección coincide; revisá en qué dos archivos aparece")

    datos = pedir("servicio sin uso", 4)
    if datos:
        equipo, protocolo, puerto = sobran[0]
        if (simple(datos[0]), leer_puerto(datos[1])) != (equipo, (protocolo, puerto)):
            fallas.append("servicio sin uso: ese no es un servicio expuesto que ninguna tarea use")
        elif {archivo_citado(d) for d in datos[2:]} != {equipo, "intentos"}:
            fallas.append("servicio sin uso: el servicio coincide; revisá en qué dos archivos se lo ve funcionando")

    datos = pedir("cambió de dirección", 2)
    if datos and (simple(datos[0]), datos[1].strip("`")) != mudados[0]:
        fallas.append("cambió de dirección: no coincide con lo que muestran las MAC")
    return fallas


def revisar(cual):
    carpeta = REDES[cual]
    if not TRABAJO.is_dir() or not carpeta.is_dir():
        raise NoSeLee("Falta la carpeta trabajo. Corré primero: bash preparar.sh")
    red = leer_red(carpeta)
    destino = TRABAJO if cual == "clase" else carpeta
    total = 0
    for nombre, comparar in (("inventario.txt", revisar_inventario), ("hallazgos.txt", revisar_hallazgos)):
        fallas = comparar(destino / nombre, red)
        total += len(fallas)
        for falla in fallas:
            print("MAL  ", falla)
        if not fallas:
            print("bien ", nombre)
    if total:
        print("Para revisar:", total)
        return 1
    print("Todo coincide con los archivos.")
    return 0


# ---- Armar una red nueva ----

HALLAZGOS = """# Completá los signos de pregunta.
# equipo sin plano | su dirección | un archivo donde aparece | el otro
# servicio sin uso | equipo | puerto, como tcp/22 | un archivo donde se lo ve funcionando | el otro
# cambió de dirección | equipo | la dirección que tiene ahora
equipo sin plano | ? | ? | ?
servicio sin uso | ? | ? | ? | ?
cambió de dirección | ? | ?
"""
INVENTARIO = "# equipo | puerto | alcance (local o red) | tareas (T1 T2, o nadie) | dueño\n"
# programa, puerto, para qué lo usa alguien
CATALOGO = [
    ("nginx", 80, "la cartelera de turnos"), ("vsftpd", 21, "las fotos de los tanques"),
    ("smbd", 445, "las carpetas compartidas"), ("mosquitto", 1883, "las lecturas de los termómetros"),
    ("rsync", 873, "la copia de las planillas"), ("grafana", 3000, "los gráficos de temperatura"),
]
LOCALES = [("postgres", 5432, "la base de datos"), ("redis", 6379, "la memoria del panel"), ("cupsd", 631, "la cola de impresión")]


def listado(equipo, minuto, filas):
    texto = [f"# En {equipo}, 4 de diciembre de 2026, 10:{minuto:02d}: sudo ss -ltunp",
             "Netid State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess"]
    procesos = {programa: pid for pid, programa in enumerate(dict.fromkeys(f[2] for f in filas), 700)}
    for direccion, puerto, programa in filas:
        par = "[::]" if direccion.startswith("[") else "*" if direccion == "*" else "0.0.0.0"
        texto.append(f'tcp   LISTEN 0      128    {direccion:>13}:{puerto:<4} {par:>12}:*    users:(("{programa}",pid={procesos[programa]},fd={6 if direccion == "[::]" else 5}))')
    return "\n".join(texto) + "\n"


def armar_red(carpeta, azar):
    tercero = azar.randrange(70, 90)
    ip = lambda ultimo: f"192.168.{tercero}.{ultimo}"
    mac = lambda ultimo: f"02:00:00:{tercero}:00:{ultimo:02x}"
    duenios = azar.sample(["Irma", "Hugo", "Celia"], 3)
    numeros = azar.sample(range(10, 90), 7)
    equipos = dict(zip(["incubadora", "deposito", "termo-1", "termo-2"], numeros))
    plano = [(nombre, ip(n), mac(n), duenios[i % 3]) for i, (nombre, n) in enumerate(equipos.items())]

    en_red, locales = azar.sample(CATALOGO, 4), azar.sample(LOCALES, 2)
    sobra, *usados = en_red
    lento = azar.choice(usados)  # está en uso y desde la otra subred no contesta: lo frena el router
    puestos = [en_red[:2], en_red[2:]]
    azar.shuffle(puestos)
    tareas, intentos, listados = [], [], {}
    for minuto, equipo in enumerate(("incubadora", "deposito")):
        propios, (programa, puerto, uso) = puestos[minuto], locales[minuto]
        filas = [("0.0.0.0", 22, "sshd"), ("[::]", 22, "sshd"), ("127.0.0.1", puerto, programa)]
        intentos += [(equipo, 22, "abierto"), (equipo, puerto, "rechazado")]
        if minuto == 0:
            tareas.append(("un programa del mismo equipo", "todo el día", equipo, f"{uso} ({programa})"))
        for servicio in propios:
            programa, puerto, uso = servicio
            filas.append((azar.choice(["0.0.0.0", "*", ip(equipos[equipo])]), puerto, programa))
            intentos.append((equipo, puerto, "silencio" if servicio is lento else "abierto"))
            if servicio is lento:
                tareas.append(("incubadora" if minuto else "deposito", "cada noche", equipo, f"{uso} ({programa})"))
            elif servicio is not sobra:
                tareas.append((azar.choice(duenios), azar.choice(["todos los días", "una vez por mes"]), equipo, f"{uso} ({programa})"))
        azar.shuffle(filas)
        listados[equipo] = listado(equipo, minuto * 4, filas)
    tareas.append((plano[0][3], "cuando hay que actualizar", "incubadora, deposito", "la administración por SSH (sshd)"))
    azar.shuffle(tareas)

    ajeno, nueva = numeros[4], numeros[5]
    mudado = azar.choice(["termo-1", "termo-2"])
    quieto = "termo-2" if mudado == "termo-1" else "termo-1"
    apodo = azar.choice(["termo-3", "deposito-2", "*", "tablet"])
    prestamos = [(mac(equipos[quieto]), ip(equipos[quieto]), quieto), (mac(equipos[mudado]), ip(nueva), mudado), (mac(ajeno + 100), ip(ajeno), apodo)]
    vecinos = [f"{d} lladdr {m} REACHABLE" for m, d, _ in prestamos]
    vecinos += [f"{ip(equipos[e])} lladdr {mac(equipos[e])} STALE" for e in listados] + [f"{ip(equipos[mudado])} FAILED"]
    azar.shuffle(prestamos)
    azar.shuffle(vecinos)
    azar.shuffle(intentos)

    (carpeta / "ss").mkdir(parents=True)
    para = ["cuida las ovas", "guarda el alimento", "mide la temperatura", "mide la temperatura"]
    escribir = lambda nombre, texto: (carpeta / nombre).write_text(texto, encoding="utf-8")
    escribir("plano.txt", f"# Plano de la sala de incubación, 192.168.{tercero}.0/24. Red inventada.\n# equipo | dirección | MAC | dueño | para qué está\n"
             + "".join(" | ".join((*fila, p)) + "\n" for fila, p in zip(plano, para)))
    escribir("tareas.txt", "# Tareas de los últimos doce meses. Lista inventada.\n# tarea | quién | cada cuánto | equipo | qué usa\n"
             + "".join(f"T{n} | " + " | ".join(t) + "\n" for n, t in enumerate(tareas, 1)))
    escribir("dhcp.leases", "".join(f"{1796430000 + azar.randrange(9000)} {m} {d} {nombre} *\n" for m, d, nombre in prestamos))
    escribir("vecinos.txt", "# En el router, 4 de diciembre de 2026, 10:20: ip neigh show dev sala\n" + "\n".join(vecinos) + "\n")
    dice = {
        "abierto": "Connection to {0} {1} port [tcp/*] succeeded!",
        "rechazado": "nc: connect to {0} port {1} (tcp) failed: Connection refused",
        "silencio": "nc: connect to {0} port {1} (tcp) timed out: Operation now in progress",
    }
    escribir("intentos.txt", "# En la computadora de la oficina, 192.168.61.15, 4 de diciembre de 2026, 10:30.\n# Un comando por renglón: nc -nvz -w 3 DIRECCIÓN PUERTO\n"
             + "".join(dice[r].format(ip(equipos[e]), p) + "\n" for e, p, r in intentos))
    for equipo, texto in listados.items():
        escribir(f"ss/{equipo}.txt", texto)
    escribir("inventario.txt", INVENTARIO)
    escribir("hallazgos.txt", HALLAZGOS)


def armar(numero):
    armar_red(REDES["ronda"], random.Random(numero))
    (TRABAJO / "inventario.txt").write_text(INVENTARIO + "router | tcp/22 | red | T6 | Irma\n", encoding="utf-8")
    (TRABAJO / "hallazgos.txt").write_text(HALLAZGOS, encoding="utf-8")


def principal(argumentos):
    if argumentos[:1] == ["armar"] and len(argumentos) <= 2:
        if TRABAJO.exists() and (not TRABAJO.is_dir() or any(TRABAJO.iterdir())):
            raise NoSeLee("Ya hay algo en trabajo/. Cambiale el nombre a esa carpeta antes de empezar de nuevo.")
        armar(argumentos[1] if len(argumentos) == 2 else secrets.token_hex(8))
        print("Listo: trabajo/inventario.txt y trabajo/hallazgos.txt son para la red de la clase, que está en red/.")
        print("La red nueva está en trabajo/ronda/, con sus dos archivos para completar.")
        return 0
    if argumentos in (["revisar", "clase"], ["revisar", "ronda"]):
        return revisar(argumentos[1])
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    try:
        sys.exit(principal(sys.argv[1:]))
    except NoSeLee as error:
        print(error, file=sys.stderr)
        sys.exit(2)
