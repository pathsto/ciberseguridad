#!/usr/bin/env bash
# Vivero Quintral: caso ficticio. Usalo solo en una máquina virtual tuya con Debian 13.
#   sudo bash vivero.sh crear     instala los dos servicios, las cuentas y las carpetas del caso
#   sudo bash vivero.sh borrar    saca todo, también las cuentas turnos, visita y soporte, y /etc/turnos
set -euo pipefail
cd "$(dirname "$0")"
marca=/var/lib/vivero-10
programas=/opt/vivero-quintral
srv=/srv/vivero-quintral
unidades=/etc/systemd/system
cuentas=(turnos visita soporte)

falla() { echo "ERROR: $*" >&2; exit 1; }

crear() {
    [[ ! -e $marca ]] || falla 'el caso ya está creado. Para empezar de nuevo: sudo bash vivero.sh borrar'
    local ruta cuenta orden
    for orden in git curl ps runuser setpriv; do
        command -v "$orden" > /dev/null || falla "falta $orden. Instalá lo que pide la práctica: sudo apt install python3 curl git"
    done
    for ruta in "$programas" "$srv" /etc/turnos /var/lib/turnos /var/lib/private/turnos \
        "$unidades"/{turnos,humedad}.service "$unidades/turnos.service.d"; do
        [[ ! -e $ruta && ! -L $ruta ]] || falla "ya existe $ruta y no es de este script. Si es de otra clase, usá su «borrar»."
    done
    for cuenta in "${cuentas[@]}"; do
        ! getent passwd "$cuenta" > /dev/null || falla "ya existe una cuenta «$cuenta» y no la toco. Si es de otra clase, usá su «borrar»."
    done
    python3 - <<'PY' || falla 'el puerto 80 o el 8640 de 127.0.0.1 está ocupado. Mirá quién lo usa con: sudo ss -ltnp'
import socket
for puerto in (80, 8640):
    with socket.socket() as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind(("127.0.0.1", puerto))
PY
    umask 022
    install -d -m 755 "$marca" "$programas" "$srv" "$srv/planillas" "$srv/unidades"
    touch "$marca/creado"
    # Tres cuentas sin contraseña ni terminal. soporte está en el grupo que lee todo el registro del sistema.
    useradd --system --no-create-home --home-dir /nonexistent --shell /usr/sbin/nologin turnos
    useradd --system --no-create-home --home-dir /nonexistent --shell /usr/sbin/nologin visita
    useradd --system --no-create-home --home-dir /nonexistent --shell /usr/sbin/nologin --groups systemd-journal soporte
    install -m 644 turnos.py humedad.py "$programas"
    printf 'dia;sector;hora\nlunes;almacigos;08:00\nmiercoles;frutales;07:30\nviernes;almacigos;08:00\n' > "$srv/planillas/semana.csv"

    # La primera clave, k1: distinta en cada vuelta. La copia de la marca la usa solo check.sh.
    echo '{}' > "$marca/claves.json"
    python3 -B emisor.py emitir "$marca/clave-inicial" > /dev/null
    local con_clave quien=${SUDO_USER:-root}
    con_clave=$(python3 - "$marca/clave-inicial" turnos.service <<'PY'
import sys
clave, unidad = (open(ruta, encoding="utf-8").read() for ruta in sys.argv[1:])
print(unidad.replace("CLAVE-DE-HUMEDAD", clave.strip()), end="")
PY
)
    # El repositorio donde el vivero guarda sus unidades: la clave entró en un commit y salió en el siguiente.
    guardar() { git -C "$srv/unidades" add turnos.service; git -C "$srv/unidades" -c user.name=Rocío -c user.email=rocio@vivero.example commit -q -m "$1"; }
    git -c init.defaultBranch=main init -q "$srv/unidades"
    printf '%s\n' "$con_clave" > "$srv/unidades/turnos.service"; guardar 'Unidad de turnos'
    cp turnos.service "$srv/unidades/turnos.service"; guardar 'Saco la clave de la unidad'

    printf '%s\n' "$con_clave" > "$unidades/turnos.service"
    install -m 644 humedad.service "$unidades"
    systemctl daemon-reload
    systemctl enable --quiet --now humedad.service turnos.service
    curl -s -o /dev/null --retry 20 --retry-connrefused --retry-delay 1 http://127.0.0.1/ || true

    mkdir -p trabajo
    if [[ -e trabajo/turnos.service ]]; then echo 'Ya tenías trabajo/turnos.service: no lo toqué.'
    else printf '%s\n' "$con_clave" > trabajo/turnos.service; fi
    chown -R "$quien:" trabajo
    echo 'Listo: corren turnos y humedad. Tu copia de la unidad es trabajo/turnos.service.'
}

borrar() {
    [[ -e $marca ]] || falla 'no hay nada creado por este script.'
    systemctl disable --quiet --now turnos.service humedad.service 2> /dev/null || true
    rm -rf "$unidades"/{turnos,humedad}.service "$unidades"/{turnos,humedad}.service.d
    systemctl daemon-reload
    systemctl reset-failed turnos.service humedad.service 2> /dev/null || true
    rm -rf "$programas" "$srv" /etc/turnos /var/lib/turnos /var/lib/private/turnos
    local cuenta
    for cuenta in "${cuentas[@]}"; do
        if grep -q "^$cuenta:" /etc/passwd; then userdel "$cuenta"; fi
    done
    rm -rf "$marca"
    echo 'Listo. Tus archivos siguen en trabajo/. El registro del sistema conserva lo que ya anotó.'
}

case ${1:-} in
    crear|borrar)
        [[ $(id -u) == 0 ]] || falla 'hace falta root: sudo bash vivero.sh ...'
        [[ -f /etc/debian_version && -d /run/systemd/system ]] || falla 'esto no es un Debian con systemd: usá tu máquina virtual.'
        "$1"
        ;;
    *) sed -n '2,4s/^# \{0,1\}//p' "$0"; exit 2 ;;
esac
