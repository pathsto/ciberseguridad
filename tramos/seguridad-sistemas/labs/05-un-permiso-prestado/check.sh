#!/usr/bin/env bash
# Le hace a tu regla los pedidos de la práctica. Solo lee: no instala ni ejecuta ninguno.
#   bash check.sh                   tu archivo trabajo/turnos-teo, antes de instalarlo
#   sudo bash check.sh instalada    lo que contesta sudo en esta máquina, con todas sus reglas
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C.UTF-8 PATH="$PATH:/usr/sbin:/sbin"
case ${1:-} in
    '')
        [[ -f trabajo/turnos-teo ]] || { echo 'Falta trabajo/turnos-teo: es la regla que escribís vos.' >&2; exit 2; }
        exec python3 -B revisar.py archivo trabajo/turnos-teo
        ;;
    instalada)
        [[ $(id -u) == 0 ]] || { echo 'Para preguntar por los permisos de otra cuenta hace falta root: sudo bash check.sh instalada' >&2; exit 2; }
        exec python3 -B revisar.py instalada
        ;;
    *)
        echo 'Uso: bash check.sh, o sudo bash check.sh instalada' >&2
        exit 2
        ;;
esac
