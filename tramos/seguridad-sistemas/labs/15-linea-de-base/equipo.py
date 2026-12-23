"""Cómo mira mirar.py: archivos y comandos, sin cambiar nada.

Contesta con la máquina en la que corre o con una foto: un archivo que guarda lo
que contestó otra. Hay tres respuestas, y no dos:

    el contenido    pudo mirar, y esto es lo que hay
    None o []       pudo mirar, y no existe
    NoPude          no pudo mirar: no se sabe

También se puede usar solo, para ver lo mismo que ve el script:

    sudo python3 equipo.py leer /etc/sudoers.d/agenda-dardo
    python3 equipo.py --foto trabajo/foto.json correr systemctl show agenda.service -p User
"""
import base64
import datetime
import glob
import hashlib
import json
import os
import stat
import subprocess
import sys

# Solo comandos que muestran. Otro cualquiera se rechaza: este script no cambia nada.
PERMITIDOS = [
    ["systemctl", "show"], ["systemctl", "cat"], ["systemctl", "is-enabled"], ["systemctl", "is-active"],
    ["systemctl", "list-unit-files"], ["systemctl", "list-units"], ["systemctl", "list-timers"],
    ["apt-cache", "policy"], ["apt-mark", "showhold"], ["dpkg-query", "-W"],
    ["systemd-analyze", "cat-config"], ["journalctl"], ["getent"],
]
SOLO_VER_JOURNAL = ("-u", "--unit", "-n", "--lines", "-o", "--output", "--no-pager", "-b", "--boot", "--since", "-r", "--reverse")


class NoPude(Exception):
    """No se pudo mirar. No quiere decir que esté bien ni que esté mal."""


class Maquina:
    def leer(self, ruta):
        """El texto de un archivo, o None si no existe."""
        try:
            with open(ruta, encoding="utf-8", errors="replace") as archivo:
                return archivo.read()
        except (FileNotFoundError, NotADirectoryError):
            return None
        except OSError as error:
            raise NoPude(f"{ruta}: {error.strerror}") from None

    def listar(self, carpeta):
        """Los nombres de los archivos comunes de una carpeta. No cuenta subcarpetas, enlaces ni nombres que
        empiezan con punto: sudo, cron y systemd tampoco los usan."""
        try:
            with os.scandir(carpeta) as entradas:
                return sorted(e.name for e in entradas if e.is_file(follow_symlinks=False) and not e.name.startswith("."))
        except (FileNotFoundError, NotADirectoryError):
            return []
        except OSError as error:
            raise NoPude(f"{carpeta}: {error.strerror}") from None

    def correr(self, *orden):
        """Lo que muestra un comando. Si avisa algo por la salida de errores, es un NoPude."""
        orden = [str(parte) for parte in orden]
        if not any(orden[:len(p)] == p for p in PERMITIDOS) or (
                orden[0] == "journalctl"
                and any(p.startswith("-") and p.split("=")[0] not in SOLO_VER_JOURNAL for p in orden[1:])):
            raise NoPude(f"{' '.join(orden)}: no está entre los comandos que solo miran")
        entorno = {**os.environ, "LC_ALL": "C.UTF-8", "SYSTEMD_PAGER": "", "SYSTEMD_COLORS": "0"}
        try:
            p = subprocess.run(orden, capture_output=True, text=True, errors="replace", env=entorno, timeout=60)
        except (OSError, subprocess.TimeoutExpired) as error:
            raise NoPude(f"{orden[0]}: {error}") from None
        queja = " ".join(p.stderr.split())
        if orden[0] == "journalctl" and not queja:
            queja = self._journal_ajeno()
        if queja or p.returncode:
            raise NoPude(f"{' '.join(orden)}: {queja or f'terminó con {p.returncode}'}")
        return p.stdout

    def _journal_ajeno(self):
        """journalctl puede terminar bien y sin avisos aunque la cuenta no vea los mensajes de otras."""
        for ruta in glob.glob("/var/log/journal/*/system.journal") + glob.glob("/run/log/journal/*/system.journal"):
            if not os.access(ruta, os.R_OK):
                return "esta cuenta no puede leer los mensajes de los servicios"
        return ""

    def permisos(self, ruta):
        """Los permisos, el dueño y el grupo: «644 root root». None si no existe."""
        import grp
        import pwd
        try:
            dato = os.stat(ruta)
        except (FileNotFoundError, NotADirectoryError):
            return None
        except OSError as error:
            raise NoPude(f"{ruta}: {error.strerror}") from None
        return f"{stat.S_IMODE(dato.st_mode):o} {pwd.getpwuid(dato.st_uid).pw_name} {grp.getgrgid(dato.st_gid).gr_name}"

    def indice_vence(self):
        """Hasta cuándo vale el índice de seguridad que bajó apt: el campo Valid-Until de su InRelease."""
        carpeta = "/var/lib/apt/lists"
        for nombre in self.listar(carpeta):
            if nombre.endswith("-security_InRelease"):
                for renglon in (self.leer(f"{carpeta}/{nombre}") or "").splitlines():
                    if renglon.startswith("Valid-Until:"):
                        return renglon.split(":", 1)[1].strip()
        raise NoPude("no hay un índice de seguridad de Debian en /var/lib/apt/lists: corré sudo apt update")

    def ahora(self):
        return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


