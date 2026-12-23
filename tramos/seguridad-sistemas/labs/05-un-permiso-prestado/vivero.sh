#!/usr/bin/env bash
# Vivero Quintral: caso ficticio. Usalo solo en una máquina virtual tuya con Debian 13.
#   sudo bash vivero.sh crear     cuentas teo y turnos, y el servicio «turnos»
#   sudo bash vivero.sh borrar    saca lo que creó este script y la regla de la práctica
set -euo pipefail
cd "$(dirname "$0")"
marca=/var/lib/vivero-permisos          # existe solo si este script creó el caso
avisos=/srv/turnos
programa=/usr/local/lib/turnos
unidad=/etc/systemd/system/turnos.service
ayuda=/usr/local/bin/turnos-ayuda
regla=/etc/sudoers.d/turnos-teo

falla() { echo "ERROR: $*" >&2; exit 1; }
con_systemd() { [[ -d /run/systemd/system ]]; }

[[ $(id -u) == 0 ]] || falla 'hace falta root: sudo bash vivero.sh crear, o borrar'
[[ -f /etc/debian_version ]] || falla 'esto no es Debian: usá tu máquina virtual.'

crear() {
    local algo
    [[ ! -e $marca ]] || falla 'el caso ya está creado. Para empezar de nuevo: sudo bash vivero.sh borrar'
    for algo in sudo python3; do
        command -v "$algo" > /dev/null || falla "falta $algo: instalalo con apt."
    done
    for algo in teo turnos; do
        ! getent passwd "$algo" > /dev/null || falla "ya existe una cuenta «$algo» y no la toco. Usá otra máquina virtual."
        ! getent group "$algo" > /dev/null || falla "ya existe un grupo «$algo» y no lo toco. Usá otra máquina virtual."
    done
    for algo in "$avisos" "$programa" "$unidad" "$ayuda" "$regla"; do
        [[ ! -e $algo ]] || falla "ya existe $algo y no es de este script."
    done

    mkdir -m 755 "$marca"
    useradd -m -s /bin/bash -c 'Teo Maidana' teo
    useradd --system --no-create-home --home-dir /nonexistent --shell /usr/sbin/nologin turnos
    install -d -m 755 "$avisos" "$programa"
    install -m 644 turnos.py "$programa/turnos.py"
    install -m 644 turnos.service "$unidad"
    echo 'El martes no se riega el vivero sur: hay poda.' > "$avisos/avisos.txt"
    echo 'El DIA no se riega el LUGAR: MOTIVO.' > "$avisos/plantilla.txt"
    chown turnos:turnos "$avisos"/*.txt
    chmod 644 "$avisos"/*.txt
    # Para la parte 5: una copia de true, un programa que no hace nada.
    install -o root -g root -m 4755 /usr/bin/true "$ayuda"

    if con_systemd; then
        systemctl daemon-reload
        systemctl enable --quiet --now turnos.service
    else
        echo 'aviso: acá no corre systemd, así que el servicio queda sin encender.'
    fi
    echo 'Listo: cuentas teo (sin contraseña todavía) y turnos, y el servicio en http://127.0.0.1:8044/'
}

borrar() {
    [[ -e $marca ]] || falla 'no encuentro nada creado por este script.'
    rm -f "$regla"
    if con_systemd; then systemctl disable --quiet --now turnos.service || true; fi
    rm -f "$unidad" "$ayuda"
    if con_systemd; then systemctl daemon-reload; fi
    rm -rf "$avisos" "$programa"
    pkill -KILL -u teo || true
    sleep 1
    if getent passwd teo > /dev/null; then userdel -r teo 2> /dev/null || falla 'no pude borrar teo: cerrá sus sesiones y repetí.'; fi
    if getent passwd turnos > /dev/null; then userdel turnos; fi
    rmdir "$marca"
    echo 'Listo: se borró lo que creó este script, y la regla de teo.'
}

case ${1:-} in
    crear | borrar) "$1" ;;
    *) falla 'uso: sudo bash vivero.sh crear, o borrar' ;;
esac
