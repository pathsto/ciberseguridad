#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica entera como root, en un contenedor descartable de Debian 13
# (lo arranca probar.sh en el CI), y falla si algo no da lo que dice la clase. No lo corras en tu máquina: carga
# perfiles en el kernel. Tiene la solución. Sigue después de una falla y al final sale con 1 si hubo alguna.
set -uo pipefail
cd "$(dirname "$0")"
[[ ${EQUIPO_DESCARTABLE:-} == si && $(id -u) == 0 ]] || { echo 'Solo dentro del contenedor de prueba.' >&2; exit 1; }
export LC_ALL=C.UTF-8 SUDO_USER=estudiante
cargados=/sys/kernel/security/apparmor/profiles
[[ -r $cargados ]] || mount -t securityfs securityfs /sys/kernel/security

titulo() { printf '\n=== %s\n' "$*"; }
: > /tmp/fallas
falla() { echo "FALLA: $*" | tee -a /tmp/fallas; }
mostrar() { echo "\$ $*"; "$@" 2>&1 || echo "(salida: $?)"; }
exigir() { [[ $2 == "$3" ]] || falla "$1: esperaba «$2» y dio «$3»"; }
# comparar ARCHIVO ORDEN... : muestra la salida y exige que sea la guardada en ejemplo/
comparar() {
    local archivo=ejemplo/$1; shift
    echo "\$ $*   -> $archivo"
    "$@" > /tmp/salida.txt 2>&1 || true
    cat /tmp/salida.txt
    diff -u "$archivo" /tmp/salida.txt || falla "$archivo no es lo que dio ahora"
}
instalar() { install -m 644 trabajo/anillado-resumen /etc/apparmor.d/anillado-resumen && apparmor_parser -r /etc/apparmor.d/anillado-resumen; }
perfil() { # perfil FLAGS REGLA... : escribe y carga
    { printf 'abi <abi/4.0>,\ninclude <tunables/global>\n\nprofile anillado-resumen /opt/anillado/resumen.py%s {\n' "${1:+ $1}"
      printf '  include <abstractions/base>\n  include <abstractions/python>\n\n  /opt/anillado/resumen.py r,\n'
      shift; printf '  %s\n' "$@"; echo '}'; } > trabajo/anillado-resumen
    cat trabajo/anillado-resumen; instalar || falla 'el perfil no cargó'
}
estado() { aa-status --filter.profiles='^anillado-resumen$' --show=profiles | grep -v 'profiles are loaded'; }
nidos() { "$@" 2>&1 | sed -n 's/^nidos: //p'; }

titulo 'El equipo'
grep PRETTY_NAME /etc/os-release; uname -r; python3 --version; apparmor_parser --version | head -n 1
echo "límite del registro: $(cat /proc/sys/kernel/printk_ratelimit_burst) cada $(cat /proc/sys/kernel/printk_ratelimit) s"

titulo '1. Sin perfil'
mostrar bash caso.sh crear
if bash caso.sh crear 2> /dev/null; then falla 'crear corrió dos veces'; fi
comparar sin-perfil.txt /opt/anillado/resumen.py
mostrar cat /srv/anillado/informes/resumen.txt
mostrar ls -l /opt/anillado/resumen.py /srv/anillado/planillas /etc/anillado
mostrar runuser -u estudiante -- cat /srv/anillado/nidos/ubicaciones.csv
mostrar cat /srv/anillado/nidos/ubicaciones.csv

carpeta='/srv/anillado/planillas/ r,'; planillas='/srv/anillado/planillas/*.csv r,'; especies='/etc/anillado/especies.csv r,'
nuevo='/srv/anillado/informes/resumen.txt.nuevo'; informe='/srv/anillado/informes/resumen.txt w,'
titulo '2. El primer perfil, en complain'
perfil 'flags=(complain)' "$planillas" "$informe"
comparar estado-complain.txt estado

titulo '3. Leer el registro, por vueltas'
comparar registro-1.txt bash registro.sh
perfil 'flags=(complain)' "$carpeta" "$planillas" "$especies" "$nuevo w," "$informe"
comparar registro-2.txt bash registro.sh
perfil 'flags=(complain)' "$carpeta" "$planillas" "$especies" "$nuevo rw," "$informe"
comparar registro-3.txt bash registro.sh
comparar sonda-complain.txt bash sonda.sh
echo '-- check con complain'; bash check.sh > /tmp/r.txt; exigir 'check con complain' 1 $?; cat /tmp/r.txt

