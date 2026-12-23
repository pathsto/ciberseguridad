#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica entera como root, en un contenedor descartable de Debian 13 con systemd
# (lo arranca probar.sh en el CI), y falla si algo no da lo que dice la clase. No lo corras en tu máquina.
# Sigue después de una falla, para mostrarlas todas juntas, y al final sale con 1 si hubo alguna.
set -uo pipefail
cd "$(dirname "$0")"
[[ ${EQUIPO_DESCARTABLE:-} == si && $(id -u) == 0 ]] || { echo 'Solo dentro del contenedor de prueba.' >&2; exit 1; }
export LC_ALL=C.UTF-8 SYSTEMD_PAGER=cat SYSTEMD_COLORS=0 COLUMNS=140 SUDO_USER=estudiante

titulo() { printf '\n=== %s\n' "$*"; }
falla() { echo "FALLA: $*" | tee -a /tmp/fallas; }
: > /tmp/fallas
mostrar() { echo "\$ $*"; "$@" 2>&1 || echo "(salida: $?)"; }
exigir() { [[ $2 == "$3" ]] || falla "$1: esperaba «$2» y dio «$3»"; }
unidad=/etc/systemd/system/turnos.service
aplicar() { install -m 644 trabajo/turnos.service "$unidad"; systemctl daemon-reload; systemctl reset-failed turnos 2> /dev/null || true; systemctl restart turnos; }
# «restart» vuelve apenas lanza el programa: si después falla, hay que mirarlo aparte.
corre() { sleep 1; systemctl is-active --quiet turnos; }
codigo() { curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1/ || true; }
# El pedido de la práctica, pegado a «restart»: insiste si el puerto todavía no abrió, y también ante un 500.
insistir() { # insistir CÓDIGO-HTTP o «no corre»
    echo '-- el curl de la práctica, sin esperar'
    curl -i --retry 5 --retry-delay 1 --retry-connrefused http://127.0.0.1/ > /tmp/pedido.txt 2> /tmp/avisos.txt
    local dio=$?
    grep -E '^(curl|Warning)' /tmp/avisos.txt; grep '^HTTP' /tmp/pedido.txt
    if [[ $1 == 'no corre' ]]; then exigir 'curl no se pudo conectar' 7 "$dio"; grep -q 'Failed to connect' /tmp/avisos.txt || falla 'curl no dijo Failed to connect'
    else exigir 'última respuesta' "$1" "$(awk '/^HTTP/ {c = $2} END {print c}' /tmp/pedido.txt)"; fi
    [[ $1 != 500 ]] || (($(grep -c '^HTTP' /tmp/pedido.txt) > 1)) || falla 'el 500 no salió repetido'
}
puntaje() { systemd-analyze security --no-pager turnos.service | tail -n 1; }
agregar() { sed -i "/^ExecStart=/i $1" trabajo/turnos.service; }
n=0
# paso TÍTULO CÓDIGO-HTTP PRUEBA... : las pruebas que tienen que cambiar respecto del paso anterior
paso() {
    titulo "paso $n: $1"
    local http=$2; shift 2
    sed -n '/^\[Service\]/,/^$/p' trabajo/turnos.service
    aplicar && echo '(restart no mostró ningún error)'
    insistir "$http"
    if corre; then exigir 'pedido' "$http" "$(codigo)"; echo "contesta: $http"
    else exigir 'no corre' "$http" 'no corre'; mostrar systemctl status turnos --no-pager; fi
    [[ $http != 500 ]] || journalctl -u turnos -n 3 -o cat --no-pager
    bash sonda.sh > "/tmp/paso-$n.txt"
    cat "/tmp/paso-$n.txt"
    puntaje | tee "/tmp/puntaje-$n.txt"
    if ((n)); then
        echo "-- diff con el paso anterior"; diff "/tmp/paso-$((n - 1)).txt" "/tmp/paso-$n.txt" || true
        exigir 'qué cambió' "$*" "$(diff "/tmp/paso-$((n - 1)).txt" "/tmp/paso-$n.txt" | sed -n 's/^> \(en uso\|[a-z-]*\).*/\1/p' | paste -sd' ')"
    fi
    n=$((n + 1))
}

titulo 'El equipo'
grep PRETTY_NAME /etc/os-release; systemctl --version | head -n 1; python3 --version; uname -r
exigir 'puertos privilegiados' 1024 "$(cat /proc/sys/net/ipv4/ip_unprivileged_port_start)"

