#!/usr/bin/env bash
# Para quien mantiene la clase: comprueba el verificador con un usuario común, sin sudo.
# En la imagen de Debian 13 muestra además la práctica entera, que corrió al armarla.
set -euo pipefail
cd "$(dirname "$0")"
if [[ -f /evidencia/salida.txt ]]; then cat /evidencia/salida.txt; fi

for guion in vivero.sh evidencia.sh check.sh; do bash -n "$guion"; done
if [[ $(id -u) != 0 ]]; then
    ! bash vivero.sh crear 2> /dev/null || { echo 'vivero.sh corrió sin root' >&2; exit 1; }
fi

python3 -B - <<'PY'
import os, pathlib, shutil, subprocess, tempfile

BUENA = """cuenta;responsable;motivo;situacion;contrasena;vencimiento;prueba
irupe;Irupé Sosa;Revisa los turnos;bien;usable;no vence;passwd -S: P
teo;Teo Maidana;Carga los avisos;falta;-;-;getent no muestra nada
bruno;-;-;sobra;usable;vencida;chage -l: Jun 01, 2026
turnos;Irupé Sosa;Corre el servicio;bien;bloqueada;no vence;passwd -S: L
etiquetas;-;Imprime etiquetas;sin responsable;bloqueada;no vence;lista.csv
nahuel;-;-;sobra;bloqueada;no vence;passwd -S: L, con clave
"""
tmp = pathlib.Path(tempfile.mkdtemp())
lab = tmp / "lab"
shutil.copytree(".", lab, ignore=shutil.ignore_patterns("trabajo"))
(lab / "trabajo").mkdir()


def correr(tabla, hoy="2026-12-23"):
    (lab / "trabajo/tabla.csv").write_text(tabla, encoding="utf-8")
    p = subprocess.run(["bash", "check.sh", "ejemplo"], cwd=lab, text=True, capture_output=True,
                       env={**os.environ, "HOY": hoy})
    return p.returncode, p.stdout + p.stderr


def exigir(nombre, tabla, codigo, texto="", **extra):
    salio, dijo = correr(tabla, **extra)
    assert salio == codigo and texto in dijo, f"{nombre}: salió {salio}\n{dijo}"


lineas = BUENA.splitlines(keepends=True)
buenas = {
    "referencia": BUENA,
    "sin encabezado": "".join(lineas[1:]),
    "otro orden": lineas[0] + "".join(reversed(lineas[1:])),
    "mayúsculas y espacios": BUENA.replace("sobra;", " Sobra ; ").replace("no vence", "No  vence"),
    "guion bajo": BUENA.replace("sin responsable", "sin_responsable"),
    "en inglés": BUENA.replace(";bien;", ";ok;").replace("sobra", "extra").replace("falta", "missing")
        .replace("sin responsable", "no owner").replace("bloqueada", "locked")
        .replace("no vence", "never expires").replace("vencida", "expired"),
    "bruno con su responsable": BUENA.replace("bruno;-;-", "bruno;Bruno Ledesma;Ayudante hasta mayo"),
    "teo con celdas vacías": BUENA.replace("falta;-;-", "falta;;"),
    "filas propias": BUENA + "sistema;Yo;Vienen con Debian;bien;-;-;antes.txt\nmarcos;Yo;Mi cuenta;bien;usable;no vence;-\n",
    "la de la solución": BUENA.replace("passwd -S: P\n", "`passwd -S`: `P`; `chage -l`: `never`\n")
        .replace("turnos;Irupé Sosa;Corre el servicio;bien;bloqueada;no vence;passwd -S: L",
                 "turnos;Irupé Sosa;Corre el servicio;bien;bloqueada;no vence;`passwd -S`: `L`; shell `nologin`, sin clave")
        .replace("passwd -S: L, con clave", "`passwd -S`: `L`; tiene `authorized_keys`"),
    "punto y coma al final": BUENA.replace("passwd -S: P\n", "passwd -S: P;\n"),
    "de Windows": "\ufeff" + BUENA.replace("\n", "\r\n"),
}
for nombre, tabla in buenas.items():
    exigir(nombre, tabla, 0, "BIEN")

