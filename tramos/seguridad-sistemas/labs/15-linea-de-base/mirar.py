#!/usr/bin/env python3
"""Compara un equipo con decidido.json. Solo mira: no cambia nada.

    sudo python3 mirar.py                            tu máquina virtual
    python3 mirar.py --foto trabajo/foto.json        una foto guardada
    python3 mirar.py --foto trabajo/foto.json --sin-sudo

Cada función mira un área y devuelve un diccionario: qué cosa y cómo está. No decide
si está bien. Eso lo hace comparar(), con lo que escribiste en decidido.json.
Si una función no pudo mirar, deja pasar el NoPude: comparar() lo muestra.
"""
import sys

sys.dont_write_bytecode = True
import datetime
import email.utils
import json
import os

from equipo import NoPude, abrir, partir_clave, renglones

SIN_TERMINAL = ("/usr/sbin/nologin", "/sbin/nologin", "/bin/false", "/usr/bin/false", "/bin/sync", "/usr/bin/sync")
PAQUETES = ("sudo", "cron", "systemd")
PROPIEDADES = "User,NoNewPrivileges,ProtectSystem,UnitFileState,ActiveState,NeedDaemonReload"


def cuentas(e):
    """Resuelta. Las cuentas con una terminal, con una contraseña usable o con el UID 0."""
    sombra = {r.split(":")[0]: r.split(":") for r in e.leer("/etc/shadow").splitlines()}
    visto = {}
    for renglon in e.leer("/etc/passwd").splitlines():
        nombre, _, uid, _, _, _, shell = renglon.split(":")
        guardada, vence = sombra[nombre][1], sombra[nombre][7]
        usable = guardada[:1] not in ("!", "*")
        if shell in SIN_TERMINAL and not usable and uid != "0":
            continue
        if vence:
            vence = "vence " + (datetime.date(1970, 1, 1) + datetime.timedelta(days=int(vence))).isoformat()
        visto[nombre] = ", ".join([
            f"UID {uid}" if uid == "0" else "UID común",
            f"terminal {shell}",
            "contraseña usable" if usable else "contraseña bloqueada",
            vence or "no vence",
        ])
    return visto


def sudo(e):
    """Resuelta. Quién está en el grupo sudo, y las reglas de cada archivo."""
    visto = {}
    for renglon in e.leer("/etc/group").splitlines():
        nombre, _, _, miembros = renglon.split(":")
        if nombre == "sudo":
            visto["grupo sudo"] = miembros or "nadie"
    rutas = ["/etc/sudoers"] + ["/etc/sudoers.d/" + n for n in e.listar("/etc/sudoers.d")]
    for ruta in rutas:
        reglas = renglones(e.leer(ruta))
        if reglas:
            visto[ruta] = " | ".join(reglas)
    return visto


def versiones(e):
    """Resuelta. Si cada paquete está en la última versión que conoce apt, y cuáles están retenidos."""
    vence = email.utils.parsedate_to_datetime(e.indice_vence())
    if vence < datetime.datetime.fromisoformat(e.ahora()):
        raise NoPude(f"el índice de seguridad de apt venció el {vence:%Y-%m-%d}: corré sudo apt update")
    visto = {"paquetes retenidos": ", ".join(e.correr("apt-mark", "showhold").split()) or "ninguno"}
    nombre = instalada = None
    for renglon in e.correr("apt-cache", "policy", *PAQUETES).splitlines():
        if renglon.endswith(":") and not renglon.startswith(" "):
            nombre = renglon[:-1]
        elif renglon.startswith("  Installed:"):
            instalada = renglon.split()[1]
        elif renglon.startswith("  Candidate:"):
            candidata = renglon.split()[1]
            visto[nombre] = "al día" if instalada == candidata else f"instalada {instalada}, disponible {candidata}"
    return visto


def claves(e):
    """A medio hacer. Las claves de SSH de cada cuenta y sus límites.

    Qué devuelve:  "dardo SHA256:IIJE…": "sin límites"
                   "selva SHA256:c8u/…": "restrict,command=…"
    """
    visto = {}
    for renglon in e.leer("/etc/passwd").splitlines():
        partes = renglon.split(":")
        nombre, carpeta = partes[0], partes[5]
        texto = e.leer(carpeta + "/.ssh/authorized_keys")
        # COMPLETAR: si texto es None, esa cuenta no tiene el archivo. Pasá a la siguiente.
        for clave in renglones(texto):
            limites, huella = partir_clave(clave)
            # COMPLETAR: anotá en visto la cuenta y la huella, con los límites o "sin límites".
    return None  # COMPLETAR: cuando funcione, devolvé visto


