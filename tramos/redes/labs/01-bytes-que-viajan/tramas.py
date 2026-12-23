"""Arma las tramas de la clase 1 de Redes y revisa las medidas de una ronda.

No abre conexiones ni captura nada: calcula los bytes y los guarda en archivos.
Uso: tramas.py clase CARPETA | nueva CARPETA [SEMILLA] | revisar CARPETA | probar
"""
import random
import struct
import sys
from pathlib import Path

# Direcciones reservadas para documentación: RFC 5737 (IPv4) y RFC 9542 (MAC).
CLIENTE = ("00005e00530a", (192, 0, 2, 10))
SERVIDOR = ("00005e005350", (192, 0, 2, 80))
MINIMO = 60  # 64 bytes de Ethernet menos los 4 del FCS, que no suelen estar en la captura
PARTES = ("ethernet", "ip", "transporte", "datos", "relleno", "datos_desde")
AVISO_ALERTA = bytes.fromhex("94040000")  # opción Router Alert, RFC 2113
NADA = bytes.fromhex("01010101")  # cuatro opciones «sin operación»


def suma(datos):
    """Checksum de internet: complemento a uno de la suma de a 16 bits."""
    if len(datos) % 2:
        datos += b"\0"
    total = sum(struct.unpack(f"!{len(datos) // 2}H", datos))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return total ^ 0xFFFF


def ipv4(protocolo, origen, destino, contenido, opciones=b"", numero=1):
    largo = 20 + len(opciones)
    cabecera = struct.pack(
        "!BBHHHBBH4s4s", 0x40 | largo // 4, 0, largo + len(contenido), numero,
        0x4000, 64, protocolo, 0, bytes(origen), bytes(destino)) + opciones
    return cabecera[:10] + struct.pack("!H", suma(cabecera)) + cabecera[12:] + contenido


def seudo(origen, destino, protocolo, largo):
    return bytes(origen) + bytes(destino) + struct.pack("!BBH", 0, protocolo, largo)


def udp(origen, destino, puertos, datos):
    largo = 8 + len(datos)
    armado = struct.pack("!HHHH", *puertos, largo, 0) + datos
    control = suma(seudo(origen, destino, 17, largo) + armado) or 0xFFFF
    return armado[:6] + struct.pack("!H", control) + datos


