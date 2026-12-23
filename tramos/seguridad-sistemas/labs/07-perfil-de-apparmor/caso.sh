#!/usr/bin/env bash
# Una estación de anillado de aves: caso ficticio. Usalo solo en una máquina virtual tuya con Debian 13.
#   sudo bash caso.sh crear     instala el programa y las carpetas del caso
#   sudo bash caso.sh borrar    saca todo, también el perfil anillado-resumen
set -euo pipefail
cd "$(dirname "$0")"
marca=/var/lib/anillado-07
perfil=/etc/apparmor.d/anillado-resumen
cargados=/sys/kernel/security/apparmor/profiles
carpetas=(/opt/anillado /srv/anillado /etc/anillado)

falla() { echo "ERROR: $*" >&2; exit 1; }
cargado() { grep -q '^anillado-resumen (' "$cargados"; }

crear() {
    [[ ! -e $marca ]] || falla 'el caso ya está creado. Para empezar de nuevo: sudo bash caso.sh borrar'
    local ruta
    for ruta in "${carpetas[@]}" "$perfil"; do
        [[ ! -e $ruta && ! -L $ruta ]] || falla "ya existe $ruta y no es de este script."
    done
    ! cargado || falla 'ya hay un perfil cargado con el nombre anillado-resumen y no es de este script.'
    install -d -m 755 "${carpetas[@]}" /srv/anillado/planillas /srv/anillado/informes
    install -d -m 700 /srv/anillado/nidos "$marca"
    install -m 755 resumen.py /opt/anillado/resumen.py
    printf 'codigo;nombre\nCAL;calandria\nHOR;hornero\nTIJ;tijereta\n' > /etc/anillado/especies.csv
    printf 'anillo;especie\n0001;HOR\n0002;CAL\n0003;HOR\n' > /srv/anillado/planillas/lunes.csv
    printf 'anillo;especie\n0004;TIJ\n0005;HOR\n' > /srv/anillado/planillas/martes.csv
    printf 'nido;lugar\nA;inventado 1\nB;inventado 2\nC;inventado 3\n' > /srv/anillado/nidos/ubicaciones.csv
    chmod 644 /etc/anillado/especies.csv /srv/anillado/planillas/*.csv
    chmod 600 /srv/anillado/nidos/ubicaciones.csv
    mkdir -p trabajo
    chown "${SUDO_USER:-root}:" trabajo
    echo 'Listo: el programa es /opt/anillado/resumen.py. Escribí tu perfil en trabajo/anillado-resumen.'
}

borrar() {
    [[ -e $marca ]] || falla 'no hay nada creado por este script.'
    if cargado; then printf anillado-resumen > /sys/kernel/security/apparmor/.remove; fi
    rm -rf "$perfil" "${carpetas[@]}" "$marca"
    echo 'Listo. Tus archivos siguen en trabajo/.'
}

case ${1:-} in
    crear|borrar)
        [[ $(id -u) == 0 ]] || falla 'hace falta root: sudo bash caso.sh ...'
        [[ -f /etc/debian_version ]] || falla 'esto no es un Debian: usá tu máquina virtual.'
        [[ $(cat /sys/module/apparmor/parameters/enabled 2> /dev/null) == Y ]] || falla 'el kernel no tiene AppArmor activado.'
        command -v apparmor_parser aa-status aa-exec > /dev/null || falla 'falta el paquete apparmor: sudo apt install apparmor'
        [[ -r $cargados ]] || falla "no puedo leer $cargados."
        "$1"
        ;;
    *) sed -n '2,4s/^# \{0,1\}//p' "$0"; exit 2 ;;
esac
