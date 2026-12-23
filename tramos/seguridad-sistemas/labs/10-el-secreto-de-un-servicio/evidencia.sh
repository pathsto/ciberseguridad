#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica entera como root, en un contenedor descartable de Debian 13 con systemd
# (lo arranca probar.sh en el CI), y falla si algo no da lo que dice la clase. No lo corras en tu máquina.
# Sigue después de una falla, para mostrarlas todas juntas, y al final sale con 1 si hubo alguna.
set -uo pipefail
cd "$(dirname "$0")"
[[ ${EQUIPO_DESCARTABLE:-} == si && $(id -u) == 0 ]] || { echo 'Solo dentro del contenedor de prueba.' >&2; exit 1; }
export LC_ALL=C.UTF-8 SYSTEMD_PAGER=cat PAGER=cat GIT_PAGER=cat SYSTEMD_COLORS=0 COLUMNS=140 SUDO_USER=estudiante PYTHONDONTWRITEBYTECODE=1

titulo() { printf '\n=== %s\n' "$*"; }
: > /tmp/fallas
falla() { echo "FALLA: $*" | tee -a /tmp/fallas; }
mostrar() { echo "\$ $*"; "$@" 2>&1 || echo "(salida: $?)"; }
exigir() { [[ $2 == "$3" ]] || falla "$1: esperaba «$2» y dio «$3»"; }
unidad=/etc/systemd/system/turnos.service
clave=/etc/turnos/clave-humedad
aplicar() { install -m 644 trabajo/turnos.service "$unidad"; reiniciar; }
reiniciar() { systemctl daemon-reload; systemctl reset-failed turnos 2> /dev/null || true; systemctl restart turnos; sleep 1; }
codigo() { curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1/ || true; }
# Como en la práctica: el pedido va pegado a «restart», sin esperar.
instalar() {
    install -m 644 trabajo/turnos.service "$unidad"; systemctl daemon-reload; systemctl restart turnos
    curl -i --retry 5 --retry-delay 1 --retry-connrefused http://127.0.0.1/ > /tmp/pedido.txt 2> /tmp/avisos.txt || falla "$1: curl salió con $?"
    echo "-- $1, con el pedido pegado a restart"; grep -E '^(curl|Warning)' /tmp/avisos.txt; grep '^HTTP' /tmp/pedido.txt
    exigir "$1" 200 "$(awk '/^HTTP/ {c = $2} END {print c}' /tmp/pedido.txt)"
}
ultima() { journalctl --sync; journalctl -u humedad -n 1 -o cat --no-pager; }
# fila LUGAR VISITA SOPORTE TURNOS ROOT: lo que tiene que decir ese renglón de la última búsqueda
buscar() { echo '$ python3 buscar.py'; python3 buscar.py | tee /tmp/tabla.txt; }
fila() { local l=$1; shift; exigir "$l" "$*" "$(awk -v l="$l" '$1 == l {$1 = ""; print substr($0, 2)}' /tmp/tabla.txt)"; }

# Al arrancar en una máquina, systemd deja compartidos los montajes; en un contenedor no lo hace, y sin eso las
# credenciales no llegan al servicio.
mount --make-rshared /

titulo 'El equipo'
grep PRETTY_NAME /etc/os-release; systemctl --version | head -n 1; python3 --version; git --version; uname -r

titulo '1. Crear'
mostrar bash vivero.sh crear
if bash vivero.sh crear 2> /dev/null; then falla 'crear corrió dos veces'; fi
mostrar curl -si http://127.0.0.1/
exigir 'contesta' 200 "$(codigo)"
exigir 'dueño de la copia' estudiante "$(stat -c %U trabajo/turnos.service)"