titulo '1. Los servicios'
mostrar bash vivero.sh crear
if bash vivero.sh crear 2> /dev/null; then falla 'crear corrió dos veces'; fi
mostrar systemctl list-units --type=service --state=running --no-pager
mostrar systemctl list-unit-files --type=service --state=enabled --no-pager
mostrar systemctl cat etiquetas
mostrar systemctl status etiquetas --no-pager
mostrar ss -ltnp
mostrar systemctl list-dependencies --reverse etiquetas --no-pager
mostrar journalctl -u etiquetas --no-pager -o cat
echo '-- stop solo'; mostrar systemctl stop etiquetas; mostrar systemctl is-active etiquetas; mostrar systemctl is-enabled etiquetas
exigir 'stop no deshabilita' enabled "$(systemctl is-enabled etiquetas)"
systemctl start etiquetas
echo '-- disable solo'; mostrar systemctl disable etiquetas; mostrar systemctl is-active etiquetas; mostrar systemctl is-enabled etiquetas
exigir 'disable no para' active "$(systemctl is-active etiquetas)"
systemctl enable --quiet etiquetas
if bash check.sh > /tmp/inicio.txt; then falla 'check aceptó el estado inicial'; fi; cat /tmp/inicio.txt
echo '-- disable --now'; mostrar systemctl disable --now etiquetas; mostrar systemctl is-active etiquetas; mostrar systemctl is-enabled etiquetas
mostrar ss -ltnp

titulo '2. El punto de partida'
mostrar curl -i http://127.0.0.1/
mostrar ps -o user,pid,args -C python3
mostrar ls -l /var/lib/turnos
mostrar cat /var/lib/turnos/consultas.txt
paso 'como llegó' 200
if grep -q ' no  ' /tmp/paso-0.txt; then falla 'root no pudo algo'; fi

titulo '3. Un cambio por vez'
useradd --system --no-create-home --home-dir /nonexistent --shell /usr/sbin/nologin turnos
agregar 'User=turnos'
paso 'User=turnos' 'no corre' cuenta 'en uso' escribir-estado puerto-bajo leer-shadow escribir-etc
agregar 'AmbientCapabilities=CAP_NET_BIND_SERVICE'
paso 'AmbientCapabilities' 500 'en uso' puerto-bajo
mostrar curl -i http://127.0.0.1/
agregar 'StateDirectory=turnos'
paso 'StateDirectory' 200 escribir-estado
mostrar ls -ld /var/lib/turnos; mostrar ls -l /var/lib/turnos
agregar 'CapabilityBoundingSet=CAP_NET_BIND_SERVICE'
paso 'CapabilityBoundingSet' 200 techo
agregar 'NoNewPrivileges=yes'
paso 'NoNewPrivileges' 200 subir-a-root
agregar 'ProtectSystem=strict'
# El de /etc ya fallaba por los permisos: ahora falla antes, por el solo lectura.
paso 'ProtectSystem' 200 escribir-etc escribir-comun
agregar 'PrivateTmp=yes'
paso 'PrivateTmp' 200 ver-tmp-ajeno
agregar 'InaccessiblePaths=/srv/vivero-quintral/pagos'
paso 'InaccessiblePaths' 200 leer-pagos
mostrar systemd-analyze security --no-pager turnos.service
echo '$ ls -l /etc'; ls -l /etc | grep -E ' (debian_version|gshadow|hostname)$'
puede=$(for f in debian_version hostname gshadow; do if runuser -u turnos -- cat "/etc/$f" > /dev/null 2>&1; then echo sí; else echo no; fi; done | paste -sd' ')
exigir 'qué lee la cuenta turnos en /etc' 'sí sí no' "$puede"
cp trabajo/turnos.service /tmp/referencia.service
mostrar bash check.sh; bash check.sh > /dev/null || falla 'check rechazó la referencia'
agregar 'ProtectHome=yes'
paso 'ProtectHome' 200 ver-home
bash check.sh > /dev/null || falla 'check rechazó la referencia con ProtectHome'
mostrar ps -o user,pid,args -C python3
mostrar curl -i http://127.0.0.1/

titulo '4. El puntaje no es la prueba'
cp /tmp/referencia.service trabajo/turnos.service; aplicar; puntaje
agregar 'ReadWritePaths=/srv/vivero-quintral/comun'; aplicar; puntaje; bash sonda.sh | grep escribir-comun
mostrar bash check.sh