def servicios(e):
    """Por escribir. Cómo están los servicios propios: los .service de /etc/systemd/system.

    Mirá con:      e.listar("/etc/systemd/system")
                   e.correr("systemctl", "show", nombre, "-p", PROPIEDADES)
    Qué devuelve:  "agenda.service User": "agenda"
                   "agenda.service ActiveState": "active"     (una entrada por propiedad)
    """
    return None


def tareas(e):
    """Por escribir. Lo que arranca a una hora: cron y los .timer propios.

    Mirá con:      e.leer("/etc/crontab")
                   e.listar("/etc/cron.d") y e.leer(...) de cada uno
                   e.listar("/var/spool/cron/crontabs") y e.leer(...) de cada uno
                   e.listar("/etc/systemd/system"), los que terminan en .timer
                   e.correr("systemctl", "cat", nombre), los renglones OnCalendar=
                   e.correr("systemctl", "show", nombre, "-p", "UnitFileState,ActiveState")
    Qué devuelve:  "/etc/cron.d/tornavira": sus renglones, unidos con " | "
                   "copia-agenda.timer OnCalendar": "*-*-* 02:30:00"
                   "copia-agenda.timer ActiveState": "active"
    """
    return None


def registros(e):
    """Por escribir. Dónde y cuánto se guarda el journal, y si agenda deja algo escrito.

    Mirá con:      e.correr("systemd-analyze", "cat-config", "systemd/journald.conf")
                   Junta todos los archivos de configuración. Si algo se repite, vale lo último.
                   e.correr("journalctl", "-u", "agenda.service", "-n", "1", "-o", "cat")
                   Da el último mensaje. Si no hay ninguno, da un texto vacío.
    Qué devuelve:  "Storage": "persistent"
                   "MaxRetentionSec": "90day"
                   "agenda deja registro": "sí"               (o "no")
    """
    return None


AREAS = [cuentas, sudo, claves, servicios, tareas, versiones, registros]


def comparar(e, decidido):
    """Muestra cada área y devuelve cuántas cosas están igual, cuántas distinto y qué quedó sin mirar."""
    iguales, distintas, sin_mirar = 0, 0, []
    for area in AREAS:
        nombre = area.__name__
        print(f"== {nombre}")
        try:
            visto = area(e)
        except NoPude as motivo:
            print(f"  NO PUDE    {motivo}")
            sin_mirar.append(nombre)
            continue
        if visto is None:
            print("  NO PUDE    la función todavía no está escrita")
            sin_mirar.append(nombre)
            continue
        esperado = decidido.get(nombre, {})
        for cosa in sorted(set(esperado) | set(visto)):
            antes, ahora = esperado.get(cosa), visto.get(cosa)
            if antes == ahora:
                iguales += 1
                print(f"  igual      {cosa}")
            else:
                distintas += 1
                print(f"  DISTINTO   {cosa}")
                print(f"             esperado:  {'nada' if antes is None else antes or '(vacío)'}")
                print(f"             observado: {'nada' if ahora is None else ahora or '(vacío)'}")
    return iguales, distintas, sin_mirar


def main():
    e, resto = abrir(sys.argv[1:])
    if resto:
        sys.exit("Uso: mirar.py [--foto archivo [--sin-sudo]]")
    ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "decidido.json")
    try:
        with open(ruta, encoding="utf-8") as archivo:
            decidido = json.load(archivo)
    except ValueError as error:
        sys.exit(f"decidido.json está mal escrito: {error}")
    print(f"Mirado: {e.ahora()}")
    iguales, distintas, sin_mirar = comparar(e, decidido)
    print(f"\nIguales: {iguales}. Distintas: {distintas}. Áreas sin comprobar: {len(sin_mirar)}.")
    if sin_mirar:
        print(f"No lo pude comprobar: {', '.join(sin_mirar)}. De eso, este informe no dice nada.")
        return 2
    return 1 if distintas else 0


if __name__ == "__main__":
    sys.exit(main())
