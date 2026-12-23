#!/usr/bin/env bash
# Vivero Quintral: caso ficticio. Usalo solo en una máquina virtual tuya con Debian 13.
#   sudo bash vivero.sh crear     arma el equipo del caso
#   sudo bash vivero.sh borrar    saca lo que creó este script y los cambios al azar
set -euo pipefail
cd "$(dirname "$0")"
datos=/var/lib/vivero-15
programas=/opt/vivero-quintral
srv=/srv/vivero-quintral
unidades=/etc/systemd/system
regla=/etc/sudoers.d/turnos-teo
cron=/etc/cron.d/vivero-quintral
ver=/usr/local/bin/ver-turnos
diario=/etc/systemd/journald.conf.d/vivero.conf

falla() { echo "ERROR: $*" >&2; exit 1; }

crear() {
    local algo
    [[ ! -e $datos ]] || falla 'el caso ya está creado. Para empezar de nuevo: sudo bash vivero.sh borrar'
    for algo in sudo python3 crontab curl; do
        command -v "$algo" > /dev/null || falla "falta $algo. Instalá lo necesario con: sudo apt install sudo python3 cron curl"
    done
    for algo in irupe teo rocio bruno turnos soporte; do
        ! getent passwd "$algo" > /dev/null || falla "ya existe una cuenta «$algo» y no la toco. Si es de otra clase, usá su «borrar»."
    done
    for algo in "$programas" "$srv" "$unidades"/{turnos,copia-turnos,avisos}.service "$unidades/copia-turnos.timer" \
        "$unidades/turnos.service.d" "$regla" "$cron" "$ver" "$diario"; do
        [[ ! -e $algo ]] || falla "ya existe $algo y no es de este script. Si es de otra clase, usá su «borrar»."
    done

    install -d -m 755 "$datos" "$programas" "$srv" "$(dirname "$diario")"
    # Las cuentas que ya entraban en este equipo: la tuya y las que tengas.
    getent passwd | cut -d: -f1 > "$datos/cuentas-previas"
    getent group sudo | cut -d: -f4 > "$datos/grupo-sudo"

    local c
    for c in 'irupe:Irupé Sosa' 'teo:Teo Maidana' 'rocio:Rocío Vidal' 'bruno:Bruno Ledesma'; do
        useradd -m -s /bin/bash -c "${c#*:}" "${c%%:*}"
    done
    useradd --system -M -d /nonexistent -s /usr/sbin/nologin -c 'Servicio de turnos' turnos
    # Teo escribe su contraseña para usar sudo. Es al azar y nadie la necesita en la práctica.
    printf 'teo:%s\n' "$(od -An -N12 -tx1 /dev/urandom | tr -d ' \n')" | chpasswd
    chage -E 2026-06-01 bruno

    clave irupe claves/irupe.pub ''
    clave teo claves/teo.pub ''
    clave teo claves/teo-vieja.pub ''
    clave rocio claves/rocio.pub "restrict,command=\"$ver\" "

    printf 'dia;sector;hora\nlunes;almacigos;08:00\nmiercoles;frutales;07:30\n' > "$srv/turnos.csv"
    install -m 644 turnos.py "$programas/turnos.py"
    printf '#!/bin/sh\nexec cat %s/turnos.csv\n' "$srv" > "$ver"
    chmod 755 "$ver"
    chmod 644 "$srv/turnos.csv"
    install -m 440 unidades/turnos-teo "$regla"
    visudo -cqf "$regla"
    install -m 644 unidades/vivero-quintral.cron "$cron"
    install -m 644 unidades/vivero.conf "$diario"
    install -m 644 unidades/{turnos,copia-turnos}.service unidades/copia-turnos.timer "$unidades"
    systemctl restart systemd-journald.service
    systemctl daemon-reload
    systemctl enable --quiet --now turnos.service copia-turnos.timer
    systemctl start copia-turnos.service
    echo 'Listo: el equipo del vivero está armado. Lo que se decidió está en decisiones.md.'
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
    systemctl disable --quiet --now copia-turnos.timer turnos.service 2> /dev/null || true
    rm -rf "$unidades"/{turnos,copia-turnos}.service "$unidades/copia-turnos.timer" "$unidades/turnos.service.d" \
        "$regla" /etc/sudoers.d/vivero-teo "$cron" "$ver" "$diario" "$programas" "$srv" /var/lib/copias-turnos
    systemctl daemon-reload
    systemctl reset-failed 2> /dev/null || true
    systemctl restart systemd-journald.service
    local c
    for c in irupe teo rocio bruno; do
        pkill -KILL -u "$c" 2> /dev/null || true
        if getent passwd "$c" > /dev/null; then userdel -r "$c" 2> /dev/null || falla "no pude borrar $c: cerrá sus sesiones y repetí."; fi
    done
    if getent passwd turnos > /dev/null; then userdel turnos; fi
    rm -rf "$datos"
    echo 'Listo. Tus archivos siguen en esta carpeta.'
}

case ${1:-} in
    crear | borrar)
        [[ $(id -u) == 0 ]] || falla 'hace falta root: sudo bash vivero.sh crear, o borrar'
        [[ -f /etc/debian_version && -d /run/systemd/system ]] || falla 'esto no es un Debian con systemd: usá tu máquina virtual.'
        "$1"
        ;;
    *) sed -n '2,4s/^# \{0,1\}//p' "$0"; exit 2 ;;
esac
