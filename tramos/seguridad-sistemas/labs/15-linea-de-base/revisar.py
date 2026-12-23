"""Lo usa check.sh. NO LO ABRAS antes de terminar la parte 5: dice dónde mirar.

    revisar.py script            prueba tu mirar.py contra fotos con un cambio cada una
    revisar.py decisiones ...    comprueba una por una las decisiones, en la máquina o en la foto
"""
import sys

sys.dont_write_bytecode = True
import json
import pathlib
import re
import subprocess
import tempfile

from cambiar import aplicar
from cambios import CAMBIOS
from equipo import Foto, NoPude, abrir, partir_clave, renglones

AQUI = pathlib.Path(__file__).resolve().parent
AREAS = ["cuentas", "sudo", "claves", "servicios", "tareas", "versiones", "registros"]
CON_SUDO = ["cuentas", "sudo", "claves", "tareas", "registros"]     # sin sudo no se ven enteras


PROPIAS = "User,NoNewPrivileges,ProtectSystem,UnitFileState,ActiveState,NeedDaemonReload"
FUENTES = [
    ("servicios", f"correr systemctl show agenda.service -p {PROPIAS}", "NoNewPrivileges=yes", "NoNewPrivileges=no",
     "NoNewPrivileges de agenda.service"),
    ("tareas", "leer /etc/crontab", "17 *", "18 *", "/etc/crontab"),
    ("tareas", "leer /etc/cron.d/tornavira", "0 6 * * 1", "0 6 * * *", "los archivos de /etc/cron.d"),
    ("registros", "correr systemd-analyze cat-config systemd/journald.conf", "\nStorage=persistent", "\nStorage=volatile", "Storage"),
    ("registros", "correr journalctl -u agenda.service -n 1 -o cat", None, "", "si agenda deja registro"),
]


def huella(nombre):
    return partir_clave((AQUI / "claves" / f"{nombre}.pub").read_text(encoding="utf-8").strip())[1]


# ---------------------------------------------------------------- tu script

def correr_script(foto, *extra):
    """Corre mirar.py y separa el informe por área: {área: (no pudo, diferencias)}."""
    p = subprocess.run([sys.executable, "-B", str(AQUI / "mirar.py"), "--foto", str(foto), *extra],
                       text=True, capture_output=True, timeout=60)
    if "== " not in p.stdout or "Traceback" in p.stderr:
        ultima = (p.stderr.strip().splitlines() or ["no mostró nada"])[-1]
        return p.returncode, None, ultima
    informe, area = {}, None
    for renglon in p.stdout.split("\nIguales:")[0].splitlines():
        if renglon.startswith("== "):
            area = renglon[3:].strip()
            informe[area] = [False, []]
        elif area:
            if renglon.startswith("  NO PUDE"):
                informe[area][0] = True
            elif not renglon.startswith("  igual"):
                informe[area][1].append(renglon)
    return p.returncode, informe, p.stderr.strip()


