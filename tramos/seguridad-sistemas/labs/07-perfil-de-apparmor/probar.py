#!/usr/bin/env python3
"""Para quien mantiene la clase: perfiles que check.sh tiene que aceptar y rechazar. Tiene la solución.

  probar.py          prueba revisar.py, que solo lee
  probar.py cargar   además carga cada perfil y corre check.sh. Solo en el equipo descartable del CI.
"""
import os
import subprocess
import sys
import tempfile

ANTES = "abi <abi/4.0>,\ninclude <tunables/global>\n\n"
CABEZA = "profile anillado-resumen /opt/anillado/resumen.py {\n"
BASE = "  include <abstractions/base>\n  include <abstractions/python>\n\n  /opt/anillado/resumen.py r,\n"
REGLAS = """  /srv/anillado/planillas/ r,
  /srv/anillado/planillas/*.csv r,
  /etc/anillado/especies.csv r,
  /srv/anillado/informes/resumen.txt.nuevo rw,
  /srv/anillado/informes/resumen.txt w,
"""
REFERENCIA = ANTES + CABEZA + BASE + REGLAS + "}\n"


def con(*cambios, base=REFERENCIA):
    for viejo, nuevo in cambios:
        assert viejo in base, viejo
        base = base.replace(viejo, nuevo)
    return base


def mas(regla):
    return con(("resumen.txt w,\n", f"resumen.txt w,\n  {regla}\n"))


PLANILLAS = "  /srv/anillado/planillas/ r,\n  /srv/anillado/planillas/*.csv r,\n"
NUEVO = "/srv/anillado/informes/resumen.txt.nuevo rw,"
INFORME = "  /srv/anillado/informes/resumen.txt w,\n"

VALIDOS = {
    "referencia": REFERENCIA,
    "sin abi": con(("abi <abi/4.0>,\n", "")),
    "sin python": con(("  include <abstractions/python>\n", "")),
    "#include": con(("include <", "#include <")),
    "include con coma": con(("<abstractions/base>", "<abstractions/base>,")),
    "deny": mas("deny /srv/anillado/nidos/** r,"),
    "audit deny": mas("audit deny /srv/anillado/nidos/ubicaciones.csv rw,"),
    "todo menos nidos": con((PLANILLAS, "  /srv/anillado/** r,\n  deny /srv/anillado/nidos/** r,\n")),
    "llaves": con((PLANILLAS, "  /srv/anillado/planillas/{,**} r,\n")),
    "llaves y nombres": con((PLANILLAS, "  /srv/anillado/planillas/{,lunes.csv,martes.csv} r,\n")),
    "dobles": con(("planillas/*.csv r", "planillas/** r")),
    "informes": con((f"  {NUEVO}\n", ""), (INFORME, "  /srv/anillado/informes/* rw,\n")),
    "resumen*": con((f"  {NUEVO}\n", ""), (INFORME, "  /srv/anillado/informes/resumen.txt* rw,\n")),
    "especies": con(("especies.csv r", "* r")),
    "adelante": con(("/srv/anillado/planillas/*.csv r,", "r /srv/anillado/planillas/*.csv,"), (NUEVO, "file rw " + NUEVO[:-4] + ",")),
    "owner": con(("  /srv", "  owner /srv")),
    "allow": con(("  /srv", "  allow /srv")),
    "wr": con((".nuevo rw", ".nuevo wr")),
    "comillas": con(("/etc/anillado/especies.csv r", '"/etc/anillado/especies.csv" r')),
    "variable": con(("\nprofile", "\n@{BASE}=/srv/anillado\nprofile"), ("  /srv/anillado", "  @{BASE}")),
    "intérprete": mas("/usr/bin/python3* ix,"),
    "enforce": con(("resumen.py {", "resumen.py flags=(enforce) {")),
    "marca": con(("resumen.py {", "resumen.py flags=(attach_disconnected) {")),
    "comentarios": con(("planillas/ r,", "planillas/ r,  # la carpeta, con la barra"), ("\nprofile", "\n# mi perfil {\nprofile")),
    "local": mas("include if exists <local/anillado-resumen>"),
    "capability": mas("capability dac_read_search,"),
    "un renglón": con((PLANILLAS, "  /srv/anillado/planillas/ r, /srv/anillado/planillas/*.csv r,\n")),
    "ruta con patrón": con((" /opt/anillado/resumen.py {", " /opt/anillado/*.py {")),
}
INVALIDOS = {
    "complain": con(("resumen.py {", "resumen.py flags=(complain) {")),
    "sin la carpeta": con(("  /srv/anillado/planillas/ r,\n", "")),
    "carpeta sin barra": con(("planillas/ r", "planillas r")),
    "** sin la carpeta": con((PLANILLAS, "  /srv/anillado/planillas/** r,\n")),
    "sin especies": con(("  /etc/anillado/especies.csv r,\n", "")),
    "sin leer el nuevo": con((".nuevo rw", ".nuevo w")),
    "sin escribir el nuevo": con((".nuevo rw", ".nuevo r")),
    "sin el nuevo": con((f"  {NUEVO}\n", "")),
    "sin el informe": con((INFORME, "")),
    "informe con a": con(("resumen.txt w", "resumen.txt a")),
    "sin el programa": con(("  /opt/anillado/resumen.py r,\n", "")),
    "nidos": mas("/srv/anillado/nidos/ubicaciones.csv r,"),
    "todo anillado": con((PLANILLAS, "  /srv/anillado/** r,\n")),
    "todo rw": con((PLANILLAS, "  /srv/anillado/** rw,\n  deny /srv/anillado/nidos/** rw,\n")),
    "leer todo": mas("/** r,\n  deny /srv/anillado/nidos/** r,"),
    "/etc": con(("/etc/anillado/especies.csv r", "/etc/** r")),
    "planillas rw": con(("*.csv r", "*.csv rw")),
    "especies rw": con(("especies.csv r", "especies.csv rw")),
    "programa rw": con(("  /opt/anillado/resumen.py r,", "  /opt/anillado/resumen.py rw,")),
    "ix": mas("/usr/bin/* ix,"),
    "ux": mas("/{usr/,}bin/id Ux,"),
    "red": mas("network,"),
    "red inet": mas("network inet stream,"),
    "file": mas("file,\n  deny /srv/anillado/nidos/** r,"),
    "sin coma": con(("especies.csv r,", "especies.csv r")),
    "sin letras": con(("especies.csv r,", "especies.csv,")),
    "sin llave": REFERENCIA.rstrip()[:-1],
    "w y a": con((".nuevo rw", ".nuevo rwa")),
    "otra ruta": con((" /opt/anillado/resumen.py {", " /opt/anillado/resumen {")),
    "sin ruta": con((" /opt/anillado/resumen.py {", " {")),
    "otro nombre": con(("profile anillado-resumen", "profile resumen")),
    "unconfined": con(("resumen.py {", "resumen.py flags=(unconfined) {")),
    "vacío": "",
}
# Leer no alcanza para decidir: tiene que decirlo y no dar una respuesta.
DUDOSOS = {
    "otra abstracción": mas("include <abstractions/nameservice>"),
    "sin base": con(("  include <abstractions/base>\n", "")),
    "variable ajena": mas("@{HOME}/x r,"),
    "perfil adentro": mas("profile hijo {\n  }"),
    "prioridad": mas("priority=5 deny /srv/** r,"),
}