titulo '4. Enforce'
perfil '' "$carpeta" "$planillas" "$especies" "$nuevo rw," "$informe"
comparar estado-enforce.txt estado
comparar registro-enforce.txt bash registro.sh
mostrar cat /srv/anillado/nidos/ubicaciones.csv
comparar sonda-enforce.txt bash sonda.sh
comparar check.txt bash check.sh
echo '-- el primer perfil, en enforce'
perfil '' "$planillas" "$informe"
comparar enforce-antes-de-tiempo.txt bash registro.sh
echo '-- el dueño abre el archivo a todas las cuentas y el perfil no cambia'
perfil '' "$carpeta" "$planillas" "$especies" "$nuevo rw," "$informe"
chmod 755 /srv/anillado/nidos; chmod 644 /srv/anillado/nidos/ubicaciones.csv
comparar chmod.txt /opt/anillado/resumen.py
runuser -u estudiante -- cat /srv/anillado/nidos/ubicaciones.csv > /dev/null || falla 'estudiante no lee con 644'
exigir 'con chmod 644' 'no se pudo leer (Permission denied)' "$(nidos /opt/anillado/resumen.py)"
chmod 700 /srv/anillado/nidos; chmod 600 /srv/anillado/nidos/ubicaciones.csv

titulo '5. Cuatro formas de arrancarlo'
cp /opt/anillado/resumen.py /opt/anillado/copia.py; ln -s /opt/anillado/resumen.py /opt/anillado/atajo.py
no='no se pudo leer (Permission denied)'; si='3 ubicaciones leídas'
formas() { mostrar /opt/anillado/resumen.py; mostrar /opt/anillado/atajo.py; mostrar /opt/anillado/copia.py; mostrar python3 -I /opt/anillado/resumen.py; }
comparar formas.txt formas
exigir directo "$no" "$(nidos /opt/anillado/resumen.py)"
exigir enlace "$no" "$(nidos /opt/anillado/atajo.py)"
exigir copia "$si" "$(nidos /opt/anillado/copia.py)"
exigir intérprete "$si" "$(nidos python3 -I /opt/anillado/resumen.py)"
echo '-- un patrón en la ruta'
sed 's# /opt/anillado/resumen.py {# /opt/anillado/*.py {#; s#^  /opt/anillado/resumen.py r#  /opt/anillado/*.py r#' trabajo/anillado-resumen > /etc/apparmor.d/anillado-resumen
apparmor_parser -r /etc/apparmor.d/anillado-resumen; cp /opt/anillado/copia.py /tmp/copia.py
exigir 'patrón, copia al lado' "$no" "$(nidos /opt/anillado/copia.py)"; exigir 'patrón, copia en /tmp' "$si" "$(nidos /tmp/copia.py)"
echo '-- lo que ya corría'
cp /usr/bin/sleep /opt/anillado/espera; /opt/anillado/espera 60 & antes=$!; sleep 0.2
printf 'include <tunables/global>\nprofile espera /opt/anillado/espera {\n  include <abstractions/base>\n  /opt/anillado/espera mr,\n}\n' > /tmp/espera
apparmor_parser -r /tmp/espera; /opt/anillado/espera 60 & despues=$!; sleep 0.2
mostrar ps -o label,args -p "$antes,$despues"
exigir 'ya corría' unconfined "$(cat /proc/$antes/attr/current)"; exigir 'arrancó después' 'espera (enforce)' "$(cat /proc/$despues/attr/current)"
kill "$antes" "$despues"; apparmor_parser -R /tmp/espera

titulo 'Lo que dicen las lecturas'
echo '-- deny frena también en complain, y sin renglón'
perfil 'flags=(complain)' "$carpeta" "$planillas" "$especies" "$nuevo rw," "$informe" 'deny /srv/anillado/nidos/** r,'
bash registro.sh | tee /tmp/r.txt; exigir 'deny en complain' "$no" "$(sed -n 's/^nidos: //p' /tmp/r.txt)"; exigir 'deny, renglones' 'renglones: 0' "$(tail -n 1 /tmp/r.txt)"
echo '-- root con perfil no saltea los permisos del dueño'
perfil '' "$carpeta" "$planillas" "$especies" "$nuevo rw," "$informe"
chown estudiante /srv/anillado/planillas/lunes.csv; chmod 600 /srv/anillado/planillas/lunes.csv
mostrar wc -l /srv/anillado/planillas/lunes.csv; bash registro.sh | tee /tmp/r.txt
grep -q 'capname="dac_read_search"' /tmp/r.txt || falla 'no pidió la capability'
chown root /srv/anillado/planillas/lunes.csv; chmod 644 /srv/anillado/planillas/lunes.csv