def tcp(origen, destino, puertos, datos, opciones, secuencia, acuse):
    largo = 20 + len(opciones)
    banderas = 0x18 if datos else 0x10
    armado = struct.pack("!HHIIBBHHH", *puertos, secuencia, acuse,
                         largo // 4 << 4, banderas, 502, 0, 0) + opciones + datos
    control = suma(seudo(origen, destino, 6, len(armado)) + armado)
    return armado[:16] + struct.pack("!H", control) + armado[18:]


def trama(transporte, datos, puertos, opciones_ip=b"", opciones_tcp=b"",
          vuelta=False, sobra=b"", numero=1):
    """Devuelve los bytes y las medidas con las que se armaron."""
    (mac_o, ip_o), (mac_d, ip_d) = (SERVIDOR, CLIENTE) if vuelta else (CLIENTE, SERVIDOR)
    if transporte == "tcp":
        # Números de secuencia y de acuse: cada lado sigue la cuenta del otro.
        cuentas = (5000, 1050) if vuelta else (1000, 5000)
        contenido, cabecera = tcp(ip_o, ip_d, puertos, datos, opciones_tcp, *cuentas), 20 + len(opciones_tcp)
    else:
        contenido, cabecera = udp(ip_o, ip_d, puertos, datos), 8
    paquete = ipv4(6 if transporte == "tcp" else 17, ip_o, ip_d, contenido, opciones_ip, numero)
    armada = bytes.fromhex(mac_d + mac_o + "0800") + paquete
    relleno = max(0, MINIMO - len(armada))
    armada += (sobra + bytes(relleno))[:relleno]
    ip = 20 + len(opciones_ip)
    desde = 14 + ip + cabecera if datos else None
    return armada, (14, ip, cabecera, len(datos), relleno, desde)


def marca_de_tiempo(uno, dos):
    return bytes.fromhex("0101080a") + struct.pack("!II", uno, dos)


def tramas_de_la_clase():
    pedido = b"GET /lista.txt HTTP/1.1\r\nHost: ferreteria.test\r\n\r\n"
    respuesta = b"HTTP/1.1 200 OK\r\nContent-Length: 12\r\n\r\ntornillo 10\n"
    return [
        trama("tcp", pedido, (50312, 80), opciones_tcp=marca_de_tiempo(70001, 91001), numero=101),
        trama("udp", b"stock de tornillos?\n", (50420, 50900), AVISO_ALERTA, numero=102),
        trama("udp", b"si\n", (50900, 50420), vuelta=True, numero=103),
        trama("tcp", b"", (80, 50314), vuelta=True, numero=104),
        trama("tcp", respuesta, (80, 50313), vuelta=True, numero=105),
        trama("udp", b"hay 7", (50900, 50420), AVISO_ALERTA, vuelta=True, numero=106),
        trama("udp", b"turno 18", (50510, 50910), sobra=b" clave=olmo", numero=107),
        trama("udp", b"nivel 4" + bytes(11), (50511, 50911), numero=108),
        trama("udp", b"ok", (50910, 50510), AVISO_ALERTA + NADA, vuelta=True, numero=109),
    ]


def tramas_nuevas(semilla):
    azar = random.Random(semilla)
    palabras = ["tuerca", "clavo", "pinza", "taco", "lija", "broca", "cable", "foco"]
    una = lambda: azar.choice(palabras)
    puerto = lambda: azar.randint(49152, 65535)
    opciones = lambda cuantas: (AVISO_ALERTA + NADA * 2)[:4 * cuantas]
    comun = lambda: {"vuelta": azar.random() < 0.5, "numero": azar.randint(1, 65535)}
    pedido = f"GET /{una()}.txt HTTP/1.1\r\nHost: {una()}.test\r\n\r\n".encode()
    marca = marca_de_tiempo(azar.getrandbits(31), azar.getrandbits(31))
    largo = f"{una()} {una()} {una()} {azar.randint(10, 99)}\n".encode()
    corto = una()[:azar.randint(2, 6)].encode()
    armadas = [
        trama("tcp", pedido, (puerto(), 80), opciones_tcp=azar.choice([b"", marca]),
              numero=azar.randint(1, 65535)),
        trama("udp", largo, (puerto(), puerto()), opciones(azar.randint(1, 3)), **comun()),
        trama("udp", corto, (puerto(), puerto()), opciones(azar.randint(0, 1)), **comun()),
    ]
    if azar.random() < 0.5:
        armadas.append(trama("tcp", b"", (80, puerto()), vuelta=True, numero=azar.randint(1, 65535)))
    else:
        texto = una().encode()
        armadas.append(trama("udp", texto + bytes(18 - len(texto)), (puerto(), puerto()), **comun()))
    azar.shuffle(armadas)
    return armadas


def medir(bytes_):
    """Vuelve a sacar las medidas, mirando solo los bytes de la trama."""
    ihl = (bytes_[14] & 0x0F) * 4
    total = int.from_bytes(bytes_[16:18], "big")
    transporte = 14 + ihl
    cabecera = 8 if bytes_[23] == 17 else (bytes_[transporte + 12] >> 4) * 4
    datos = total - ihl - cabecera
    desde = transporte + cabecera if datos else None
    return (14, ihl, cabecera, datos, len(bytes_) - 14 - total, desde)


def en_texto(bytes_):
    """Escribe los bytes como los muestra tcpdump -xx."""
    filas = []
    for desde in range(0, len(bytes_), 16):
        fila = bytes_[desde:desde + 16].hex()
        grupos = " ".join(fila[i:i + 4] for i in range(0, len(fila), 4))
        filas.append(f"\t0x{desde:04x}:  {grupos}")
    return "\n".join(filas)


def guardar(carpeta, tramas):
    carpeta.mkdir(parents=True)
    # Formato pcap clásico; tipo de enlace 1 = Ethernet.
    captura = struct.pack("<IHHiIII", 0xA1B2C3D4, 2, 4, 0, 0, 262144, 1)
    texto = "# Tramas armadas con tramas.py. No se capturaron en una red.\n"
    for numero, (bytes_, _) in enumerate(tramas, 1):
        captura += struct.pack("<IIII", 1767225600 + numero, 0, len(bytes_), len(bytes_)) + bytes_
        texto += f"\nTrama {numero}, {len(bytes_)} bytes\n{en_texto(bytes_)}\n"
    (carpeta / "captura.pcap").write_bytes(captura)
    (carpeta / "tramas.txt").write_text(texto, encoding="utf-8")


def leer(archivo):
    captura = archivo.read_bytes()
    lugar, tramas = 24, []
    while lugar < len(captura):
        largo = struct.unpack("<I", captura[lugar + 8:lugar + 12])[0]
        tramas.append(captura[lugar + 16:lugar + 16 + largo])
        lugar += 16 + largo
    return tramas


def nueva(carpeta, semilla):
    if carpeta.exists() or carpeta.is_symlink():
        sys.exit(f"{carpeta} ya existe. Si querés otra ronda, guardá lo tuyo y borrá esa carpeta.")
    tramas = tramas_nuevas(semilla)
    guardar(carpeta, tramas)
    plantilla = (
        "# Una fila por trama. Reemplazá cada ? por un número de bytes, en decimal.\n"
        "# datos_desde es la posición del primer byte de datos, contando desde 0.\n"
        "# Si no hay datos, poné 0 en datos y - en datos_desde.\n"
        "# trama " + " ".join(PARTES) + "\n")
    plantilla += "".join(f"{n} ? ? ? ? ? ?\n" for n in range(1, len(tramas) + 1))
    (carpeta / "respuestas.txt").write_text(plantilla, encoding="utf-8")
    print(f"Ronda {semilla} lista en {carpeta}/: tramas.txt, captura.pcap y respuestas.txt")


def comparar(tramas, texto):
    """Devuelve la lista de problemas. Vacía quiere decir que todo coincide."""
    filas, problemas = {}, []
    for linea in texto.splitlines():
        campos = linea.split()
        if not campos or campos[0].startswith("#"):
            continue
        if len(campos) != 7:
            problemas.append(f"«{linea.strip()}»: tiene que haber 7 columnas y hay {len(campos)}.")
        elif campos[0] in filas:
            problemas.append(f"Trama {campos[0]}: está dos veces.")
        else:
            filas[campos[0]] = campos[1:]
    for sobra in sorted(set(filas) - {str(n) for n in range(1, len(tramas) + 1)}):
        problemas.append(f"Trama {sobra}: no existe en esta ronda.")
    for numero, bytes_ in enumerate(tramas, 1):
        fila = filas.get(str(numero))
        if fila is None:
            problemas.append(f"Trama {numero}: falta su fila.")
            continue
        if not all(c.isascii() and c.isdigit() for c in fila[:5]):
            problemas.append(f"Trama {numero}: las cinco medidas tienen que ser números en decimal.")
            continue
        suma_ = sum(int(c) for c in fila[:5])
        if suma_ != len(bytes_):
            problemas.append(f"Trama {numero}: tus partes suman {suma_} y la trama tiene {len(bytes_)} bytes.")
        for parte, puesto, medido in zip(PARTES, fila, medir(bytes_)):
            if parte == "datos_desde":
                bien = puesto == "-" if medido is None else puesto.isdigit() and int(puesto) == medido
            else:
                bien = int(puesto) == medido
            if not bien:
                problemas.append(f"Trama {numero}: {parte} no coincide. Buscá qué campo o qué tamaño fijo lo decide.")
    return problemas


def revisar(carpeta):
    try:
        tramas = leer(carpeta / "captura.pcap")
        texto = (carpeta / "respuestas.txt").read_text(encoding="utf-8")
    except FileNotFoundError as falta:
        sys.exit(f"No encuentro {falta.filename}. Corré antes: bash preparar.sh")
    problemas = comparar(tramas, texto)
    if problemas:
        print("\n".join(problemas))
        sys.exit(1)
    print("Las medidas coinciden en todas las tramas. Falta lo que esto no mira: la razón de cada límite.")


def fila(numero, medidas):
    return " ".join([str(numero)] + ["-" if m is None else str(m) for m in medidas])


def probar():
    """Contrasta las medidas de armado con las que salen de leer los bytes."""
    vistas = set()
    for tramas in [tramas_de_la_clase()] + [tramas_nuevas(s) for s in range(500)]:
        for bytes_, medidas in tramas:
            assert medir(bytes_) == medidas, (bytes_.hex(), medidas)
            assert sum(medidas[:5]) == len(bytes_) >= MINIMO
            _, ip, _, _, relleno, _ = medidas
            paquete = bytes_[14:len(bytes_) - relleno]
            # Con el checksum incluido, la suma completa tiene que dar cero.
            assert suma(paquete[:ip]) == 0
            seudo_ = paquete[12:20] + struct.pack("!BBH", 0, paquete[9], len(paquete) - ip)
            assert suma(seudo_ + paquete[ip:]) == 0
            vistas.add((paquete[9], ip, relleno > 0, medidas[3] > 0))
        solo_bytes = [b for b, _ in tramas]
        buenas = [fila(n, m) for n, (_, m) in enumerate(tramas, 1)]
        assert comparar(solo_bytes, "\n".join(buenas)) == []
        assert comparar(solo_bytes, "\n".join(buenas[1:]))
        assert comparar(solo_bytes, "")
        assert comparar(solo_bytes, "\n".join(buenas + ["9999 14 20 8 1 0 42"]))
        for n, (_, m) in enumerate(tramas, 1):
            if m[4]:  # la trampa: contar el relleno como datos
                trampa = (m[0], m[1], m[2], m[3] + m[4], 0, m[0] + m[1] + m[2])
                malas = buenas[:n - 1] + [fila(n, trampa)] + buenas[n:]
                assert comparar(solo_bytes, "\n".join(malas))
    assert {(6, 20, True, False), (6, 20, False, True), (17, 24, True, True), (17, 28, False, True)} <= vistas
    print("Medidas, checksums y rechazos: bien en la captura de la clase y en 500 rondas.")


def main(argumentos):
    orden = argumentos[0] if argumentos else ""
    if orden == "clase" and len(argumentos) == 2:
        guardar(Path(argumentos[1]), tramas_de_la_clase())
    elif orden == "nueva" and len(argumentos) in (2, 3):
        semilla = argumentos[2] if len(argumentos) == 3 else str(random.SystemRandom().randint(1000, 9999))
        nueva(Path(argumentos[1]), semilla)
    elif orden == "revisar" and len(argumentos) == 2:
        revisar(Path(argumentos[1]))
    elif orden == "probar" and len(argumentos) == 1:
        probar()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
