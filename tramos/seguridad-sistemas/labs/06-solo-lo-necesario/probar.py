"""Prueba revisar.py y «check.sh archivo» con respuestas buenas y malas. No necesita root ni systemd."""
import pathlib
import shutil
import subprocess
import tempfile

AQUI = pathlib.Path(__file__).parent
tmp = pathlib.Path(tempfile.mkdtemp())
lab = tmp / "lab"
shutil.copytree(AQUI, lab, ignore=shutil.ignore_patterns("trabajo"))
(lab / "trabajo").mkdir()

BUENA = """[Unit]
Description=Turnos de riego de Vivero Quintral

[Service]
User=turnos
AmbientCapabilities=CAP_NET_BIND_SERVICE
StateDirectory=turnos
CapabilityBoundingSet=CAP_NET_BIND_SERVICE
NoNewPrivileges=yes
ProtectSystem=strict
PrivateTmp=yes
InaccessiblePaths=/srv/vivero-quintral/pagos
ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py

[Install]
WantedBy=multi-user.target
"""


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
    "otro orden": "\n".join(sorted(BUENA.split("[Service]\n")[1].split("\n\n")[0].splitlines())).join(["[Service]\n", "\n"]),
    "booleanos y comentarios": cambiar("NoNewPrivileges=yes", "# sin permisos nuevos\nNoNewPrivileges = true"),
    "tmp desconectada": cambiar("PrivateTmp=yes", "PrivateTmp=disconnected"),
    "valor corregido con uno vacío": cambiar("CapabilityBoundingSet=", "CapabilityBoundingSet=CAP_CHOWN\nCapabilityBoundingSet=\nCapabilityBoundingSet="),
    "ruta con barra final": cambiar("/pagos", "/pagos/"),
    "ExecStart con guion": cambiar("ExecStart=", "ExecStart=-"),
    "ExecStart con !!": cambiar("ExecStart=", "ExecStart=!!"),
    "guion con la ruta bien escrita": cambiar("=/srv/vivero-quintral/pagos", "=-/srv/vivero-quintral/pagos"),
    "carpeta vacía encima": cambiar("InaccessiblePaths", "TemporaryFileSystem"),
    "dos rutas": cambiar("/pagos", "/pagos /home"),
    "con ProtectHome": cambiar("PrivateTmp=yes", "PrivateTmp=yes\nProtectHome=yes"),
    "cuenta dinámica": cambiar("User=turnos\n", "DynamicUser=yes\n").replace("NoNewPrivileges=yes\nProtectSystem=strict\nPrivateTmp=yes\n", ""),
    "de Windows": "\ufeff" + BUENA.replace("\n", "\r\n"),
}
malas = {
    "sin cuenta": (cambiar("User=turnos\n", ""), "corre como root"),
    "User=root": (cambiar("User=turnos", "User=root"), "corre como root"),
    "User=nobody": (cambiar("User=turnos", "User=nobody"), "no es una cuenta propia"),
    "ExecStart con +": (cambiar("ExecStart=", "ExecStart=+"), "como root"),
    "ExecStart con -!": (cambiar("ExecStart=", "ExecStart=-!"), "como root"),
    "sin la capability": (cambiar("AmbientCapabilities=CAP_NET_BIND_SERVICE\n", ""), "puerto 80"),
    "sin techo": (cambiar("CapabilityBoundingSet=CAP_NET_BIND_SERVICE\n", ""), "techo"),
    "techo ancho": (cambiar("BoundingSet=CAP_NET_BIND_SERVICE", "BoundingSet=CAP_NET_BIND_SERVICE CAP_SYS_ADMIN"), "techo"),
    "sin NoNewPrivileges": (cambiar("NoNewPrivileges=yes\n", ""), "setuid"),
    "NoNewPrivileges=no": (cambiar("NoNewPrivileges=yes", "NoNewPrivileges=no"), "setuid"),
    "ProtectSystem=full": (cambiar("strict", "full"), "solo lectura"),
    "ProtectSystem=yes": (cambiar("strict", "yes"), "solo lectura"),
    "sin su carpeta": (cambiar("StateDirectory=turnos\n", ""), "no puede escribir"),
    "sin PrivateTmp": (cambiar("PrivateTmp=yes\n", ""), "/tmp"),
    "sin tapar pagos": (cambiar("InaccessiblePaths=/srv/vivero-quintral/pagos\n", ""), "lee /srv"),
    "ruta mal escrita": (cambiar("=/srv/vivero-quintral/pagos", "=-/srv/vivero-quintral/pago"), "lee /srv"),
    "un archivo y no la carpeta": (cambiar("/pagos", "/pagos/octubre.csv"), "lee /srv"),
    "tapa la planilla": (cambiar("/srv/vivero-quintral/pagos", "/srv/vivero-quintral"), "tapa también"),
    "abre de más": (cambiar("PrivateTmp=yes", "PrivateTmp=yes\nReadWritePaths=/srv"), "abre más"),
    "directiva en otra sección": (cambiar("PrivateTmp=yes\n", "").replace("[Install]\n", "[Install]\nPrivateTmp=yes\n"), "/tmp"),
    "otro programa": (cambiar("turnos.py", "otro.py"), "ExecStart"),
}
dudosas = {
    "BindPaths de otra carpeta": cambiar("PrivateTmp=yes", "PrivateTmp=yes\nBindPaths=/srv/vivero-quintral/comun"),
    "ReadWritePaths sin StateDirectory": cambiar("StateDirectory=turnos", "ReadWritePaths=/var/lib/turnos"),
    "techo por exclusión": cambiar("BoundingSet=", "BoundingSet=~"),
    "solo lectura desde la raíz": cambiar("ProtectSystem=strict", "ReadOnlyPaths=/"),
    "solo la planilla a la vista": cambiar("InaccessiblePaths=/srv/vivero-quintral/pagos", "TemporaryFileSystem=/srv\nBindReadOnlyPaths=/srv/vivero-quintral/planillas"),
    "filtro de llamadas al sistema": cambiar("NoNewPrivileges=yes", "SystemCallFilter=@system-service"),
}
for nombre, unidad in buenas.items():
    exigir(nombre, unidad, 0, "BIEN")