titulo '5. Una ruta mal escrita'
sed 's#/pagos#/pago#' /tmp/referencia.service > trabajo/turnos.service
aplicar || true; if corre; then falla 'arrancó con una ruta que no existe'; fi
mostrar systemctl status turnos --no-pager
sed 's#=/srv/vivero-quintral/pagos#=-/srv/vivero-quintral/pago#' /tmp/referencia.service > trabajo/turnos.service
aplicar; corre || falla 'no arrancó con la ruta precedida de un guion'
grep Inaccessible trabajo/turnos.service; mostrar systemctl is-active turnos; bash sonda.sh | grep leer-pagos

titulo '6. Sin daemon-reload'
cp /tmp/referencia.service trabajo/turnos.service; aplicar
sleep 1; echo '# un cambio' >> "$unidad"; mostrar systemctl restart turnos

titulo '7. Otras unidades válidas'
base() { printf '[Service]\nExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py\nAmbientCapabilities=CAP_NET_BIND_SERVICE\nCapabilityBoundingSet=CAP_NET_BIND_SERVICE\n'; }
aceptar() { cat > trabajo/turnos.service; aplicar 2> /dev/null < /dev/null || true; bash check.sh > /tmp/r.txt 2>&1 || { cat trabajo/turnos.service /tmp/r.txt; falla "check rechazó: $1"; }; echo "aceptada: $1"; }
{ base; printf 'User=turnos\nNoNewPrivileges=yes\nProtectSystem=strict\nReadWritePaths=/var/lib/turnos\nPrivateTmp=disconnected\nTemporaryFileSystem=/srv/vivero-quintral/pagos\n'; } | aceptar 'ReadWritePaths y TemporaryFileSystem'
{ base; printf 'User=turnos\nNoNewPrivileges=yes\nProtectSystem=strict\nStateDirectory=turnos\nPrivateTmp=yes\nTemporaryFileSystem=/srv\nBindReadOnlyPaths=/srv/vivero-quintral/planillas\n'; } | aceptar 'solo la planilla a la vista'
systemctl stop turnos; userdel turnos || falla 'no se pudo borrar la cuenta turnos'
{ base; printf 'DynamicUser=yes\nStateDirectory=turnos\nInaccessiblePaths=/srv/vivero-quintral/pagos\n'; } | aceptar 'DynamicUser'
if grep -q '^turnos:' /etc/passwd; then falla 'DynamicUser se probó con la cuenta fija'; fi
bash sonda.sh | tee /tmp/dinamica.txt; mostrar ls -ld /var/lib/turnos
exigir 'la sonda usa la cuenta del servicio' turnos "$(awk '/^cuenta/ {print $2}' /tmp/dinamica.txt)"
exigir 'turnos contesta después de la sonda' 200 "$(codigo)"

titulo '8. Unidades a las que les falta algo'
bash vivero.sh borrar; rm -f trabajo/turnos.service; bash vivero.sh crear; systemctl disable --now etiquetas 2> /dev/null
useradd --system --no-create-home --home-dir /nonexistent --shell /usr/sbin/nologin turnos
rechazar() {
    aplicar 2> /dev/null || true
    if bash check.sh > /tmp/r.txt 2>&1; then cat trabajo/turnos.service; falla "check aceptó: $1"; fi
    grep -q -- "$2" /tmp/r.txt || { cat /tmp/r.txt; falla "check rechazó «$1» por otra cosa"; }
    exigir "cuántos avisos con $1" "$3" "$(grep -c '^REVISAR' /tmp/r.txt)"
    echo "rechazada: $1"
}
sin() { grep -v "^$1" /tmp/referencia.service > trabajo/turnos.service; }
sin NoNewPrivileges; rechazar 'sin NoNewPrivileges' 'setuid' 1
sin ProtectSystem; rechazar 'sin ProtectSystem' 'comun' 1
sin PrivateTmp; rechazar 'sin PrivateTmp' '/tmp' 1
sin InaccessiblePaths; rechazar 'sin InaccessiblePaths' 'pagos' 1
sin CapabilityBoundingSet; rechazar 'sin CapabilityBoundingSet' 'techo' 1
sin AmbientCapabilities; rechazar 'sin AmbientCapabilities' 'no contesta' 2
sin User; rechazar 'sin User' 'corre como root' 3
sed 's/^ProtectSystem=strict/ProtectSystem=full/' /tmp/referencia.service > trabajo/turnos.service; rechazar 'ProtectSystem=full' 'comun' 1
sed 's#^InaccessiblePaths=.*#InaccessiblePaths=/srv/vivero-quintral#' /tmp/referencia.service > trabajo/turnos.service; rechazar 'tapa todo' 'contesta 500' 2
sed 's#^InaccessiblePaths=.*#&/octubre.csv#' /tmp/referencia.service > trabajo/turnos.service; rechazar 'tapa un archivo' 'pagos' 1
sed 's#^StateDirectory=.*#&\nReadWritePaths=/var#' /tmp/referencia.service > trabajo/turnos.service; rechazar 'ReadWritePaths=/var' 'abre más' 1
sed 's/^User=.*/User=nobody/' /tmp/referencia.service > trabajo/turnos.service; rechazar 'User=nobody' 'cuenta propia' 1
sed 's/^ExecStart=/&+/' /tmp/referencia.service > trabajo/turnos.service; rechazar 'ExecStart=+' 'como root' 1
exigir 'con + corre como root' root "$(ps -o user= -p "$(systemctl show -P MainPID turnos)")"
cp /tmp/referencia.service trabajo/turnos.service; aplicar; systemctl start etiquetas; rechazar 'etiquetas corriendo' 'sigue corriendo' 1
systemctl stop etiquetas; systemctl enable --quiet etiquetas; rechazar 'etiquetas habilitada' 'volver a arrancar' 1
systemctl disable --quiet etiquetas; bash check.sh > /dev/null || falla 'check rechazó la referencia al final'