def revisar_script():
    base = json.loads((AQUI / "foto" / "equipo.json").read_text(encoding="utf-8"))
    parches = json.loads((AQUI / "foto" / "cambios.json").read_text(encoding="utf-8"))
    problemas = []
    with tempfile.TemporaryDirectory() as carpeta:
        ruta = pathlib.Path(carpeta) / "foto.json"

        def con(*nombres):
            datos = json.loads(json.dumps(base))
            for nombre in nombres:
                aplicar(datos["ve"], parches[nombre])
            ruta.write_text(json.dumps(datos), encoding="utf-8")
            return correr_script(ruta)

        _, inicial, error = con()
        if inicial is None:
            print(f"REVISAR  mirar.py se corta: {error}")
            return 1
        listas = []
        for area in AREAS:
            if area not in inicial:
                problemas.append(f"{area}: no aparece en el informe. ¿Está en AREAS?")
            elif inicial[area][0]:
                problemas.append(f"{area}: dice NO PUDE con la foto completa. Mirá el motivo con "
                                 "python3 mirar.py --foto foto/equipo.json")
            else:
                listas.append(area)
        for area in listas:
            vistos = 0
            del_area = [n for n, c in CAMBIOS.items() if c["area"] == area and c["se_ve"]]
            for nombre in del_area:
                _, informe, error = con(nombre)
                if informe is None:
                    problemas.append(f"{area}: con un cambio en el equipo, mirar.py se corta: {error}")
                    continue
                vistos += informe[area][1] != inicial[area][1] and not informe[area][0]
                for otra in listas:
                    if otra != area and informe[otra] != inicial[otra]:
                        problemas.append(f"{otra}: cambia su informe cuando lo que cambió fue {area}")
            if vistos == len(del_area):
                print(f"bien     {area}: vio los {vistos} cambios de prueba")
            else:
                problemas.append(f"{area}: vio {vistos} de {len(del_area)} cambios de prueba. Compará con lo que pide el comentario de la función")

        # Lo que piden los comentarios y no toca ningún cambio: un renglón distinto en cada fuente.
        for area, clave, antes, despues, que in FUENTES:
            datos = json.loads(json.dumps(base))
            assert antes is None or antes in datos["ve"][clave], clave
            datos["ve"][clave] = despues if antes is None else datos["ve"][clave].replace(antes, despues)
            ruta.write_text(json.dumps(datos), encoding="utf-8")
            _, informe, error = correr_script(ruta)
            if area in listas and (informe is None or informe[area] == inicial[area]):
                problemas.append(f"{area}: no nota un cambio en {que}")

        ruta.write_text(json.dumps(base), encoding="utf-8")
        codigo, informe, error = correr_script(ruta, "--sin-sudo")
        if informe is None:
            problemas.append(f"sin sudo, mirar.py se corta: {error}")
        else:
            callan = [a for a in CON_SUDO if a in listas and not informe[a][0]]
            if callan:
                problemas.append(f"sin sudo, {', '.join(callan)} no dice NO PUDE. ¿Alguna parte atrapa el error y sigue?")
            elif codigo == 0:
                problemas.append("sin sudo termina con 0, como si estuviera todo bien")
            else:
                print("bien     sin sudo, dice qué no pudo comprobar")
    decidido = (AQUI / "decidido.json").read_text(encoding="utf-8")
    if huella("dardo-vieja") in decidido:
        problemas.append("decidido.json acepta una clave que no está en decisiones.md: ¿la copiaste del informe?")
    for problema in problemas:
        print("REVISAR  " + problema)
    if not problemas:
        print("BIEN     tu script ve los cambios de prueba y avisa cuando no puede mirar")
    return 1 if problemas else 0


# ---------------------------------------------------------------- las decisiones

def propiedades(e, unidad, *pedidas):
    return dict(r.split("=", 1) for r in e.correr("systemctl", "show", unidad, "-p", ",".join(pedidas)).splitlines() if "=" in r)


def claves_de(e, cuenta):
    salida = []
    for archivo in ("authorized_keys", "authorized_keys2"):
        for renglon in renglones(e.leer(f"/home/{cuenta}/.ssh/{archivo}")):
            salida.append(partir_clave(renglon))
    return sorted(salida)


def reglas_de_dardo(e):
    juntas = []
    for nombre in e.listar("/etc/sudoers.d"):
        juntas += [r for r in renglones(e.leer("/etc/sudoers.d/" + nombre)) if r.split()[0] == "dardo"]
    return juntas


def ultimo(texto, campo):
    valores = [r.split("=", 1)[1].strip() for r in renglones(texto) if r.startswith(campo + "=")]
    return valores[-1] if valores else ""


