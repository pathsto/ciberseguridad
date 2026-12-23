#!/usr/bin/env bash
# Vivero Quintral: caso ficticio. Usalo solo en una máquina virtual tuya con Debian 13.
#   sudo bash vivero.sh crear     instala los dos servicios y las carpetas del caso
#   sudo bash vivero.sh borrar    saca todo, también la cuenta «turnos»
set -euo pipefail
cd "$(dirname "$0")"
marca=/var/lib/vivero-06
programas=/opt/vivero-quintral
srv=/srv/vivero-quintral
unidades=/etc/systemd/system

falla() { echo "ERROR: $*" >&2; exit 1; }

crear() {
    [[ ! -e $marca ]] || falla 'el caso ya está creado. Para empezar de nuevo: sudo bash vivero.sh borrar'
    local ruta
    for ruta in "$programas" "$srv" /var/lib/turnos /var/lib/private/turnos \
        "$unidades"/{turnos,etiquetas}.service "$unidades/turnos.service.d"; do
        [[ ! -e $ruta && ! -L $ruta ]] || falla "ya existe $ruta y no es de este script. Si es de otra clase, usá su «borrar»."
    done
    ! getent passwd turnos > /dev/null || falla 'ya existe una cuenta «turnos» y no la toco. Si es de otra clase, usá su «borrar».'
    python3 - <<'PY' || falla 'el puerto 80 o el 8631 de 127.0.0.1 está ocupado. Mirá quién lo usa con: sudo ss -ltnp'
import socket
for puerto in (80, 8631):
    with socket.socket() as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind(("127.0.0.1", puerto))
PY
    install -d -m 755 "$marca" "$programas" "$srv" "$srv/planillas" "$srv/pagos" /var/lib/turnos
    install -d -m 1777 "$srv/comun"
    touch "$marca/creado"
    install -m 644 turnos.py etiquetas.py sonda.py "$programas"
    printf 'dia;sector;hora\nlunes;almacigos;08:00\nmiercoles;frutales;07:30\nviernes;almacigos;08:00\n' > "$srv/planillas/semana.csv"
    printf 'proveedor;importe\nficticio;1000\n' > "$srv/pagos/octubre.csv"
    printf 'Notas que deja cualquiera.\n' > "$srv/comun/notas.txt"
    chmod 644 "$srv"/*/*.*
    install -m 644 turnos.service etiquetas.service "$unidades"
    systemctl daemon-reload
    systemctl enable --quiet --now turnos.service etiquetas.service
    local quien=${SUDO_USER:-root}
    mkdir -p trabajo
    [[ -e trabajo/turnos.service ]] || cp turnos.service trabajo/turnos.service
    chown -R "$quien:" trabajo
    echo 'Listo: hay dos servicios del vivero, turnos y etiquetas. Tu copia de la unidad es trabajo/turnos.service.'
}

borrar() {
    [[ -e $marca ]] || falla 'no hay nada creado por este script.'
    systemctl disable --quiet --now turnos.service etiquetas.service 2> /dev/null || true
    systemctl unmask --quiet turnos.service etiquetas.service 2> /dev/null || true
    rm -rf "$unidades"/{turnos,etiquetas}.service "$unidades"/{turnos,etiquetas}.service.d
    systemctl daemon-reload
    systemctl reset-failed turnos.service etiquetas.service 2> /dev/null || true
    rm -rf "$programas" "$srv" /var/lib/turnos /var/lib/private/turnos
    if grep -q '^turnos:' /etc/passwd; then userdel turnos; fi
    rm -rf "$marca"
    echo 'Listo. Tus archivos siguen en trabajo/.'
}

case ${1:-} in
    crear|borrar)
        [[ $(id -u) == 0 ]] || falla 'hace falta root: sudo bash vivero.sh ...'
        [[ -f /etc/debian_version && -d /run/systemd/system ]] || falla 'esto no es un Debian con systemd: usá tu máquina virtual.'
        "$1"
        ;;
    *) sed -n '2,4s/^# \{0,1\}//p' "$0"; exit 2 ;;
esac