titulo '2. La clave en los argumentos, a mano'
visita() { echo "\$ sudo -u visita $*"; runuser -u visita -- "$@" 2>&1 || echo "(salida: $?)"; }
pid=$(systemctl show -P MainPID turnos)
visita ps -ww -o user,args -p "$pid"
visita cat "/proc/$pid/environ"
visita systemctl cat turnos
visita systemctl show turnos -p ExecStart -p Environment
visita journalctl -u turnos -n 3 -o cat --no-pager
mostrar journalctl -u turnos -n 3 -o cat --no-pager
mostrar id soporte
mostrar git -C /srv/vivero-quintral/unidades log --oneline
mostrar git -C /srv/vivero-quintral/unidades show HEAD:turnos.service
mostrar git -C /srv/vivero-quintral/unidades log -p -S viv_
buscar
fila argumentos k1 k1 k1 k1; fila entorno no no no no; fila unidad k1 k1 k1 k1; fila systemd k1 k1 k1 k1
fila registro no k1 no k1; fila historial k1 k1 k1 k1; fila archivo no no no no; fila credencial no no no no
if bash check.sh > /tmp/r.txt; then falla 'check aceptó el estado inicial'; fi; cat /tmp/r.txt

titulo '3. La clave en el entorno'
cp trabajo/turnos.service /tmp/inicial.service
valor=$(tr -d '\n' < /var/lib/vivero-10/clave-inicial)
sed "s/ --clave $valor//; /^ExecStart=/i Environment=TURNOS_CLAVE=$valor" /tmp/inicial.service > trabajo/turnos.service
sed -n '/^\[Service\]/,/^$/p' trabajo/turnos.service
instalar 'entorno'; exigir 'contesta con el entorno' 200 "$(codigo)"
visita systemctl show turnos -p ExecStart -p Environment
buscar
fila argumentos no no no no; fila entorno no no k1 k1; fila unidad k1 k1 k1 k1; fila systemd k1 k1 k1 k1
echo '-- con la unidad cerrada a los demás (chmod 600)'
chmod 600 "$unidad"; reiniciar; buscar
fila unidad no no no k1; fila systemd k1 k1 k1 k1
echo '-- con un EnvironmentFile que lee solo root'
printf 'TURNOS_CLAVE=%s\n' "$valor" > /tmp/entorno; chmod 600 /tmp/entorno
sed "s/ --clave $valor//; /^ExecStart=/i EnvironmentFile=/run/entorno-de-prueba" /tmp/inicial.service > trabajo/turnos.service
install -m 600 /tmp/entorno /run/entorno-de-prueba; aplicar; buscar
fila entorno no no k1 k1; fila unidad no no no no; fila systemd no no no no

titulo '4. La clave con LoadCredential'
install -d -m 700 /etc/turnos
install -m 600 /dev/null "$clave"; printf '%s\n' "$valor" > "$clave"
mostrar ls -l /etc/turnos
carga="LoadCredential=clave-humedad:$clave"
echo '-- con --detalle todavía puesto'
sed "s/ --clave $valor//; /^ExecStart=/i $carga" /tmp/inicial.service > trabajo/turnos.service
aplicar; exigir 'contesta con detalle' 200 "$(codigo)"; mostrar journalctl -u turnos -n 3 -o cat --no-pager
sed -i 's/ --detalle//' trabajo/turnos.service
mostrar cat trabajo/turnos.service
instalar 'credencial'; mostrar curl -si http://127.0.0.1/; exigir 'contesta' 200 "$(codigo)"
mostrar journalctl -u turnos -n 3 -o cat --no-pager
buscar
fila argumentos no no no no; fila entorno no no no no; fila unidad no no no no; fila systemd no no no no
fila registro no k1 no k1; fila historial k1 k1 k1 k1; fila archivo no no no k1; fila credencial no no k1 k1
visita systemctl show turnos -p LoadCredential
visita grep LoadCredential /etc/systemd/system/turnos.service
mostrar findmnt /run/credentials/turnos.service
visita cat /etc/turnos/clave-humedad
visita cat /run/credentials/turnos.service/clave-humedad
mostrar ls -la /run/credentials/turnos.service
cp trabajo/turnos.service /tmp/referencia.service
bash check.sh archivo || falla 'check archivo rechazó la referencia'
if bash check.sh > /tmp/r.txt; then falla 'check aceptó sin rotar'; fi; cat /tmp/r.txt

