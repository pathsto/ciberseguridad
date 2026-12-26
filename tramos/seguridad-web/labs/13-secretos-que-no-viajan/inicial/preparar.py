"""Crea repo/ (con las cuatro claves), copia/, servicio.json y muestras.json en esta carpeta.

Las claves son inventadas y salen al azar: cambian cada vez.
"""
import json
import secrets
import shutil
import string
import subprocess
import sys
from pathlib import Path

from servicio import AQUI, Servicio

REPO, COPIA = AQUI / "repo", AQUI / "copia"
IGNORADOS = "claves.env\nregistro/\n__pycache__/\n*.db\n"
DESPUES = ("taller/servicios.py", "taller/static/turnos.js", "taller/claves.py", "claves.ejemplo.env")


def git(*args, carpeta=REPO):
    subprocess.run(["git", *args], cwd=carpeta, check=True)


def azar(cuantos, letras=string.ascii_letters + string.digits):
    return "".join(secrets.choice(letras) for _ in range(cuantos))


def muestras():
    """Renglones inventados. True quiere decir que ahí hay un secreto."""
    hexa = string.digits + "abcdef"
    return {
        "vistas": [
            [f'CLAVE = "tlr_{azar(32)}"', True],
            ["AVISOS=tlr_CAMBIAR_ESTA_CLAVE", False],
            ['clave_panel = "Zumbido-Lunes-44"', True],
            [f'huella = "{azar(64, hexa)}"', False],
            [f'clave = "tlr_" + "{azar(32)}"', True],
            ['clave = request.form.get("clave", "")', False],
            [f"PAGOS_LLAVE=pg-{azar(28)}", True],
            [f"commit {azar(40, hexa)}", False],
            ['<input name="clave" type="password" autocomplete="current-password">', False],
            ["Authorization: Basic dGFsbGVyOk1hdGUtQW1hcmdvLTcx", True],
        ],
        "nuevas": [
            [f'  "avisos": "tlr_{azar(32)}",', True],
            ["# la contraseña del router es girasol 1987", True],
            ["https://deposito:Tornillo-88@repuestos.invalid/lista", True],
            ['clave = leer_clave("avisos")', False],
            [f'sha256 = "{azar(64, hexa)}"', False],
            ['self.assertNotRegex(texto, "tlr_[A-Za-z0-9]{32}")', False],
            [f'token = "{azar(43)}"', True],
            ['mensaje = "La clave no coincide. Probá de nuevo."', False],
        ],
    }


def main():
    if REPO.exists() or COPIA.exists():
        sys.exit("Ya hay una carpeta repo/ o copia/. Para empezar de nuevo, movelas a otro lado.")
    if shutil.which("git") is None:
        sys.exit("No encuentro git.")
    estado = AQUI / "servicio.json"
    estado.unlink(missing_ok=True)
    servicio = Servicio(estado)
    claves = {n: servicio.emitir(n) for n in ("avisos", "respaldo", "turnos", "repuestos")}

    shutil.copytree(AQUI / "plantilla", REPO, ignore=shutil.ignore_patterns("__pycache__", "*.db"))
    for ruta, nombre in (("taller/servicios.py", "avisos"), ("taller/static/turnos.js", "turnos")):
        texto = (REPO / ruta).read_text("utf-8")
        (REPO / ruta).write_text(texto.replace(f"@{nombre.upper()}@", claves[nombre]), encoding="utf-8")
    guardados = {ruta: (REPO / ruta).read_bytes() for ruta in DESPUES}

    git("init", "-q", "-b", "main")
    for dato, valor in (("user.name", "Taller ficticio"), ("user.email", "taller@example.invalid"),
                        ("commit.gpgsign", "false"), ("core.autocrlf", "false")):
        git("config", dato, valor)

    def commit(mensaje, *rutas):
        for ruta in rutas:
            (REPO / ruta).write_bytes(guardados[ruta])
        git("add", "-A")
        git("commit", "-q", "-m", mensaje)

    for ruta in DESPUES:
        (REPO / ruta).unlink()
    (REPO / ".gitignore").write_text(IGNORADOS, encoding="utf-8")
    commit("Empezar el taller")
    respaldo = REPO / "respaldo.env"
    respaldo.write_text(f"# Para la copia de todas las noches\nRESPALDO={claves['respaldo']}\n", encoding="utf-8")
    commit("Sumar la copia de todas las noches")
    commit("Avisar a los clientes", "taller/servicios.py")
    respaldo.unlink()
    commit("Sacar la clave del repositorio")
    commit("Mostrar los horarios libres", "taller/static/turnos.js")
    commit("Leer la clave de repuestos de claves.env", "taller/claves.py", "claves.ejemplo.env")

    # Lo que Git no guarda: la configuración y el registro de esta máquina.
    (REPO / "claves.env").touch(mode=0o600)
    (REPO / "claves.env").write_text(f"REPUESTOS={claves['repuestos']}\n", encoding="utf-8")
    (REPO / "registro").mkdir()
    (REPO / "registro" / "taller.log").write_text("".join(
        f"2027-03-0{dia} {hora} pedido al servicio: repuestos tipo={tipo} clave={claves['repuestos']}\n"
        for dia, hora, tipo in ((8, "10:12:40", "pantalla"), (9, "15:31:07", "bateria"))), encoding="utf-8")

    # La copia que ya tenía otra persona.
    git("clone", "-q", str(REPO), str(COPIA), carpeta=AQUI)
    git("remote", "remove", "origin", carpeta=COPIA)
    (AQUI / "muestras.json").write_text(json.dumps(muestras(), indent=1, ensure_ascii=False), encoding="utf-8")
    print("Listo: repo/, copia/, servicio.json y muestras.json.")


if __name__ == "__main__":
    main()
