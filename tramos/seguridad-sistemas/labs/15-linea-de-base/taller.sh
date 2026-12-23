#!/usr/bin/env bash
# Calesitas Tornavira: caso ficticio. Usalo solo en una máquina virtual tuya con Debian 13.
#   sudo bash taller.sh crear     arma el equipo del caso
#   sudo bash taller.sh borrar    saca lo que creó este script y los cambios al azar
set -euo pipefail
cd "$(dirname "$0")"
datos=/var/lib/tornavira-15
programas=/opt/tornavira
srv=/srv/tornavira
unidades=/etc/systemd/system
regla=/etc/sudoers.d/agenda-dardo
cron=/etc/cron.d/tornavira
ver=/usr/local/bin/ver-agenda
diario=/etc/systemd/journald.conf.d/tornavira.conf

falla() { echo "ERROR: $*" >&2; exit 1; }

crear() {
    local algo
    [[ ! -e $datos ]] || falla 'el caso ya está creado. Para empezar de nuevo: sudo bash taller.sh borrar'
    for algo in sudo python3 crontab curl; do
        command -v "$algo" > /dev/null || falla "falta $algo. Instalá lo necesario con: sudo apt install sudo python3 cron curl"
    done
    for algo in malvina dardo selva elvio agenda soporte; do
        ! getent passwd "$algo" > /dev/null || falla "ya existe una cuenta «$algo» y no la toco. Si es de otra clase, usá su «borrar»."
    done
    for algo in "$programas" "$srv" "$unidades"/{agenda,copia-agenda,avisos}.service "$unidades/copia-agenda.timer" \
        "$unidades/agenda.service.d" "$regla" "$cron" "$ver" "$diario"; do
        [[ ! -e $algo ]] || falla "ya existe $algo y no es de este script. Si es de otra clase, usá su «borrar»."
    done

    python3 -B cambiar.py libre || exit 1               # los nombres que usan los cambios al azar

    install -d -m 755 "$datos" "$programas" "$srv"
    if [[ ! -d $(dirname "$diario") ]]; then install -d -m 755 "$(dirname "$diario")"; touch "$datos/carpeta-diario"; fi
    # Las cuentas que ya entraban en este equipo: la tuya y las que tengas.
    getent passwd | cut -d: -f1 > "$datos/cuentas-previas"
    getent group sudo | cut -d: -f4 > "$datos/grupo-sudo"

    local c
    for c in 'malvina:Malvina Roca' 'dardo:Dardo Luna' 'selva:Selva Ibarra' 'elvio:Elvio Paz'; do
        useradd -m -s /bin/bash -c "${c#*:}" "${c%%:*}"
    done
    useradd --system -M -d /nonexistent -s /usr/sbin/nologin -c 'Servicio de la agenda' agenda
    # Dardo escribe su contraseña para usar sudo. Es al azar y nadie la necesita en la práctica.
    printf 'dardo:%s\n' "$(od -An -N12 -tx1 /dev/urandom | tr -d ' \n')" | chpasswd
    chage -E 2026-06-01 elvio

    clave malvina claves/malvina.pub ''
    clave dardo claves/dardo.pub ''
    clave dardo claves/dardo-vieja.pub ''
    clave selva claves/selva.pub "restrict,command=\"$ver\" "

    printf 'plaza;calesita;dia\nnorte;los cisnes;sabado\npuerto;la chica;domingo\n' > "$srv/agenda.csv"
    install -m 644 agenda.py "$programas/agenda.py"
    printf '#!/bin/sh\nexec cat %s/agenda.csv\n' "$srv" > "$ver"
    chmod 755 "$ver"
    chmod 644 "$srv/agenda.csv"
    install -m 440 unidades/agenda-dardo "$regla"
    visudo -cqf "$regla"
    install -m 644 unidades/tornavira.cron "$cron"
    install -m 644 unidades/tornavira.conf "$diario"
    install -m 644 unidades/{agenda,copia-agenda}.service unidades/copia-agenda.timer "$unidades"
    systemctl restart systemd-journald.service
    systemctl daemon-reload
    systemctl enable --quiet --now agenda.service copia-agenda.timer
    systemctl start copia-agenda.service
    echo 'Listo: el equipo del taller está armado. Lo que se decidió está en decisiones.md.'
}

# clave CUENTA ARCHIVO LIMITES: agrega una clave pública. Las partes privadas no existen más: nadie entra con ellas.
clave() {
    install -d -m 700 -o "$1" -g "$1" "/home/$1/.ssh"
    printf '%s%s\n' "$3" "$(cat "$2")" >> "/home/$1/.ssh/authorized_keys"
    chown "$1:$1" "/home/$1/.ssh/authorized_keys"
    chmod 600 "/home/$1/.ssh/authorized_keys"
}

borrar() {
    [[ -e $datos ]] || falla 'no hay nada creado por este script.'
    python3 -B cambiar.py limpiar
    systemctl disable --quiet --now copia-agenda.timer agenda.service 2> /dev/null || true
    rm -rf "$unidades"/{agenda,copia-agenda}.service "$unidades/copia-agenda.timer" "$unidades/agenda.service.d" \
        "$regla" /etc/sudoers.d/tornavira-dardo "$cron" "$ver" "$diario" "$programas" "$srv" /var/lib/copias-agenda
    systemctl daemon-reload
    systemctl reset-failed 2> /dev/null || true
    systemctl restart systemd-journald.service
    local c
    for c in malvina dardo selva elvio; do
        pkill -KILL -u "$c" 2> /dev/null || true
        if getent passwd "$c" > /dev/null; then userdel -r "$c" 2> /dev/null || falla "no pude borrar $c: cerrá sus sesiones y repetí."; fi
    done
    if getent passwd agenda > /dev/null; then userdel agenda; fi
    if [[ -e $datos/carpeta-diario ]]; then rmdir --ignore-fail-on-non-empty "$(dirname "$diario")"; fi
    rm -rf "$datos"
    echo 'Listo. Tus archivos siguen en esta carpeta.'
}

case ${1:-} in
    crear | borrar)
        [[ $(id -u) == 0 ]] || falla 'hace falta root: sudo bash taller.sh crear, o borrar'
        [[ -f /etc/debian_version && -d /run/systemd/system ]] || falla 'esto no es un Debian con systemd: usá tu máquina virtual.'
        "$1"
        ;;
    *) sed -n '2,4s/^# \{0,1\}//p' "$0"; exit 2 ;;
esac