titulo '5. La rotación, en orden'
mostrar python3 emisor.py lista
mostrar python3 emisor.py emitir "$clave.nueva"
mostrar python3 emisor.py lista
mostrar python3 emisor.py probar "$clave"
mostrar python3 emisor.py probar "$clave.nueva"
mostrar mv "$clave" "$clave.vieja"; mostrar mv "$clave.nueva" "$clave"
mostrar curl -s http://127.0.0.1/; mostrar journalctl -u humedad -n 1 -o cat --no-pager
exigir 'sin reiniciar sigue con k1' 'humedad: 200, clave k1' "$(codigo > /dev/null; ultima)"
if bash check.sh > /tmp/r.txt; then falla 'check aceptó con k1 vigente'; fi; cat /tmp/r.txt
mostrar systemctl restart turnos; sleep 1
mostrar curl -s http://127.0.0.1/; mostrar journalctl -u humedad -n 1 -o cat --no-pager
exigir 'reiniciado usa k2' 'humedad: 200, clave k2' "$(codigo > /dev/null; ultima)"
mostrar python3 emisor.py retirar k1
mostrar python3 emisor.py probar "$clave.vieja"
exigir 'la vieja' '401: la rechazan' "$(python3 emisor.py probar "$clave.vieja")"
mostrar curl -si http://127.0.0.1/
exigir 'después de retirar' 200 "$(codigo)"
mostrar journalctl -u humedad -n 6 -o cat --no-pager
buscar
fila registro no '(k1)' no '(k1)'; fila historial '(k1)' '(k1)' '(k1)' '(k1)'; fila archivo no no no '(k1) k2'; fila credencial no no k2 k2
mostrar rm "$clave.vieja"
mostrar bash check.sh; bash check.sh > /dev/null || falla 'check rechazó la práctica terminada'

titulo '6. La rotación al revés'
python3 emisor.py emitir "$clave.nueva"
mostrar python3 emisor.py retirar k2
mostrar curl -si http://127.0.0.1/
exigir 'retirar antes de cambiar' 502 "$(codigo)"
mostrar journalctl -u humedad -n 1 -o cat --no-pager
mv "$clave.nueva" "$clave"; echo '-- con el archivo ya cambiado, sin reiniciar'; codigo; echo
exigir 'archivo cambiado sin reiniciar' 502 "$(codigo)"
systemctl restart turnos; sleep 1; exigir 'reiniciado' 200 "$(codigo)"
bash check.sh > /dev/null || falla 'check rechazó una segunda rotación'

titulo '7. Otras entregas'
revisar() { # revisar NOMBRE SALIDA TEXTO: aplica trabajo/turnos.service y mira qué dice check.sh
    aplicar 2> /dev/null; bash check.sh > /tmp/r.txt 2>&1; local dio=$?
    [[ $dio == "$2" ]] && grep -q -- "$3" /tmp/r.txt || { cat /tmp/r.txt; falla "$1: check dio $dio"; }
    [[ $dio == 0 ]] || exigir "avisos con $1" 1 "$(grep -c '^REVISAR' /tmp/r.txt)"
    echo "$1: $(grep -m1 '^REVISAR' /tmp/r.txt || echo aceptada)"
}
nueva=$(tr -d '\n' < "$clave")
install -d -m 700 /etc/credstore; install -m 600 "$clave" /etc/credstore/clave-humedad
sed 's#^LoadCredential=.*#LoadCredential=clave-humedad#' /tmp/referencia.service > trabajo/turnos.service; revisar 'LoadCredential sin ruta' 0 BIEN
sed 's#^LoadCredential=.*#ImportCredential=clave-*#' /tmp/referencia.service > trabajo/turnos.service; revisar 'ImportCredential' 0 BIEN
rm -r /etc/credstore
if systemd-creds encrypt --with-key=host --name=clave-humedad "$clave" /etc/turnos/clave.cred; then
    sed 's#^LoadCredential=.*#LoadCredentialEncrypted=clave-humedad:/etc/turnos/clave.cred#' /tmp/referencia.service > trabajo/turnos.service; revisar 'LoadCredentialEncrypted' 0 BIEN
    rm /etc/turnos/clave.cred
