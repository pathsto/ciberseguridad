"""Prueba emisor.py, humedad.py, revisar.py y «check.sh archivo» con respuestas buenas y malas. No necesita root ni systemd."""
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request

import buscar
import revisar

AQUI = pathlib.Path(__file__).parent
tmp = pathlib.Path(tempfile.mkdtemp())

# 1. Las claves: emitir, probar, retirar.
claves = tmp / "claves.json"
claves.write_text("{}")
servidor = subprocess.Popen([sys.executable, "-B", str(AQUI / "humedad.py"), "0", str(claves)], stderr=subprocess.PIPE, text=True)
try:
    puerto = servidor.stderr.readline().strip().rpartition(":")[2]
    direccion = f"http://127.0.0.1:{puerto}/humedad"

    def emisor(*orden, codigo=0):
        entorno = {**os.environ, "VIVERO_CLAVES": str(claves), "VIVERO_HUMEDAD": direccion}
        p = subprocess.run([sys.executable, "-B", str(AQUI / "emisor.py"), *orden], text=True, capture_output=True, env=entorno)
        assert p.returncode == codigo, f"{orden}: {p.returncode} {p.stdout} {p.stderr}"
        assert "viv_" not in p.stdout + p.stderr or codigo, "mostró una clave"
        return p.stdout + p.stderr

    una, otra = str(tmp / "una"), str(tmp / "otra")
    emisor("emitir", una)
    emisor("emitir", otra)
    assert oct(os.stat(una).st_mode & 0o777) == "0o600"
    assert re.fullmatch(r"viv_[0-9a-f]{32}\n", pathlib.Path(una).read_text())
    assert pathlib.Path(una).read_text() != pathlib.Path(otra).read_text()
    assert "Ya existe" in emisor("emitir", una, codigo=1)
    assert emisor("lista") == "k1  vigente\nk2  vigente\n"
    assert emisor("probar", una) == emisor("probar", otra) == "200: la aceptan\n"
    emisor("retirar", "k1")
    assert emisor("probar", una) == "401: la rechazan\n"
    assert emisor("probar", otra) == "200: la aceptan\n"
    emisor("retirar", "k9", codigo=1)
    emisor("cualquiera", codigo=1)
    emisor("emitir", str(tmp / "no-hay/clave"), codigo=1)
    assert len(json.loads(claves.read_text())) == 2, "contó una clave que no pudo guardar"
    try:
        urllib.request.urlopen(direccion, timeout=5)
        raise AssertionError("aceptó un pedido sin clave")
    except urllib.error.HTTPError as error:
        assert error.code == 401
finally:
    servidor.terminate()
    registro = servidor.communicate()[0:2][1]
assert "humedad: 401, clave k1, retirada" in registro and "clave desconocida" in registro and "viv_" not in registro, registro
todas = json.loads(claves.read_text())
mezcla = b"x " + pathlib.Path(una).read_bytes() + pathlib.Path(otra).read_bytes() * 2 + b"viv_" + b"0" * 32
assert buscar.encontradas(mezcla, todas) == ["(k1)", "k2", "otra"]
assert buscar.encontradas(b"nada", todas) == []
print("Claves: emitir, probar y retirar dan lo esperado, y ninguna aparece en una salida ni en el registro.")

# 2. La tabla de la búsqueda.
CERRADA = {lugar: {c: [] for c in buscar.COMO} for lugar in [*revisar.VIAJA, "archivo", "credencial"]}
CERRADA["archivo"]["root"] = ["k2"]
CERRADA["credencial"].update(turnos=["k2"], root=["k2"])
CERRADA["registro"].update(soporte=["(k1)"], root=["(k1)", "otra"])


def con(lugar, cuenta, nombre):
    return {**CERRADA, lugar: {**CERRADA[lugar], cuenta: [nombre]}}


def estados(**e):
    return {n: {"estado": v} for n, v in e.items()}


BIEN = estados(k1="retirada", k2="vigente")
assert revisar.por_tabla(CERRADA, BIEN, "k2") == []
assert revisar.por_tabla(con("credencial", "root", "k3"), estados(k1="retirada", k2="retirada", k3="vigente"), "k3") == []
for nombre, tabla, e, uso, texto in [
    ("registro", con("registro", "soporte", "k2"), BIEN, "k2", "registro"),
    ("solo root lo ve", con("argumentos", "root", "k2"), BIEN, "k2", "argumentos"),
    ("archivo abierto", con("archivo", "visita", "k2"), BIEN, "k2", "archivo: la puede leer visita"),
    ("sin retirar", CERRADA, estados(k1="vigente", k2="vigente"), "k2", "k1 sigue vigente"),
    ("sobra una", CERRADA, estados(k1="retirada", k2="vigente", k3="vigente"), "k2", "más de una"),
    ("usa la vieja", CERRADA, BIEN, "k1", "no está usando"),
]:
    mal = revisar.por_tabla(tabla, e, uso)
    assert any(texto in aviso for aviso in mal), f"{nombre}: {mal}"