def decisiones(e, en_vivo):
    """{número de decisión: se cumple}. Mira el resultado, no cómo se reparó."""
    passwd = {r.split(":")[0]: r.split(":") for r in e.leer("/etc/passwd").splitlines()}
    sombra = {r.split(":")[0]: r.split(":") for r in e.leer("/etc/shadow").splitlines()}
    grupos = {r.split(":")[0]: r.split(":")[3] for r in e.leer("/etc/group").splitlines()}
    previas = set((e.leer("/var/lib/tornavira-15/cuentas-previas") or "").split())
    administran = set((e.leer("/var/lib/tornavira-15/grupo-sudo") or "").strip().split(",")) - {""}
    usable = {n for n, c in sombra.items() if c[1][:1] not in ("!", "*")}
    con_terminal = {n for n, c in passwd.items() if not c[6].endswith(("/nologin", "/false", "/sync"))}
    dia = int(sombra["elvio"][7] or 10 ** 6) if "elvio" in sombra else 0
    hoy = int(__import__("datetime").datetime.fromisoformat(e.ahora()).timestamp() // 86400)
    abiertas = {n for n in con_terminal | usable if not (sombra[n][7] and int(sombra[n][7]) <= hoy)}

    agenda = propiedades(e, "agenda.service", "User", "NoNewPrivileges", "ProtectSystem", "UnitFileState", "ActiveState", "NeedDaemonReload")
    copia = propiedades(e, "copia-agenda.service", "User", "NoNewPrivileges", "ProtectSystem", "UnitFileState", "ActiveState", "NeedDaemonReload")
    timer = propiedades(e, "copia-agenda.timer", "UnitFileState", "ActiveState")
    horas = [r for r in renglones(e.correr("systemctl", "cat", "copia-agenda.timer")) if r.startswith("OnCalendar=")]
    unidades = {n for n in e.listar("/etc/systemd/system") if n.endswith((".service", ".timer"))}
    diario = e.correr("systemd-analyze", "cat-config", "systemd/journald.conf")
    # Las tareas propias: los crontab de las cuentas del caso, y los archivos de cron que no trae ningún paquete.
    cron_propio = renglones(e.leer("/etc/cron.d/tornavira"))
    crontabs, diarias = set(e.listar("/var/spool/cron/crontabs")), e.listar("/etc/cron.daily")
    llaves = {n: claves_de(e, n) for n in ("malvina", "dardo", "selva", "elvio")}
    dueños = [e.permisos("/opt/tornavira/agenda.py"), e.permisos("/opt/tornavira")]

    cumple = {
        1: "malvina" in abiertas & con_terminal and "malvina" not in usable,
        2: {"dardo", "selva"} <= abiertas & con_terminal and "dardo" in usable and "selva" not in usable,
        3: "elvio" in passwd and "elvio" not in usable and dia <= hoy,
        4: abiertas <= previas | {"malvina", "dardo", "selva", "elvio"} and [n for n, c in passwd.items() if c[2] == "0"] == ["root"],
        5: reglas_de_dardo(e) == ["dardo ALL=(root) /usr/bin/systemctl restart agenda.service"],
        6: set(grupos["sudo"].split(",")) - {""} == administran,
        7: llaves["malvina"] == [("", huella("malvina"))] and llaves["dardo"] == [("", huella("dardo"))]
           and [h for _, h in llaves["selva"]] == [huella("selva")] and not llaves["elvio"],
        8: [limites for limites, _ in llaves["selva"]] == ['restrict,command="/usr/local/bin/ver-agenda"'],
        9: agenda == {"User": "agenda", "NoNewPrivileges": "yes", "ProtectSystem": "strict", "UnitFileState": "enabled",
                      "ActiveState": "active", "NeedDaemonReload": "no"},
        10: not unidades & {"avisos.service"} and {"agenda.service", "copia-agenda.service", "copia-agenda.timer"} <= unidades,
        11: timer == {"UnitFileState": "enabled", "ActiveState": "active"} and copia["User"] == "agenda"
            and copia["ActiveState"] != "failed" and len(horas) == 1
            and re.fullmatch(r"OnCalendar=\*-\*-\* 0[1-4]:[0-5]\d(:[0-5]\d)?", horas[0]) is not None,
        12: cron_propio == ["0 6 * * 1 agenda /usr/bin/cp /srv/tornavira/agenda.csv /var/lib/copias-agenda/semana.csv"]
            and not crontabs & {"malvina", "dardo", "selva", "elvio", "agenda"}
            and "limpieza" not in diarias,
        13: not {"sudo", "cron", "systemd"} & set(e.correr("apt-mark", "showhold").split()),
        14: ultimo(diario, "Storage") == "persistent" and ultimo(diario, "MaxRetentionSec") == "90day",
        15: dueños == ["644 root root", "755 root root"],
    }
    if en_vivo and cumple[9]:
        # Lo que dice la unidad y lo que corre pueden ser distintos: se mira el proceso.
        pid = propiedades(e, "agenda.service", "MainPID")["MainPID"]
        uid = re.search(r"^Uid:\s+(\d+)", e.leer(f"/proc/{pid}/status") or "", re.M)
        cumple[9] = bool(uid) and uid.group(1) == passwd["agenda"][2]
    return cumple


def revisar_decisiones(argumentos):
    e, _ = abrir(argumentos)
    try:
        cumple = decisiones(e, not isinstance(e, Foto))
    except NoPude as motivo:
        print(f"NO PUDE  {motivo}")
        return 2
    except (KeyError, AttributeError) as error:
        print(f"REVISAR  falta algo que el equipo tenía que conservar: {error}")
        return 1
    rotas = [n for n, bien in sorted(cumple.items()) if not bien]
    for numero in rotas:
        print(f"REVISAR  la decisión {numero} no se cumple")
    if not rotas:
        print(f"BIEN     se cumplen las {len(cumple)} decisiones")
    return 1 if rotas else 0


if __name__ == "__main__":
    if sys.argv[1:2] == ["script"]:
        sys.exit(revisar_script())
    if sys.argv[1:2] == ["decisiones"]:
        sys.exit(revisar_decisiones(sys.argv[2:]))
    sys.exit("Este programa lo llama check.sh")