else falla 'no cifró la credencial'; fi
sed "s#^LoadCredential=.*#SetCredential=clave-humedad:$nueva#" /tmp/referencia.service > trabajo/turnos.service
aplicar; buscar; fila unidad k3 k3 k3 k3
visita systemctl show turnos -p SetCredential
echo '-- con la unidad cerrada, se lo pregunta por D-Bus'
chmod 600 "$unidad"; systemctl daemon-reload
visita systemctl cat turnos
visita busctl --json=short get-property org.freedesktop.systemd1 /org/freedesktop/systemd1/unit/turnos_2eservice org.freedesktop.systemd1.Service SetCredential | tee /tmp/bus.txt
python3 - "$nueva" <<'PY' || falla 'SetCredential no se vio por D-Bus'
import json, sys
valor = bytes(json.loads(open('/tmp/bus.txt').read().split('\n')[1])['data'][0][1]).decode()
print('esos números son la clave:', valor == sys.argv[1])
sys.exit(valor != sys.argv[1])
PY
bash check.sh > /tmp/r.txt && falla 'check aceptó SetCredential'; cat /tmp/r.txt
cp /tmp/referencia.service trabajo/turnos.service
chmod 755 /etc/turnos; chmod 644 "$clave"; revisar 'el archivo de la clave abierto' 1 'archivo: la puede leer'
chmod 700 /etc/turnos; revisar 'la carpeta cerrada y el archivo abierto' 0 BIEN; chmod 600 "$clave"
python3 emisor.py emitir /tmp/sobra > /dev/null; revisar 'sobra una clave vigente' 1 'más de una'; python3 emisor.py retirar k4 > /dev/null
sed 's/turnos.py$/turnos.py --detalle/' /tmp/referencia.service > trabajo/turnos.service
aplicar; codigo > /dev/null; bash check.sh > /tmp/r.txt && falla 'check aceptó con detalle'; cat /tmp/r.txt
echo '-- y después de sacar --detalle, la clave sigue en el registro'
cp /tmp/referencia.service trabajo/turnos.service; aplicar; bash check.sh > /tmp/r.txt && falla 'check olvidó el registro'; cat /tmp/r.txt
echo '-- otra rotación la deja sin valor'
rm "$clave"; python3 emisor.py emitir "$clave"; systemctl restart turnos; python3 emisor.py retirar k3; revisar 'otra rotación' 0 BIEN

titulo '8. Una ruta mal escrita'
sed 's#/clave-humedad$#/clave-humeda#' /tmp/referencia.service > trabajo/turnos.service
aplicar; mostrar systemctl status turnos --no-pager
sed 's#^LoadCredential=.*#LoadCredential=clave-humedad#' /tmp/referencia.service > trabajo/turnos.service
aplicar; mostrar systemctl status turnos --no-pager

titulo '9. Borrar'
mostrar bash vivero.sh borrar
for ruta in /opt/vivero-quintral /srv/vivero-quintral /etc/turnos /var/lib/turnos /var/lib/vivero-10 "$unidad" /etc/systemd/system/humedad.service; do
    [[ ! -e $ruta && ! -L $ruta ]] || falla "quedó $ruta"
done
for cuenta in turnos visita soporte; do if getent passwd "$cuenta" > /dev/null; then falla "quedó la cuenta $cuenta"; fi; done
rm trabajo/turnos.service; bash vivero.sh crear; buscar; fila argumentos k1 k1 k1 k1
exigir 'las claves de la vuelta anterior se ven como «otra»' 1 "$(grep -c '^registro.*otra' /tmp/tabla.txt)"
echo; [[ ! -s /tmp/fallas ]] || { echo 'No dio lo que dice la clase:'; cat /tmp/fallas; exit 1; }
echo 'La práctica entera dio lo que dice la clase.'
