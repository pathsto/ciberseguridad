#!/usr/bin/env bash
# Revisa trabajo/. «paquetes», «filtro», «baja» y «ssh» son las partes 2, 3, 4 y 5.
# Sin nada más revisa cómo tiene que quedar todo al final: paquetes, baja y ssh.
# La parte 3 no entra en ese final, porque la baja le saca una fila a la tabla. Sale con 0 solo si está todo bien.
set -euo pipefail
cd "$(dirname "$0")"
case "${1:-todo}" in
    paquetes | filtro | baja | ssh) exec python3 -I tunel.py comprobar "$1" ;;
    todo) ;;
    *) echo 'Uso: bash check.sh [paquetes | filtro | baja | ssh]' >&2; exit 2 ;;
esac
mal=0
for parte in paquetes baja ssh; do
    echo "== $parte"
    python3 -I tunel.py comprobar "$parte" || mal=1
done
exit "$mal"
