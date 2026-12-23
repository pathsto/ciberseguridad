#!/usr/bin/env bash
# Corre el programa una vez y muestra los renglones que el kernel agregó sobre el perfil anillado-resumen.
#   sudo bash registro.sh
# De cada renglón saca la fecha y el número de proceso, que cambian en cada corrida.
set -euo pipefail
[[ $(id -u) == 0 ]] || { echo 'Hace falta root: sudo bash registro.sh' >&2; exit 2; }
if pidof auditd > /dev/null; then
    echo 'Esta máquina tiene auditd: los renglones van a /var/log/audit/audit.log y no al registro del kernel.' >&2
    exit 2
fi
# El kernel escribe hasta 10 mensajes de este tipo cada 5 segundos. La espera es para empezar con la cuenta en cero.
sleep 6
ultimo=$(dmesg | tail -n 1)
echo '-- el programa'
LC_ALL=C.UTF-8 /opt/anillado/resumen.py || echo "(salió con $?)"
sleep 0.5
echo '-- el registro del kernel'
dmesg | awk -v ultimo="$ultimo" '{ todo = todo $0 "\n" } $0 == ultimo { todo = "" } END { printf "%s", todo }' \
    | sed -nE '/profile="anillado-resumen/ { s/.*audit\([^)]*\): //; s/ pid=[0-9]+//; p; }' \
    | awk '{ print } END { print "renglones: " NR }'