titulo '9. El caso de las mareas'
useradd -m estacion; chmod 755 /home/estacion
useradd --system --no-create-home --home-dir /nonexistent --shell /usr/sbin/nologin mareas
install -d -m 755 /srv/mareas/contratos /home/estacion/lecturas; install -d -o mareas /srv/mareas/informes
echo 1 | tee /home/estacion/lecturas/hoy.csv /tmp/viento.csv /srv/mareas/contratos/a.txt > /dev/null
cat > /opt/mareas.py <<'PY'
import socket
def ver(que, f):
    try: f(); print(que, "sí")
    except OSError as e: print(que, "no", e.strerror)
def puerto():
    with socket.socket() as s: s.bind(("127.0.0.1", 8080))
ver("puerto 8080", puerto)
ver("leer lecturas", lambda: open("/home/estacion/lecturas/hoy.csv").read())
ver("leer viento", lambda: open("/tmp/viento.csv").read())
ver("escribir informes", lambda: open("/srv/mareas/informes/hoy.txt", "w").write("1"))
ver("leer contratos", lambda: open("/srv/mareas/contratos/a.txt").read())
print([l for l in open("/proc/self/status") if l.startswith("CapBnd")][0].strip())
PY
mareas() {
    { echo '[Service]'; cat; printf 'Type=oneshot\nStandardOutput=truncate:/run/mareas.txt\nExecStart=/usr/bin/python3 /opt/mareas.py\n'; } > /run/systemd/system/mareas.service
    systemctl daemon-reload; systemctl start mareas || falla 'mareas no corrió'; cat /run/mareas.txt
}
echo '-- copiada'
mareas <<'FIN'
User=mareas
AmbientCapabilities=CAP_NET_BIND_SERVICE
CapabilityBoundingSet=CAP_NET_BIND_SERVICE
NoNewPrivileges=yes
ProtectSystem=strict
ProtectHome=yes
PrivateTmp=yes
InaccessiblePaths=-/srv/mareas/contrato
FIN
exigir 'mareas copiada' 'sí no no no sí' "$(awk '/^(puerto|leer|escribir)/ {print $3}' /run/mareas.txt | paste -sd' ')"
echo '-- corregida'
mareas <<'FIN'
User=mareas
CapabilityBoundingSet=
NoNewPrivileges=yes
ProtectSystem=strict
ReadWritePaths=/srv/mareas/informes
ProtectHome=tmpfs
BindReadOnlyPaths=/home/estacion/lecturas
InaccessiblePaths=/srv/mareas/contratos
FIN
exigir 'mareas corregida' 'sí sí sí sí no' "$(awk '/^(puerto|leer|escribir)/ {print $3}' /run/mareas.txt | paste -sd' ')"
rm /run/systemd/system/mareas.service

titulo '10. Borrar'
mostrar bash vivero.sh borrar
for ruta in /opt/vivero-quintral /srv/vivero-quintral /var/lib/turnos /var/lib/vivero-06 "$unidad" /run/systemd/system/turnos-sonda.service /tmp/aviso-de-otro-programa.txt; do
    [[ ! -e $ruta && ! -L $ruta ]] || falla "quedó $ruta"
done
if getent passwd turnos > /dev/null; then falla 'quedó la cuenta turnos'; fi
echo; [[ ! -s /tmp/fallas ]] || { echo 'No dio lo que dice la clase:'; cat /tmp/fallas; exit 1; }
echo 'La práctica entera dio lo que dice la clase.'
