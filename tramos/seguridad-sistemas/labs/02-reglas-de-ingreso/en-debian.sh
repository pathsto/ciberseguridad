#!/usr/bin/env bash
# Para quien mantiene la clase: la práctica completa en Debian 13, con pamtester, una cuenta inventada y el
# pam_unix.so de verdad. Corre como root al armar la imagen y deja todo como estaba. No lo abras antes de terminar.
set -euo pipefail
cd "$(dirname "$0")"
[[ "${EQUIPO_DESCARTABLE:-}" == si && $(id -u) == 0 ]] || { echo 'Solo corre al armar la imagen del Dockerfile.' >&2; exit 1; }

falla() { echo "FALLA: $*" >&2; exit 1; }
titulo() { printf '\n=== %s\n' "$*"; }
buena='tres campanas al alba'
mala='otra cosa'
servicio=/etc/pam.d/practica-pam

# stdbuf hace que los mensajes salgan en el orden en que se ven en una terminal.
# probar CLAVE ESPERADO [servicio] [operaciones]: ESPERADO es un texto que tiene que aparecer.
probar() {
    local clave=$1 esperado=$2 cual=${3:-practica-pam} que=${4:-authenticate acct_mgmt} dio=0 salida
    echo "\$ sudo pamtester $cual ensayo $que      # escribo: $([[ $clave == "$buena" ]] && echo la correcta || echo una incorrecta)"
    # shellcheck disable=SC2086  # son varias operaciones
    salida=$(sudo stdbuf -oL pamtester "$cual" ensayo $que <<< "$clave" 2>&1) || dio=$?
    printf '%s\n[código de salida %s]\n' "$salida" "$dio"
    [[ $salida == *"$esperado"* ]] || falla "se esperaba «$esperado»"
    [[ $salida == *'account management done.'* || $que != *acct_mgmt* || $dio != 0 ]] || falla 'salió con 0 y no terminó'
}
fallos() { echo '$ sudo faillock --user ensayo'; sudo faillock --user ensayo; }
liberar() { echo '$ sudo faillock --user ensayo --reset'; sudo faillock --user ensayo --reset; }
anotados() { sudo faillock --user ensayo | grep -c ' V$' || true; }
entra='account management done.'

titulo 'El equipo'
grep PRETTY_NAME /etc/os-release
dpkg-query -W libpam0g libpam-modules libpam-modules-bin pamtester passwd libcrypt1
grep -v '^#' /etc/security/faillock.conf | grep . && falla 'faillock.conf trae valores propios'
echo 'faillock.conf: todo comentado, valen los valores de fábrica.'
(cd /etc/pam.d && sha256sum -- *) > /tmp/antes

titulo '1. La cuenta y el servicio'
sudo useradd --no-create-home --shell /usr/sbin/nologin ensayo
sudo chpasswd <<< "ensayo:$buena"
sudo cp servicios/1-basico $servicio
ls -l $servicio

titulo '2. El hash'
sudo getent shadow ensayo
primero=$(sudo getent shadow ensayo | cut -d: -f2)
sudo chpasswd <<< "ensayo:$buena"
sudo getent shadow ensayo
segundo=$(sudo getent shadow ensayo | cut -d: -f2)
[[ $primero == '$y$'* && $segundo == '$y$'* && $primero != "$segundo" ]] || falla 'se esperaban dos hashes yescrypt distintos'

titulo '3. Correcta, incorrecta y cuenta vencida'
probar "$buena" "$entra"
probar "$mala" 'Authentication failure'
echo '$ sudo usermod --expiredate 1 ensayo'; sudo usermod --expiredate 1 ensayo
sudo chage -l ensayo
probar "$buena" 'User account has expired'
probar "$mala" 'Authentication failure'
probar "$buena" 'successfully authenticated' practica-pam authenticate
echo "\$ sudo usermod --expiredate '' ensayo"; sudo usermod --expiredate '' ensayo
probar "$buena" "$entra"

titulo '3b. La contraseña vencida es otra cosa'
sudo chage -d 0 ensayo
probar "$buena" 'successfully authenticated'
sudo chpasswd <<< "ensayo:$buena"

titulo '3c. La contraseña bloqueada tampoco es la cuenta vencida'
echo '$ sudo usermod --lock ensayo'; sudo usermod --lock ensayo
probar "$buena" 'Authentication failure'
probar "$buena" "$entra" practica-pam acct_mgmt
sudo usermod --unlock ensayo

titulo '3d. Un nombre de servicio mal escrito'
cat /etc/pam.d/other
probar "$buena" "$entra" practica-pma

titulo '4. Con bloqueo'
sudo cp servicios/2-con-bloqueo $servicio
bash check.sh
probar "$buena" "$entra"
fallos
for n in 1 2; do probar "$mala" 'Permission denied'; done
fallos
probar "$buena" "$entra"
[[ $(anotados) == 0 ]] || falla 'el ingreso bueno tenía que borrar los fallos'
for n in 1 2 3; do echo "-- fallo $n"; probar "$mala" ''; done
fallos
[[ $(anotados) == 3 ]] || falla 'se esperaban tres fallos anotados'
echo '-- cuarto intento, con la correcta'
probar "$buena" 'Authentication failure'
echo '-- quinto intento, con una incorrecta'
probar "$mala" 'Authentication failure'
[[ $(anotados) == 3 ]] || falla 'con la cuenta bloqueada no se anotan más'

titulo '4b. requisite en la primera'
sudo sed -i 's/^auth     required       pam_faillock/auth     requisite      pam_faillock/' $servicio
grep requisite $servicio
bash check.sh > /dev/null
probar "$buena" 'Authentication failure'
sudo cp servicios/2-con-bloqueo $servicio

titulo '4c. Liberar'
liberar
fallos
probar "$buena" "$entra"

titulo '4d. Se libera sola (con 3 segundos en lugar de 600)'
sudo sed -i 's/unlock_time=600/unlock_time=3/' $servicio
for n in 1 2 3; do probar "$mala" '' > /dev/null; done
sudo sed -i 's/unlock_time=3$/unlock_time=30/' $servicio
probar "$buena" 'Authentication failure' > /dev/null
sudo sed -i 's/unlock_time=30$/unlock_time=3/' $servicio
sleep 5
probar "$buena" "$entra"

titulo '4e. acct_mgmt solo'
sudo cp servicios/2-con-bloqueo $servicio
probar "$mala" '' > /dev/null
echo "fallos anotados: $(anotados)"
probar "$buena" "$entra" practica-pam acct_mgmt
echo "fallos anotados después de acct_mgmt solo: $(anotados)"
liberar

titulo '5. Las dos primeras al revés'
{ sed -n 2p servicios/2-con-bloqueo; sed -n 1p servicios/2-con-bloqueo; sed -n '3,$p' servicios/2-con-bloqueo; } | sudo tee $servicio
probar "$mala" ''
probar "$mala" '' > /dev/null
probar "$mala" '' > /dev/null
fallos
probar "$mala" 'Authentication failure'
probar "$buena" "$entra"
fallos
bash check.sh || true

titulo '6. El borrador'
sudo cp servicios/borrador $servicio
probar "$mala" "$entra"
fallos
bash check.sh || true

titulo '7. Limpiar'
sudo rm $servicio
sudo faillock --user ensayo --reset
sudo userdel ensayo
sudo rm -f /run/faillock/ensayo
(cd /etc/pam.d && sha256sum -- *) | cmp - /tmp/antes || falla 'cambió algo en /etc/pam.d'
rm /tmp/antes
echo 'Los archivos de /etc/pam.d son los mismos que al empezar.'
