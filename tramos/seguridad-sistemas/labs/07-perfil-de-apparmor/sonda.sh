#!/usr/bin/env bash
# Corre sonda.py como root y con el perfil anillado-resumen, en el modo en que esté cargado.
#   sudo bash sonda.sh
set -euo pipefail
cd "$(dirname "$0")"
[[ $(id -u) == 0 ]] || { echo 'Hace falta root: sudo bash sonda.sh' >&2; exit 2; }
grep -q '^anillado-resumen (' /sys/kernel/security/apparmor/profiles \
    || { echo 'No hay ningún perfil cargado con el nombre anillado-resumen. Mirá: sudo aa-status' >&2; exit 2; }
# El texto del programa va como argumento: el perfil no tiene por qué dejar leer sonda.py.
LC_ALL=C.UTF-8 exec aa-exec -p anillado-resumen -- /usr/bin/python3 -I -c "$(cat sonda.py)"
