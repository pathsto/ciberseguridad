#!/usr/bin/env bash
# Comprueba la práctica.
#   sudo bash check.sh        en tu máquina virtual: vuelve a arrancar turnos, busca la clave y prueba la vieja
#   bash check.sh archivo     sin máquina virtual: solo lee trabajo/turnos.service
set -euo pipefail
cd "$(dirname "$0")"

if [[ ${1:-} == archivo ]]; then
    [[ -f trabajo/turnos.service ]] || { echo 'Falta trabajo/turnos.service: es el archivo que escribís vos.' >&2; exit 2; }
    exec python3 -B revisar.py archivo trabajo/turnos.service
fi
[[ $# == 0 ]] || { echo 'Uso: sudo bash check.sh, o bash check.sh archivo' >&2; exit 2; }
[[ $(id -u) == 0 ]] || { echo 'Hace falta root: sudo bash check.sh' >&2; exit 2; }
[[ -f /var/lib/vivero-10/creado ]] || { echo 'Primero corré: sudo bash vivero.sh crear' >&2; exit 2; }

# Arranca de nuevo con lo que hay en el disco: si cambiaste un archivo y no reiniciaste, se ve acá.
systemctl daemon-reload
systemctl reset-failed turnos.service 2> /dev/null || true
systemctl restart turnos.service 2> /dev/null || true
exec python3 -B revisar.py equipo