malas = {
    "nahuel dada por cerrada": (BUENA.replace("sobra;bloqueada;no vence", "sobra;bloqueada;vencida"), "nahuel, vencimiento"),
    "nahuel bien": (BUENA.replace("nahuel;-;-;sobra", "nahuel;-;-;bien"), "nahuel, situacion"),
    "bruno abierta": (BUENA.replace("usable;vencida", "usable;no vence"), "bruno, vencimiento"),
    "bruno bloqueada": (BUENA.replace("usable;vencida", "bloqueada;vencida"), "bruno, contrasena"),
    "bruno con fecha futura": (BUENA.replace("usable;vencida", "usable;vence"), "bruno, vencimiento"),
    "teo bien": (BUENA.replace("falta;-;-", "bien;-;-"), "teo, situacion"),
    "etiquetas con dueño inventado": (BUENA.replace("etiquetas;-", "etiquetas;Irupé Sosa"), "no lo completes"),
    "etiquetas sobra": (BUENA.replace("sin responsable", "sobra"), "etiquetas, situacion"),
    "turnos sin motivo": (BUENA.replace("Corre el servicio", "-"), "turnos, motivo"),
    "irupe sin responsable escrito": (BUENA.replace("irupe;Irupé Sosa", "irupe;-"), "irupe, responsable"),
    "sin prueba": (BUENA.replace("passwd -S: P", ""), "irupe, prueba"),
    "prueba con solo separadores": (BUENA.replace("passwd -S: P", ";"), "irupe, prueba"),
    "valor desconocido": (BUENA.replace("sobra;usable", "sobra;abierta"), "no es uno de los valores"),
    "repetida": (BUENA + lineas[1], "más de una vez"),
    "falta turnos": (BUENA.replace(lineas[4], ""), "turnos: está en la lista"),
    "falta nahuel": (BUENA.replace(lineas[6], ""), "hay 1 cuenta(s) del caso"),
}
for nombre, (tabla, texto) in malas.items():
    assert tabla != BUENA, nombre
    exigir(nombre, tabla, 1, texto)
    if nombre == "falta nahuel":
        assert "nahuel" not in correr(tabla)[1], "el aviso nombra la cuenta que falta"

exigir("columnas de menos", BUENA.replace(";passwd -S: P", ""), 2, "7")

# La respuesta sale del estado y de la fecha, no de una copia guardada.
exigir("bruno el último día", BUENA.replace("bruno;-;-;sobra;usable;vencida", "bruno;Bruno Ledesma;Ayudante;bien;usable;vence"),
       0, "BIEN", hoy="2026-05-31")
exigir("bruno al día siguiente", BUENA, 0, "BIEN", hoy="2026-06-01")
sombra = lab / "ejemplo/shadow.txt"
original = sombra.read_text()
cerrada = "\n".join(":".join(c[:7] + ["1"] + c[8:]) if c[0] == "nahuel" else ":".join(c)
                    for c in (l.split(":") for l in original.splitlines())) + "\n"
assert cerrada != original
sombra.write_text(cerrada)
exigir("nahuel cerrada", BUENA.replace("sobra;bloqueada;no vence", "sobra;bloqueada;vencida"), 0, "BIEN")
exigir("nahuel cerrada, tabla vieja", BUENA, 1, "nahuel, vencimiento")
sombra.write_text(original)

(lab / "trabajo/tabla.csv").unlink()
p = subprocess.run(["bash", "check.sh", "ejemplo"], cwd=lab, text=True, capture_output=True)
assert p.returncode == 2 and "Falta" in p.stderr
shutil.rmtree(tmp)
print(f"{len(buenas)} tablas buenas aceptadas y {len(malas)} con un error rechazadas, cada una por lo suyo: bien.")
PY
