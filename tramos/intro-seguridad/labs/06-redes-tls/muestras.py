"""Muestras locales de aplicación; no se abre ninguna interfaz."""
import hashlib
import os
from pathlib import Path
import secrets
import ssl
from struct import pack, unpack
import subprocess
import sys
from tempfile import TemporaryDirectory

DIR = Path("trabajo")
FILES = ("mesa.pcap", "mesa.txt", "extremos.txt")


def contexts():
    client = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    server = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    client.minimum_version = server.minimum_version = ssl.TLSVersion.TLSv1_3
    client.maximum_version = server.maximum_version = ssl.TLSVersion.TLSv1_3
    with TemporaryDirectory() as tmp:
        key = str(Path(tmp) / "key")
        cert = str(Path(tmp) / "cert")
        result = subprocess.run(
            ["openssl", "req", "-x509", "-newkey", "ec",
             "-pkeyopt", "ec_paramgen_curve:P-384", "-nodes",
             "-keyout", key, "-out", cert, "-days", "1",
             "-subj", "/CN=mesa.invalid", "-addext",
             "subjectAltName=DNS:mesa.invalid"], stderr=subprocess.PIPE)
        if result.returncode:
            sys.stderr.buffer.write(result.stderr)
            sys.exit(f"OpenSSL falló con código {result.returncode}.")
        server.load_cert_chain(cert, key)
        client.load_verify_locations(cert)
    return client, server


def exchange(contexts, message):
    # Dos extremos unidos por colas de memoria, sin sockets ni archivos de claves de sesión.
    up, down = ssl.MemoryBIO(), ssl.MemoryBIO()
    sender = contexts[0].wrap_bio(down, up, server_hostname="mesa.invalid")
    receiver = contexts[1].wrap_bio(up, down, server_side=True)
    for _ in range(10):
        try:
            sender.do_handshake()
        except ssl.SSLWantReadError:
            pass
        try:
            receiver.do_handshake()
            break
        except ssl.SSLWantReadError:
            pass
    if up.pending or receiver.version() != "TLSv1.3" or sender.write(message) != len(message):
        raise RuntimeError("Negociación o escritura incompleta")
    wire = up.read()
    up.write(wire)
    return wire, receiver.read(1024), receiver.version()


def checksum(data):
    data += b"\0" * (len(data) % 2)
    total = sum(unpack("!%dH" % (len(data) // 2), data))
    while total >> 16:
        total = (total & 65535) + (total >> 16)
    return 65535 - total


def packet(i, port, data):
    # Dos direcciones de loopback de utilería. Sin negociación TCP ni reloj real.
    addresses = bytes([127, 0, 0, 1, 127, 0, 0, 2])
    tcp = pack("!HHIIHHHH", port, 55000, 1, 1, 0x5018, 4096, 0, 0) + data
    pseudo = addresses + pack("!HH", 6, len(tcp))
    tcp = tcp[:16] + pack("!H", checksum(pseudo + tcp)) + tcp[18:]
    ip = pack("!BBHHHBBH", 69, 0, 20 + len(tcp), i, 0, 64, 6, 0) + addresses
    frame = ip[:10] + pack("!H", checksum(ip)) + ip[12:] + tcp
    return pack("<IIII", i, 0, len(frame), len(frame)) + frame


def digest(data):
    return hashlib.sha256(data).hexdigest()


def prepare():
    if any(DIR.iterdir()):
        sys.exit("Usá una carpeta trabajo vacía para una nueva ronda.")
    tls = contexts()
    cases = [(mode, msg) for mode in ("directo", "inverso", "tls")
             for msg in (b"LUNA", b"RAMA")]
    secrets.SystemRandom().shuffle(cases)
    ports = secrets.SystemRandom().sample(range(50000, 54000), len(cases))
    pcap = pack("<IHHIIII", 0xa1b2c3d4, 2, 4, 0, 0, 65535, 101)
    table = ["127.0.0.1 → 127.0.0.2:55000 | fila origen bytes carga(hex)"]
    log = ["origen modo recibido"]
    answers = []
    for i, ((mode, msg), port) in enumerate(zip(cases, ports), 1):
        if mode == "tls":
            data, got, mode = exchange(tls, msg)
        elif mode == "inverso":
            data = msg[::-1]
            got = data[::-1]
        else:
            data = got = msg
        if got != msg:
            sys.exit("Fallo del receptor")
        pcap += packet(i, port, data)
        table.append(f"{i} {port} {len(data)} {data.hex(' ')}")
        log.append(f"{port} {mode} {got.decode()}")
        literal = "si" if msg in data else "no"
        answers.append(f"{i} {port} {len(data)} {literal} {mode} {got.decode()}")
    secrets.SystemRandom().shuffle(ports)
    log[1:] = sorted(log[1:], key=lambda row: ports.index(int(row.split()[0])))
    (DIR / FILES[0]).write_bytes(pcap)
    for name, rows in zip(FILES[1:], [table, log]):
        (DIR / name).write_text("\n".join(rows) + "\n", encoding="utf8")
    hashes = [digest((DIR / f).read_bytes()) for f in FILES]
    hashes.append(digest("\n".join(answers).encode()))
    (DIR / "huellas").write_text("\n".join(hashes))
    (DIR / "respuestas.txt").touch()


def check():
    for name in (*FILES, "huellas", "respuestas.txt"):
        path = DIR / name
        if path.is_symlink() or not path.is_file() or path.stat().st_size > 65536:
            sys.exit("Revisá los archivos de trabajo.")
    expected = (DIR / "huellas").read_text().splitlines()
    if len(expected) != 4 or [digest((DIR / f).read_bytes()) for f in FILES] != expected[:3]:
        sys.exit("Las muestras cambiaron.")
    rows = (DIR / "respuestas.txt").read_text().splitlines()
    if digest("\n".join(" ".join(r.split()) for r in rows if r.strip()).encode()) != expected[-1]:
        sys.exit("Revisá las seis filas, su orden, los campos y el cruce por puerto.")
    print("Coinciden las seis filas. Falta evaluar la justificación.")


if __name__ == "__main__":
    os.umask(0o077)
    if DIR.is_symlink():
        sys.exit("No se admiten enlaces.")
    if sys.argv[1:] == ["preparar"]:
        DIR.mkdir(exist_ok=True)
        prepare()
    elif sys.argv[1:] == ["comprobar"]:
        check()
    else:
        sys.exit("Usá preparar.sh o check.sh.")
