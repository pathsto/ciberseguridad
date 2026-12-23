#!/usr/bin/env bash
# bash check.sh                         revisa la ronda de trabajo/ (parte 2)
# bash check.sh servidor <tu archivo>   prueba tu servidor en 127.0.0.1 (parte 5)
set -euo pipefail
lab=$(cd "$(dirname "$0")" && pwd)
case "${1:-ronda}" in
    ronda) exec python3 -I "$lab/tcp.py" comprobar ;;
    servidor)
        [[ $# == 2 ]] || { echo 'Falta tu archivo: bash check.sh servidor ~/redes08/servidor_2.py' >&2; exit 2; }
        exec python3 -I "$lab/comprobar.py" "$2"
        ;;
    *) echo 'Uso: bash check.sh   o   bash check.sh servidor <tu archivo>' >&2; exit 2 ;;
esac
