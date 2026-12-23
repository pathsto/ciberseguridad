#!/usr/bin/env bash
# Compara trabajo/tabla.csv con la máquina, sin cambiar nada.
#   sudo bash check.sh           con las cuentas de tu máquina virtual
#   bash check.sh ejemplo        con los listados guardados en ejemplo/
set -euo pipefail
cd "$(dirname "$0")"
tabla=trabajo/tabla.csv
if [[ ! -f $tabla ]]; then
    echo "Falta $tabla: es la tabla que escribís vos. El formato está en el README." >&2
    exit 2
fi
case ${1:-} in
    ejemplo)
        exec python3 -B revisar.py "$tabla" lista.csv ejemplo/passwd.txt ejemplo/shadow.txt ejemplo/cuentas.txt
        ;;
    '')
        if [[ $(id -u) != 0 ]]; then
            echo 'Para leer el estado de las contraseñas hace falta root: sudo bash check.sh' >&2
            exit 2
        fi
        if [[ ! -f /var/lib/vivero-quintral/cuentas ]]; then
            echo 'Las cuentas del caso no están en esta máquina: sudo bash vivero.sh crear' >&2
            exit 2
        fi
        exec python3 -B revisar.py "$tabla" lista.csv <(getent passwd) <(getent shadow) /var/lib/vivero-quintral/cuentas
        ;;
    *)
        echo 'Uso: sudo bash check.sh, o bash check.sh ejemplo' >&2
        exit 2
        ;;
esac