def correr(texto, *orden):
    os.makedirs("trabajo", exist_ok=True)
    with open("trabajo/anillado-resumen", "w", encoding="utf-8") as f:
        f.write(texto)
    p = subprocess.run(orden, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def main():
    cargar = sys.argv[1:] == ["cargar"]
    fallas = 0
    with tempfile.TemporaryDirectory() as tmp:
        for grupo, espera in ((VALIDOS, 0), (INVALIDOS, 1), (DUDOSOS, 3)):
            for nombre, texto in grupo.items():
                ruta = os.path.join(tmp, "perfil")
                with open(ruta, "w", encoding="utf-8") as f:
                    f.write(texto)
                p = subprocess.run([sys.executable, "-B", "revisar.py", "archivo", ruta], capture_output=True, text=True)
                if p.returncode != espera or p.stderr:
                    fallas += 1
                    print(f"MAL  leer «{nombre}»: esperaba {espera} y dio {p.returncode}\n{p.stdout}{p.stderr}")
                if cargar and espera != 3:
                    codigo, salida = correr(texto, "bash", "-c", "install -m 644 trabajo/anillado-resumen /etc/apparmor.d/ && bash check.sh")
                    if codigo != espera:
                        fallas += 1
                        print(f"MAL  cargar «{nombre}»: esperaba {espera} y dio {codigo}\n{salida}")
                    # Que no quede el anterior para el que sigue.
                    subprocess.run("for n in anillado-resumen resumen; do printf $n > /sys/kernel/security/apparmor/.remove; done", shell=True, stderr=subprocess.DEVNULL)
    cuantos = f"{len(VALIDOS)} perfiles válidos, {len(INVALIDOS)} con una falla y {len(DUDOSOS)} que hay que cargar"
    if fallas:
        sys.exit(f"{fallas} fallas en {cuantos}")
    print(f"revisar.py: bien con {cuantos}." + (" check.sh, cargados en el kernel, coincide." if cargar else ""))


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()
