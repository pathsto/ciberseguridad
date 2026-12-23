#!/usr/bin/env bash
# Comprueba tu trabajo. No cambia nada.
#   bash check.sh                tu mirar.py, contra fotos con un cambio cada una (partes 2 a 4)
#   sudo bash check.sh equipo    las quince decisiones, en tu máquina virtual (después de ver la respuesta)
#   bash check.sh foto           las quince decisiones, en trabajo/foto.json
set -euo pipefail
cd "$(dirname "$0")"
case ${1:-} in
    '') exec python3 -B revisar.py script ;;
    equipo)
        if [[ $(id -u) != 0 ]]; then echo 'Hace falta root para mirarlo todo: sudo bash check.sh equipo' >&2; exit 2; fi
        if [[ ! -d /var/lib/tornavira-15 ]]; then echo 'El equipo del taller no está armado: sudo bash taller.sh crear' >&2; exit 2; fi
        exec python3 -B revisar.py decisiones
        ;;
    foto)
        if [[ ! -f trabajo/foto.json ]]; then echo 'Todavía no hay una foto en trabajo/: python3 cambiar.py --foto' >&2; exit 2; fi
        exec python3 -B revisar.py decisiones --foto trabajo/foto.json
        ;;
    *) sed -n '2,5s/^# \{0,1\}//p' "$0"; exit 2 ;;
esac