# 3. Leer la unidad.
lab = tmp / "lab"
shutil.copytree(AQUI, lab, ignore=shutil.ignore_patterns("trabajo", "__pycache__"))
(lab / "trabajo").mkdir()
INICIAL = (AQUI / "turnos.service").read_text(encoding="utf-8").replace("CLAVE-DE-HUMEDAD", "viv_" + "a1" * 16)
CARGA = "LoadCredential=clave-humedad:/etc/turnos/clave-humedad"
BUENA = INICIAL.replace(" --detalle --clave viv_" + "a1" * 16, "").replace("ExecStart=", CARGA + "\nExecStart=")


def exigir(nombre, unidad, codigo, texto=""):
    (lab / "trabajo/turnos.service").write_text(unidad, encoding="utf-8")
    p = subprocess.run(["bash", "check.sh", "archivo"], cwd=lab, text=True, capture_output=True)
    dijo = p.stdout + p.stderr
    assert p.returncode == codigo and texto in dijo, f"{nombre}: salió {p.returncode}\n{dijo}"
    if codigo == 1:
        assert dijo.count("REVISAR") == 1, f"{nombre}: tenía que avisar una sola cosa\n{dijo}"


def cambiar(viejo, nuevo):
    assert viejo in BUENA, viejo
    return BUENA.replace(viejo, nuevo)


buenas = {
    "referencia": BUENA,
    "otra ruta": cambiar(":/etc/turnos/clave-humedad", ":/etc/credstore/clave-humedad"),
    "sin ruta": cambiar(CARGA, "LoadCredential=clave-humedad"),
    "cifrada": cambiar(CARGA, "LoadCredentialEncrypted=clave-humedad:/etc/turnos/clave.cred"),
    "ImportCredential": cambiar(CARGA, "ImportCredential=clave-*"),
    "otra variable de entorno": cambiar(CARGA, CARGA + "\nEnvironment=LANG=C.UTF-8"),
    "un comentario": cambiar(CARGA, "# la clave llega por systemd\n" + CARGA),
    "con PrivateMounts": cambiar(CARGA, CARGA + "\nPrivateMounts=yes"),
    "cuenta dinámica": cambiar("User=turnos", "DynamicUser=yes"),
    "borra el entorno de antes": cambiar(CARGA, "Environment=TURNOS_CLAVE=x\nEnvironment=\n" + CARGA),
    "de Windows": "\ufeff" + BUENA.replace("\n", "\r\n"),
}
malas = {
    "la clave en un comentario": (cambiar(CARGA, "# antes: viv_" + "a1" * 16 + "\n" + CARGA), "comentario"),
    "argumento": (cambiar("turnos.py", "turnos.py --clave=%d/clave-humedad"), "argumento"),
    "detalle": (cambiar("turnos.py", "turnos.py --detalle"), "registro"),
    "entorno": (cambiar(CARGA, CARGA + "\nEnvironment=TURNOS_CLAVE=%d/clave-humedad"), "entorno"),
    "sin credencial": (cambiar(CARGA + "\n", ""), "no le entrega"),
    "otro nombre": (cambiar("LoadCredential=clave-humedad", "LoadCredential=humedad"), "se llama"),
    "SetCredential": (cambiar(CARGA, "SetCredential=clave-humedad:secreta"), "SetCredential"),
    "sin cuenta": (cambiar("User=turnos\n", ""), "root"),
    "otra sección": (BUENA.replace(CARGA + "\n", "").replace("[Install]\n", "[Install]\n" + CARGA + "\n"), "no le entrega"),
    "otro programa": (cambiar("turnos.py", "otro.py"), "ExecStart"),
}
dudosas = {
    "EnvironmentFile": cambiar(CARGA, CARGA + "\nEnvironmentFile=/etc/turnos/entorno"),
    "SetCredentialEncrypted": cambiar(CARGA, "SetCredentialEncrypted=clave-humedad: k6iUCUh0"),
    "ruta sin barra": cambiar(":/etc/turnos/clave-humedad", ":humedad"),
}
for nombre, unidad in buenas.items():
    exigir(nombre, unidad, 0, "BIEN")
for nombre, (unidad, texto) in malas.items():
    exigir(nombre, unidad, 1, texto)
for nombre, unidad in dudosas.items():
    exigir(nombre, unidad, 3, "NO ALCANZA CON LEER")
(lab / "trabajo/turnos.service").write_text(INICIAL, encoding="utf-8")
p = subprocess.run(["bash", "check.sh", "archivo"], cwd=lab, text=True, capture_output=True)
assert p.returncode == 1 and p.stdout.count("REVISAR") == 4, p.stdout
(lab / "trabajo/turnos.service").unlink()
assert subprocess.run(["bash", "check.sh", "archivo"], cwd=lab, capture_output=True).returncode == 2
print(f"Leer la unidad: {len(buenas)} buenas aceptadas, {len(malas)} con una falla rechazadas y {len(dudosas)} que hay que correr.")
shutil.rmtree(tmp)