for nombre, (unidad, texto) in malas.items():
    exigir(nombre, unidad, 1, texto)
for nombre, unidad in dudosas.items():
    exigir(nombre, unidad, 3, "NO ALCANZA CON LEER")
p = subprocess.run(["python3", "-B", "revisar.py", "archivo", "turnos.service"], cwd=lab, text=True, capture_output=True)
assert p.returncode == 1 and p.stdout.count("REVISAR") == 8, p.stdout
(lab / "trabajo/turnos.service").unlink()
assert subprocess.run(["bash", "check.sh", "archivo"], cwd=lab, capture_output=True).returncode == 2
print(f"Leer el archivo: {len(buenas)} buenas aceptadas, {len(malas)} con una falla rechazadas y {len(dudosas)} que hay que correr.")

# Las sondas guardadas son de una corrida real: se acepta la última y se rechaza cada paso anterior.
pasos = sorted((lab / "ejemplo").glob("paso-*.txt"))
assert len(pasos) == 10, "faltan sondas en ejemplo/"
avisos = []
for paso in pasos:
    p = subprocess.run(["python3", "-B", "revisar.py", "sonda", str(paso)], text=True, capture_output=True, cwd=lab)
    avisos.append(p.stdout.count("REVISAR"))
    assert (p.returncode == 0) == (avisos[-1] == 0), p.stdout + p.stderr
print("Avisos por paso, en las sondas guardadas:", *avisos)
assert avisos == [8, 7, 6, 5, 4, 3, 2, 1, 0, 0], avisos
shutil.rmtree(tmp)
