#!/usr/bin/env bash
# Exploración: qué contesta cada cosa de verdad. Después pasa a ser la prueba de la práctica.
set -uo pipefail
cd "$(dirname "$0")"
[[ ${EQUIPO_DESCARTABLE:-} == si && $(id -u) == 0 ]] || { echo 'Solo dentro del contenedor de prueba.' >&2; exit 1; }
export LC_ALL=C.UTF-8 SUDO_USER=estudiante
t() { printf '\n=== %s\n' "$*"; }
m() { echo "\$ $*"; "$@" 2>&1 || echo "(salida: $?)"; }
[[ -d /sys/kernel/security/apparmor ]] || mount -t securityfs securityfs /sys/kernel/security
marcar() { echo "marca-$1" > /dev/kmsg; }
desde() { sleep 0.3; dmesg | sed "1,/marca-$1\$/d" | grep -v 'docker-default'; sleep 5; }
cargar() { install -m 644 trabajo/anillado-resumen /etc/apparmor.d/anillado-resumen; apparmor_parser -r /etc/apparmor.d/anillado-resumen; }
t equipo; grep PRETTY /etc/os-release; uname -r; python3 --version; apparmor_parser --version; cat /etc/apparmor/parser.conf | grep -v '^#' ; ls /etc/apparmor.d/abi; cat /proc/sys/kernel/printk_ratelimit /proc/sys/kernel/printk_ratelimit_burst /proc/sys/kernel/dmesg_restrict
m bash caso.sh crear
cab() { printf 'abi <abi/4.0>,\ninclude <tunables/global>\n\nprofile anillado-resumen /opt/anillado/resumen.py%s {\n  include <abstractions/base>\n  include <abstractions/python>\n\n  /opt/anillado/resumen.py r,\n' "$1"; }
uno='  /srv/anillado/planillas/*.csv r,
  /srv/anillado/informes/resumen.txt w,
}'
t 'vacío, complain'
{ cab ' flags=(complain)'; echo '}'; } > trabajo/anillado-resumen; cat trabajo/anillado-resumen; m cargar
marcar a; m /opt/anillado/resumen.py; desde a
t 'primer perfil, complain'
{ cab ' flags=(complain)'; echo "$uno"; } > trabajo/anillado-resumen; m cargar
marcar b; m /opt/anillado/resumen.py; desde b
m aa-status; m aa-status --filter.profiles=anillado-resumen --show=profiles
m bash sonda.sh
t 'primer perfil, enforce'
{ cab ''; echo "$uno"; } > trabajo/anillado-resumen; m cargar
marcar c; m /opt/anillado/resumen.py; desde c
t 'con todo menos nidos, enforce'
bien='  /srv/anillado/planillas/ r,
  /srv/anillado/planillas/*.csv r,
  /etc/anillado/especies.csv r,
  /srv/anillado/informes/resumen.txt.nuevo rw,
  /srv/anillado/informes/resumen.txt w,
}'
{ cab ''; echo "$bien"; } > trabajo/anillado-resumen; m cargar
marcar d; m /opt/anillado/resumen.py; desde d; m cat /srv/anillado/informes/resumen.txt; m wc -l /srv/anillado/nidos/ubicaciones.csv
marcar e; m bash sonda.sh; desde e
m aa-status --filter.profiles=anillado-resumen
t 'nuevo solo w'
{ cab ''; echo "${bien/nuevo rw/nuevo w}"; } > trabajo/anillado-resumen; m cargar
marcar f; m /opt/anillado/resumen.py; desde f
t 'deny en complain'
{ cab ' flags=(complain)'; echo "${bien/\}/  deny \/srv\/anillado\/nidos\/** r,
\}}"; } > trabajo/anillado-resumen; cat trabajo/anillado-resumen; m cargar
marcar g; m /opt/anillado/resumen.py; desde g
t 'cuatro caminos'
{ cab ''; echo "$bien"; } > trabajo/anillado-resumen; m cargar
cp /opt/anillado/resumen.py /opt/anillado/copia.py; ln -s resumen.py /opt/anillado/atajo.py; ln /opt/anillado/resumen.py /opt/anillado/duro.py; mkdir /tmp/x; mv /opt/anillado/duro.py /tmp/x/
for x in resumen.py copia.py atajo.py ../../tmp/x/duro.py; do marcar h$x; m /opt/anillado/$x; desde h$x; done
marcar i; m python3 -I /opt/anillado/resumen.py; desde i
marcar j; m aa-exec -p anillado-resumen -- /opt/anillado/copia.py; desde j
t 'sin shebang de abstractions/python'
{ cab '' | grep -v abstractions/python; echo "$bien"; } > trabajo/anillado-resumen; m cargar; marcar k; m /opt/anillado/resumen.py; desde k
{ cab '' | grep -v abstractions/base; echo "$bien"; } > trabajo/anillado-resumen; m cargar; marcar k2; m /opt/anillado/resumen.py; desde k2
t 'ya corría'
cp /usr/bin/sleep /opt/anillado/espera; /opt/anillado/espera 60 & sleep 0.3; p=$!
printf 'abi <abi/4.0>,\ninclude <tunables/global>\nprofile espera /opt/anillado/espera {\n include <abstractions/base>\n /opt/anillado/espera mr,\n}\n' > /tmp/espera; apparmor_parser -r /tmp/espera; cat /proc/$p/attr/current; /opt/anillado/espera 60 & sleep 0.3; cat /proc/$!/attr/current; ps -eo pid,label,args | grep espera; m aa-status --filter.profiles=espera; kill $p $!; apparmor_parser -R /tmp/espera
t 'errores'
sed 's/^  \/etc.*r,/  \/etc\/anillado\/especies.csv r/' trabajo/anillado-resumen > /tmp/roto; m apparmor_parser -r /tmp/roto; m apparmor_parser -Q /tmp/roto
runuser -u estudiante -- bash -c 'dmesg | tail -1; aa-status; apparmor_parser -Q /tmp/roto; cat /srv/anillado/nidos/ubicaciones.csv; /opt/anillado/resumen.py'
t dueño
{ cab ''; echo "$bien"; } > trabajo/anillado-resumen; m cargar; chown estudiante /srv/anillado/planillas/lunes.csv; chmod 600 /srv/anillado/planillas/lunes.csv; ls -l /srv/anillado/planillas
marcar l; m /opt/anillado/resumen.py; desde l; m wc -l /srv/anillado/planillas/lunes.csv
m bash caso.sh borrar; m aa-status --filter.profiles=anillado