titulo '6. La mapoteca'
useradd --system --no-create-home mapoteca; useradd delia
install -d /opt/mapoteca /srv/mapoteca/originales; install -d -o mapoteca /srv/mapoteca/miniaturas /srv/mapoteca/miniaturas/siglo-xix
echo x | tee /srv/mapoteca/originales/{puerto,prestado}.tif /srv/mapoteca/donantes.csv > /dev/null
chown delia: /srv/mapoteca/originales/prestado.tif; chmod 600 /srv/mapoteca/originales/prestado.tif
cp /usr/bin/dd /opt/mapoteca/miniaturas
mapoteca() { # regla de más
    printf 'abi <abi/4.0>,\ninclude <tunables/global>\n\nprofile miniaturas /opt/mapoteca/miniaturas {\n  include <abstractions/base>\n\n  /opt/mapoteca/miniaturas mr,\n  /srv/mapoteca/originales/ r,\n  /srv/mapoteca/originales/*.tif r,\n  /srv/mapoteca/miniaturas/*.png w,\n%s}\n' "${1:+  $1
}" > /tmp/miniaturas; apparmor_parser -r /tmp/miniaturas || falla 'miniaturas no cargó'; }
mini() { runuser -u "${CUENTA:-mapoteca}" -- /opt/mapoteca/miniaturas status=none if="$1" of="$2" 2>&1 || true; }
probar_mapoteca() {
    sleep 5.5; local ultimo; ultimo=$(dmesg | tail -n 1)
    echo "puerto: $(mini /srv/mapoteca/originales/puerto.tif /srv/mapoteca/miniaturas/puerto.png)"
    echo "siglo-xix: $(mini /srv/mapoteca/originales/puerto.tif /srv/mapoteca/miniaturas/siglo-xix/muelle.png)"
    echo "prestado: $(mini /srv/mapoteca/originales/prestado.tif /srv/mapoteca/miniaturas/prestado.png)"
    echo "donantes: $(mini /srv/mapoteca/donantes.csv /dev/null)"
    sleep 0.3; dmesg | awk -v u="$ultimo" 'ya; $0 == u { ya = 1 }' | sed -nE '/profile="miniaturas/ { s/.*audit\([^)]*\): //; s/ pid=[0-9]+//; s/ (fs|o)uid=[0-9]+//g; p; }'
}
mapoteca; probar_mapoteca | tee /tmp/m.txt
exigir 'puerto anda' 'puerto: ' "$(sed -n 1p /tmp/m.txt)"
[[ $(grep -c 'Permission denied' /tmp/m.txt) == 3 ]] || falla 'mapoteca: tenían que fallar tres'
grep -q 'name="/srv/mapoteca/originales/prestado' /tmp/m.txt && falla 'prestado dejó un renglón'
grep -q 'operation="mknod".*siglo-xix/muelle.png' /tmp/m.txt || falla 'siglo-xix no dejó su renglón'
echo '-- con la regla que falta'; mapoteca '/srv/mapoteca/miniaturas/siglo-xix/*.png w,'; probar_mapoteca | tee /tmp/m.txt
exigir 'siglo-xix anda' 'siglo-xix: ' "$(sed -n 2p /tmp/m.txt)"; grep -q '^prestado:.*Permission denied' /tmp/m.txt || falla 'prestado tenía que seguir fallando'
echo '-- con la cuenta de Delia'; CUENTA=delia probar_mapoteca | tee /tmp/m.txt
grep -q 'donantes.*Permission denied' /tmp/m.txt || falla 'con Delia el perfil no valió'
echo '-- al crear, AppArmor opina antes que el dueño: con la cuenta de Delia faltan los dos permisos y hay renglón igual'
rm /srv/mapoteca/miniaturas/siglo-xix/muelle.png; mapoteca; CUENTA=delia probar_mapoteca | tee /tmp/m.txt
grep -q 'operation="mknod".*siglo-xix/muelle.png' /tmp/m.txt || falla 'crear: sin el permiso del dueño no quedó renglón'
mapoteca '/srv/mapoteca/miniaturas/siglo-xix/*.png w,'; CUENTA=delia probar_mapoteca | tee /tmp/m.txt
grep -q '^siglo-xix:.*Permission denied' /tmp/m.txt || falla 'crear: con la regla tenía que frenar el dueño'
grep -q 'operation="mknod".*siglo-xix/muelle.png' /tmp/m.txt && falla 'crear: con la regla quedó renglón'
apparmor_parser -R /tmp/miniaturas

titulo '7. Mensajes de error'
perfil '' "$carpeta" "$planillas" "$especies" "$nuevo rw," "$informe"
sed -i 's/especies.csv r,/especies.csv r/' trabajo/anillado-resumen; mostrar instalar; sed -i 's/especies.csv r$/especies.csv r,/' trabajo/anillado-resumen
mostrar runuser -u estudiante -- aa-status
mostrar runuser -u estudiante -- /opt/anillado/resumen.py

titulo '8. Perfiles válidos y con fallas, cargados de verdad'
python3 -B probar.py cargar || falla 'probar.py cargar'

titulo '9. Borrar'
mostrar bash caso.sh borrar
for ruta in /opt/anillado /srv/anillado /etc/anillado /etc/apparmor.d/anillado-resumen /var/lib/anillado-07; do [[ ! -e $ruta ]] || falla "quedó $ruta"; done
if grep '^anillado-resumen' "$cargados"; then falla 'quedó el perfil cargado'; fi
echo; [[ ! -s /tmp/fallas ]] || { echo 'No dio lo que dice la clase:'; cat /tmp/fallas; exit 1; }
echo 'La práctica entera dio lo que dice la clase.'