class Foto:
    """Contesta con lo que se guardó de una máquina. Con comun=True, como si faltara sudo."""

    def __init__(self, ruta, comun=False):
        try:
            with open(ruta, encoding="utf-8") as archivo:
                self.datos = json.load(archivo)
        except (OSError, ValueError) as error:
            sys.exit(f"No pude abrir la foto {ruta}: {error}")
        self.comun = comun

    def _buscar(self, *pedido):
        clave = " ".join(str(p) for p in pedido)
        if self.comun and clave in self.datos["sin_sudo"]:
            raise NoPude(self.datos["sin_sudo"][clave])
        if clave not in self.datos["ve"] and pedido[:3] == ("correr", "systemctl", "show") and "-p" in pedido:
            return self._propiedades(*pedido[3:])
        if clave not in self.datos["ve"]:
            raise NoPude(f"{clave}: no está en la foto. Pedilo como en el comentario de la función")
        return self.datos["ve"][clave]

    def _propiedades(self, unidad, _, pedidas):
        """systemctl show con otras propiedades, o en otro orden, si la foto las tiene."""
        for clave, texto in self.datos["ve"].items():
            if clave.startswith(f"correr systemctl show {unidad} -p "):
                hay = [r for r in texto.splitlines() if r.split("=")[0] in pedidas.split(",")]
                if len(hay) == len(pedidas.split(",")):
                    return "".join(r + "\n" for r in hay)
        raise NoPude(f"systemctl show {unidad} -p {pedidas}: no está en la foto")

    def leer(self, ruta):
        return self._buscar("leer", ruta)

    def listar(self, carpeta):
        return list(self._buscar("listar", carpeta))

    def correr(self, *orden):
        return self._buscar("correr", *orden)

    def permisos(self, ruta):
        return self._buscar("permisos", ruta)

    def indice_vence(self):
        return self._buscar("indice_vence")

    def ahora(self):
        return self._buscar("ahora")


def abrir(argumentos):
    """La máquina, o la foto que se pida con --foto. Devuelve también los argumentos que quedan."""
    resto, foto, comun = [], None, False
    argumentos = list(argumentos)
    while argumentos:
        uno = argumentos.pop(0)
        if uno == "--foto":
            if not argumentos:
                sys.exit("Falta el nombre del archivo después de --foto.")
            foto = argumentos.pop(0)
        elif uno == "--sin-sudo":
            comun = True
        else:
            resto.append(uno)
    if comun and not foto:
        sys.exit("--sin-sudo va con --foto. En tu máquina, corré el script sin sudo.")
    return (Foto(foto, comun) if foto else Maquina()), resto


def renglones(texto):
    """Los renglones que dicen algo: sin los vacíos ni los comentarios, y con los espacios parejos."""
    return [" ".join(r.split()) for r in (texto or "").splitlines()
            if r.strip() and not r.strip().startswith("#")]


def partir_clave(renglon):
    """Separa un renglón de authorized_keys en sus límites y la huella de la clave."""
    tipos = ("ecdsa-sha2-", "ssh-", "sk-")
    partes, actual, comillas = [], "", False
    for letra in renglon + " ":
        if letra == '"':
            comillas = not comillas
        if letra.isspace() and not comillas:
            if actual:
                partes.append(actual)
            actual = ""
        else:
            actual += letra
    for n, parte in enumerate(partes[:-1]):
        if parte.startswith(tipos):
            try:
                cuerpo = base64.b64decode(partes[n + 1], validate=True)
            except ValueError:
                break
            huella = base64.b64encode(hashlib.sha256(cuerpo).digest()).decode().rstrip("=")
            return " ".join(partes[:n]), f"SHA256:{huella}"
    return "", f"renglón que no entiendo: {renglon[:40]}"


def main():
    equipo, resto = abrir(sys.argv[1:])
    if len(resto) < 2 or resto[0] not in ("leer", "listar", "correr"):
        sys.exit("Uso: equipo.py [--foto archivo] leer RUTA | listar CARPETA | correr COMANDO...")
    try:
        visto = getattr(equipo, resto[0])(*resto[1:])
    except NoPude as motivo:
        sys.exit(f"NO PUDE: {motivo}")
    if visto is None:
        print("(no existe)")
    elif isinstance(visto, list):
        print("\n".join(visto) or "(no hay archivos)")
    else:
        print(visto, end="" if visto.endswith("\n") else "\n")


if __name__ == "__main__":
    main()
