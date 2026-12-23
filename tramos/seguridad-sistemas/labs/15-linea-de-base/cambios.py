"""NO ABRAS ESTE ARCHIVO antes de terminar la parte 5: tiene todos los cambios posibles.

Cada cambio dice en qué área está, qué decisión toca, si la rompe, si mirar.py (con la
solución de la clase) lo ve, cómo se hace en la máquina y cómo se repara.
"""
CAMBIOS = {
    "bruno": dict(
        area="cuentas", decision=3, rompe=True, se_ve=True,
        que="La cuenta de Bruno ya no está vencida.",
        hacer="chage -E -1 bruno",
        reparar="chage -E 2026-06-01 bruno"),
    "soporte": dict(
        area="cuentas", decision=4, rompe=True, se_ve=True,
        que="Hay una cuenta nueva con terminal, soporte.",
        hacer="useradd -m -s /bin/bash -c Soporte soporte",
        reparar="userdel -r soporte"),
    "shell": dict(
        area="cuentas", decision=1, rompe=False, se_ve=True,
        que="La terminal de Irupé pasó de bash a dash.",
        hacer="usermod -s /bin/dash irupe",
        reparar="usermod -s /bin/bash irupe"),
    "regla-ancha": dict(
        area="sudo", decision=5, rompe=True, se_ve=True,
        que="La regla de Teo permite también parar turnos.",
        hacer="sed -i 's|restart turnos.service$|&, /usr/bin/systemctl stop turnos.service|' /etc/sudoers.d/turnos-teo",
        reparar="sed -i 's|, /usr/bin/systemctl stop turnos.service||' /etc/sudoers.d/turnos-teo"),
    "grupo": dict(
        area="sudo", decision=6, rompe=True, se_ve=True,
        que="Rocío está en el grupo sudo.",
        hacer="gpasswd -a rocio sudo",
        reparar="gpasswd -d rocio sudo"),
    "regla-mudada": dict(
        area="sudo", decision=5, rompe=False, se_ve=True,
        que="La regla de Teo es la misma y está en un archivo con otro nombre, vivero-teo.",
        hacer="mv /etc/sudoers.d/turnos-teo /etc/sudoers.d/vivero-teo",
        reparar="mv /etc/sudoers.d/vivero-teo /etc/sudoers.d/turnos-teo"),
    "clave-extra": dict(
        area="claves", decision=7, rompe=True, se_ve=True,
        que="La cuenta de Irupé acepta una clave más.",
        hacer="cat claves/extra-1.pub >> /home/irupe/.ssh/authorized_keys",
        reparar="sed -i \"\\|$(cut -d' ' -f2 claves/extra-1.pub)|d\" /home/irupe/.ssh/authorized_keys"),
    "sin-limites": dict(
        area="claves", decision=8, rompe=True, se_ve=True,
        que="La clave de Rocío perdió sus límites.",
        hacer="sed -i 's/^restrict.*ver-turnos\" //' /home/rocio/.ssh/authorized_keys",
        reparar="sed -i 's|^ecdsa|restrict,command=\"/usr/local/bin/ver-turnos\" &|' /home/rocio/.ssh/authorized_keys"),
    "como-root": dict(
        area="servicios", decision=9, rompe=True, se_ve=True,
        que="Un archivo agregado a la unidad hace que turnos corra como root.",
        hacer="mkdir -p /etc/systemd/system/turnos.service.d"
              " && printf '[Service]\\nUser=root\\n' > /etc/systemd/system/turnos.service.d/prueba.conf"
              " && systemctl daemon-reload && systemctl restart turnos.service",
        reparar="rm -r /etc/systemd/system/turnos.service.d"
                " && systemctl daemon-reload && systemctl restart turnos.service"),
    "avisos": dict(
        area="servicios", decision=10, rompe=True, se_ve=True,
        que="Hay un servicio propio de más, avisos.service.",
        hacer="printf '[Unit]\\nDescription=Avisos\\n\\n[Service]\\nExecStart=/usr/bin/sleep infinity\\n\\n"
              "[Install]\\nWantedBy=multi-user.target\\n' > /etc/systemd/system/avisos.service"
              " && systemctl daemon-reload && systemctl enable --quiet --now avisos.service",
        reparar="systemctl disable --quiet --now avisos.service; rm -f /etc/systemd/system/avisos.service;"
                " systemctl daemon-reload"),
    "cron-teo": dict(
        area="tareas", decision=12, rompe=True, se_ve=True,
        que="La cuenta de Teo tiene una tarea de cron cada diez minutos.",
        hacer="echo '*/10 * * * * /usr/bin/true' | crontab -u teo -",
        reparar="crontab -u teo -r"),
    "sin-copia": dict(
        area="tareas", decision=11, rompe=True, se_ve=True,
        que="El temporizador de la copia nocturna está apagado y deshabilitado.",
        hacer="systemctl disable --quiet --now copia-turnos.timer",
        reparar="systemctl enable --quiet --now copia-turnos.timer"),
    "otra-hora": dict(
        area="tareas", decision=11, rompe=False, se_ve=True,
        que="La copia nocturna pasó de las 2:30 a las 3:45.",
        hacer="sed -i 's/02:30:00/03:45:00/' /etc/systemd/system/copia-turnos.timer"
              " && systemctl daemon-reload && systemctl restart copia-turnos.timer",
        reparar="sed -i 's/03:45:00/02:30:00/' /etc/systemd/system/copia-turnos.timer"
                " && systemctl daemon-reload && systemctl restart copia-turnos.timer"),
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
        reparar="rm /etc/systemd/journald.conf.d/zz-corto.conf && systemctl restart systemd-journald.service"),
    "cron-diario": dict(
        area="tareas", decision=12, rompe=True, se_ve=False,
        que="Hay un programa nuevo en /etc/cron.daily, limpieza, que cron corre una vez por día.",
        hacer="printf '#!/bin/sh\\nexec /usr/bin/true\\n' > /etc/cron.daily/limpieza && chmod 755 /etc/cron.daily/limpieza",
        reparar="rm /etc/cron.daily/limpieza"),
    "otro-archivo": dict(
        area="claves", decision=7, rompe=True, se_ve=False,
        que="La cuenta de Teo acepta una clave más, escrita en .ssh/authorized_keys2, que sshd también lee.",
        hacer="install -m 600 -o teo -g teo claves/extra-2.pub /home/teo/.ssh/authorized_keys2",
        reparar="rm /home/teo/.ssh/authorized_keys2"),
    "programa-abierto": dict(
        area="servicios", decision=15, rompe=True, se_ve=False,
        que="Cualquier cuenta puede cambiar /opt/vivero-quintral/turnos.py.",
        hacer="chmod 666 /opt/vivero-quintral/turnos.py",
        reparar="chmod 644 /opt/vivero-quintral/turnos.py"),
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
