"""NO ABRAS ESTE ARCHIVO antes de terminar la parte 5: tiene todos los cambios posibles.

Cada cambio dice en qué área está, qué decisión toca, si la rompe, si mirar.py (con la
solución de la clase) lo ve, cómo se hace en la máquina y cómo se repara. «crea» es el
archivo del sistema que agrega, para no pisar uno ajeno. Los que no rompen
nada se pueden dejar: «sigue» dice si todavía están.
"""
CAMBIOS = {
    "elvio": dict(
        area="cuentas", decision=3, rompe=True, se_ve=True,
        que="La cuenta de Elvio ya no está vencida.",
        hacer="chage -E -1 elvio",
        reparar="chage -E 2026-06-01 elvio"),
    "soporte": dict(
        area="cuentas", decision=4, rompe=True, se_ve=True,
        que="Hay una cuenta nueva con terminal, soporte.",
        hacer="useradd -m -s /bin/bash -c Soporte soporte",
        reparar="userdel -r soporte"),
    "shell": dict(
        area="cuentas", decision=1, rompe=False, se_ve=True,
        que="La terminal de Malvina pasó de bash a dash.",
        hacer="usermod -s /bin/dash malvina",
        reparar="usermod -s /bin/bash malvina",
        sigue="[[ $(getent passwd malvina) == */bin/dash ]]"),
    "regla-ancha": dict(
        area="sudo", decision=5, rompe=True, se_ve=True,
        que="La regla de Dardo permite también parar agenda.",
        hacer="sed -i 's|restart agenda.service$|&, /usr/bin/systemctl stop agenda.service|' /etc/sudoers.d/agenda-dardo",
        reparar="sed -i 's|, /usr/bin/systemctl stop agenda.service||' /etc/sudoers.d/agenda-dardo"),
    "grupo": dict(
        area="sudo", decision=6, rompe=True, se_ve=True,
        que="Selva está en el grupo sudo.",
        hacer="gpasswd -a selva sudo",
        reparar="gpasswd -d selva sudo"),
    "regla-mudada": dict(
        area="sudo", decision=5, rompe=False, se_ve=True,
        que="La regla de Dardo es la misma y está en un archivo con otro nombre, tornavira-dardo.",
        hacer="mv /etc/sudoers.d/agenda-dardo /etc/sudoers.d/tornavira-dardo",
        reparar="mv /etc/sudoers.d/tornavira-dardo /etc/sudoers.d/agenda-dardo",
        sigue="[[ -e /etc/sudoers.d/tornavira-dardo ]]",
        crea="/etc/sudoers.d/tornavira-dardo"),
    "clave-extra": dict(
        area="claves", decision=7, rompe=True, se_ve=True,
        que="La cuenta de Malvina acepta una clave más.",
        hacer="cat claves/extra-1.pub >> /home/malvina/.ssh/authorized_keys",
        reparar="sed -i \"\\|$(cut -d' ' -f2 claves/extra-1.pub)|d\" /home/malvina/.ssh/authorized_keys"),
    "sin-limites": dict(
        area="claves", decision=8, rompe=True, se_ve=True,
        que="La clave de Selva perdió sus límites.",
        hacer="sed -i 's/^restrict.*ver-agenda\" //' /home/selva/.ssh/authorized_keys",
        reparar="sed -i 's|^ecdsa|restrict,command=\"/usr/local/bin/ver-agenda\" &|' /home/selva/.ssh/authorized_keys"),
    "como-root": dict(
        area="servicios", decision=9, rompe=True, se_ve=True,
        que="Un archivo agregado a la unidad hace que agenda corra como root.",
        hacer="mkdir -p /etc/systemd/system/agenda.service.d"
              " && printf '[Service]\\nUser=root\\n' > /etc/systemd/system/agenda.service.d/prueba.conf"
              " && systemctl daemon-reload && systemctl restart agenda.service",
        reparar="rm -r /etc/systemd/system/agenda.service.d"
                " && systemctl daemon-reload && systemctl restart agenda.service"),
    "avisos": dict(
        area="servicios", decision=10, rompe=True, se_ve=True,
        que="Hay un servicio propio de más, avisos.service.",
        hacer="printf '[Unit]\\nDescription=Avisos\\n\\n[Service]\\nExecStart=/usr/bin/sleep infinity\\n\\n"
              "[Install]\\nWantedBy=multi-user.target\\n' > /etc/systemd/system/avisos.service"
              " && systemctl daemon-reload && systemctl enable --quiet --now avisos.service",
        reparar="systemctl disable --quiet --now avisos.service; rm -f /etc/systemd/system/avisos.service;"
                " systemctl daemon-reload"),
    "cron-dardo": dict(
        area="tareas", decision=12, rompe=True, se_ve=True,
        que="La cuenta de Dardo tiene una tarea de cron cada diez minutos.",
        hacer="echo '*/10 * * * * /usr/bin/true' | crontab -u dardo -",
        reparar="crontab -u dardo -r"),
    "sin-copia": dict(
        area="tareas", decision=11, rompe=True, se_ve=True,
        que="El temporizador de la copia nocturna está apagado y deshabilitado.",
        hacer="systemctl disable --quiet --now copia-agenda.timer",
        reparar="systemctl enable --quiet --now copia-agenda.timer"),
    "otra-hora": dict(
        area="tareas", decision=11, rompe=False, se_ve=True,
        que="La copia nocturna pasó de las 2:30 a las 3:45.",
        hacer="sed -i 's/02:30:00/03:45:00/' /etc/systemd/system/copia-agenda.timer"
              " && systemctl daemon-reload && systemctl restart copia-agenda.timer",
        reparar="sed -i 's/03:45:00/02:30:00/' /etc/systemd/system/copia-agenda.timer"
                " && systemctl daemon-reload && systemctl restart copia-agenda.timer",
        sigue="grep -q 03:45:00 /etc/systemd/system/copia-agenda.timer"),
    "retenido": dict(
        area="versiones", decision=13, rompe=True, se_ve=True,
        que="El paquete sudo está retenido: no se va a actualizar.",
        hacer="apt-mark hold sudo",
        reparar="apt-mark unhold sudo"),
    "un-dia": dict(
        area="registros", decision=14, rompe=True, se_ve=True,
        que="Otro archivo de configuración baja a un día lo que se guarda del journal.",
        hacer="printf '[Journal]\\nMaxRetentionSec=1day\\n' > /etc/systemd/journald.conf.d/zz-corto.conf"
              " && systemctl restart systemd-journald.service",
        reparar="rm /etc/systemd/journald.conf.d/zz-corto.conf && systemctl restart systemd-journald.service",
        crea="/etc/systemd/journald.conf.d/zz-corto.conf"),
    "cron-diario": dict(
        area="tareas", decision=12, rompe=True, se_ve=False,
        que="Hay un programa nuevo en /etc/cron.daily, limpieza, que cron corre una vez por día.",
        hacer="printf '#!/bin/sh\\nexec /usr/bin/true\\n' > /etc/cron.daily/limpieza && chmod 755 /etc/cron.daily/limpieza",
        reparar="rm /etc/cron.daily/limpieza",
        crea="/etc/cron.daily/limpieza"),
    "otro-archivo": dict(
        area="claves", decision=7, rompe=True, se_ve=False,
        que="La cuenta de Dardo acepta una clave más, escrita en .ssh/authorized_keys2, que sshd también lee.",
        hacer="install -m 600 -o dardo -g dardo claves/extra-2.pub /home/dardo/.ssh/authorized_keys2",
        reparar="rm /home/dardo/.ssh/authorized_keys2"),
    "programa-abierto": dict(
        area="servicios", decision=15, rompe=True, se_ve=False,
        que="Cualquier cuenta puede cambiar /opt/tornavira/agenda.py.",
        hacer="chmod 666 /opt/tornavira/agenda.py",
        reparar="chmod 644 /opt/tornavira/agenda.py"),
}


def elegir(azar):
    """Tres o cuatro que rompen una decisión y se ven, uno que no rompe y uno que mirar.py no ve."""
    def ids(**como):
        return [n for n, c in CAMBIOS.items() if all(c[k] == v for k, v in como.items())]

    libre = azar.choice(ids(rompe=False))
    areas = sorted({CAMBIOS[n]["area"] for n in ids(rompe=True, se_ve=True)} - {CAMBIOS[libre]["area"]})
    salen = [azar.choice([n for n in ids(rompe=True, se_ve=True) if CAMBIOS[n]["area"] == area])
             for area in azar.sample(areas, azar.choice([3, 4]))]
    salen += [libre, azar.choice(ids(se_ve=False))]
    azar.shuffle(salen)
    return salen
