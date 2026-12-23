#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica entera como root en un Debian 13
# descartable (lo corre el Dockerfile) y falla si algo no da lo que dice la clase.
# No lo corras en tu máquina.
set -euo pipefail
cd "$(dirname "$0")"
[[ -d /evidencia && $(id -u) == 0 ]] || { echo 'Solo dentro de la imagen de prueba.' >&2; exit 1; }
. /etc/os-release
echo "== $PRETTY_NAME, $(dpkg-query -W -f '${Package} ${Version}; ' openssh-server passwd libpam-modules)"

mostrar() { echo "\$ $*"; "$@" 2>&1 || echo "(salida: $?)"; }
exigir() { [[ $2 == "$3" ]] || { echo "FALLA $1: esperaba «$2» y dio «$3»" >&2; exit 1; }; }

useradd -m estudiante
getent passwd | cut -d: -f1 | sort > /evidencia/antes.txt
bash vivero.sh crear
getent passwd | cut -d: -f1 | sort > /evidencia/despues.txt
echo '== qué apareció'; diff /evidencia/antes.txt /evidencia/despues.txt || true
cp /var/lib/vivero-quintral/cuentas /evidencia/cuentas.txt
getent passwd > /evidencia/passwd.txt
getent shadow | sed -E 's/\$y\$[^:]*/$y$(recortado)/' > /evidencia/shadow.txt
chmod 644 /evidencia/shadow.txt
{
    for c in irupe bruno nahuel turnos etiquetas; do mostrar getent passwd "$c"; mostrar passwd -S "$c"; mostrar chage -l "$c"; done
    mostrar getent passwd teo
    mostrar find /home -name authorized_keys -printf '%u %p\n'
} > /evidencia/estado.txt
echo '== passwd.txt'; cat /evidencia/passwd.txt
echo '== shadow.txt'; cat /evidencia/shadow.txt
echo '== cuentas.txt'; cat /evidencia/cuentas.txt
echo '== estado.txt'; cat /evidencia/estado.txt

echo '== cuenta de prueba'
SUDO_USER=estudiante bash vivero.sh prueba
chown estudiante: .
printf '#!/bin/sh\ncat "%s/trabajo/contrasena.txt"\n' "$PWD" > /usr/local/bin/pasar-contrasena
chmod 755 /usr/local/bin/pasar-contrasena
como() { runuser -u estudiante -- "$@"; }
con_clave() { como ssh -F trabajo/ssh_config con-clave "${@:-id -un}" 2>&1 || true; }
con_contrasena() {
    como env SSH_ASKPASS=/usr/local/bin/pasar-contrasena SSH_ASKPASS_REQUIRE=force \
        ssh -F trabajo/ssh_config con-contrasena id -un 2>&1 || true
}
con_su() { como sh -c 'su - prueba -c "id -un" < trabajo/contrasena.txt' 2>&1 || true; }
fila() {   # nombre, y lo esperado por contraseña, clave y su
    echo "-- $1"
    local r; local -a dio=()
    passwd -S prueba; chage -l prueba | grep 'Account expires'
    r=$(con_contrasena); echo "contraseña por SSH: $r"; dio+=("$([[ $(tail -n1 <<< "$r") == prueba ]] && echo entra || echo no)")
    r=$(con_clave);      echo "clave por SSH: $r";      dio+=("$([[ $(tail -n1 <<< "$r") == prueba ]] && echo entra || echo no)")
    r=$(con_su);         echo "su: $r";                 dio+=("$([[ $(tail -n1 <<< "$r") == *prueba ]] && echo entra || echo no)")
    exigir "$1" "$2 $3 $4" "${dio[*]}"
}
fila '1. recién creada' entra entra entra
passwd -l prueba
fila '2. contraseña bloqueada' no entra no

echo '== una sesión que ya estaba abierta'
con_clave 'sleep 5; id -un' > /tmp/abierta.txt & abierta=$!
sleep 2
usermod -e 1 prueba
wait $abierta
echo "la sesión abierta contestó: $(cat /tmp/abierta.txt)"
exigir 'sesión abierta' prueba "$(tail -n1 /tmp/abierta.txt)"

fila '3. bloqueada y vencida' no no no
passwd -u prueba
fila '4. vencida, con la contraseña usable' no no no
echo '== root todavía puede actuar con esa cuenta'
mostrar runuser -u prueba -- id -un
exigir runuser prueba "$(runuser -u prueba -- id -un)"
echo '== registro del servidor'; cat /var/lib/vivero-quintral/sshd.log

echo '== otra terminal: nologin no cierra la cuenta'
usermod -e '' -s /usr/sbin/nologin prueba
chage -l prueba | grep 'Account expires'
mostrar con_clave
r=0; como timeout 3 ssh -F trabajo/ssh_config -N con-clave || r=$?
echo "ssh -N, cortado a los 3 segundos: salida $r"
exigir 'ssh -N con nologin' 124 "$r"
usermod -s /bin/bash prueba

echo '== pkill corta una sesión abierta, con la cuenta ya vencida'
con_clave 'echo adentro; sleep 6; echo sigue' > /tmp/cortada.txt & cortada=$!
sleep 2
usermod -e 1 prueba
pkill -KILL -u prueba
wait $cortada
cat /tmp/cortada.txt
exigir 'había entrado' adentro "$(head -n1 /tmp/cortada.txt)"
exigir 'sesión cortada' 0 "$(grep -c sigue /tmp/cortada.txt || true)"
rm /tmp/cortada.txt

echo '== el día que figura ya está cerrado'
usermod -e "$(date -u +%F)" prueba; chage -l prueba | grep 'Account expires'
exigir 'vence hoy' no "$([[ $(con_clave | tail -n1) == prueba ]] && echo entra || echo no)"
usermod -e "$(date -u -d tomorrow +%F)" prueba; chage -l prueba | grep 'Account expires'
exigir 'vence mañana' prueba "$(con_clave | tail -n1)"
usermod -e 1 prueba

echo '== archivos antes y después de borrar'
uid=$(id -u prueba); echo "UID de prueba: $uid"
buscar() { find / -path /proc -prune -o "$@" -printf '%U %u %p\n'; }
buscar -user prueba | tee /evidencia/archivos.txt
pkill -KILL -u prueba || true
userdel prueba
echo '-- sin dueño'; buscar -nouser | tee /evidencia/sin-dueno.txt
exigir 'archivos sin dueño' "$(wc -l < /evidencia/archivos.txt)" "$(wc -l < /evidencia/sin-dueno.txt)"
ls -l /srv/vivero-quintral
rm -f /tmp/abierta.txt
useradd -m -s /bin/bash -c 'Teo Maidana' teo
echo "UID de teo: $(id -u teo)"; ls -l /srv/vivero-quintral
exigir 'UID reutilizado' "$uid" "$(id -u teo)"
mostrar runuser -u teo -- cat /srv/vivero-quintral/notas.txt
passwd -S teo

echo '== el estado final contra el verificador'
usermod -L -e 1 nahuel
mostrar passwd -S nahuel; chage -l nahuel | grep 'Account expires'
mkdir -p trabajo
cat > trabajo/tabla.csv <<'T'
cuenta;responsable;motivo;situacion;contrasena;vencimiento;prueba
irupe;Irupé Sosa;Revisa los turnos;bien;usable;no vence;passwd -S: P
teo;Teo Maidana;Carga los avisos;bien;bloqueada;no vence;passwd -S: L
bruno;-;-;sobra;usable;vencida;chage -l
turnos;Irupé Sosa;Corre el servicio;bien;bloqueada;no vence;passwd -S: L
etiquetas;-;-;sin responsable;bloqueada;no vence;lista.csv
nahuel;-;-;sobra;bloqueada;vencida;chage -l
T
bash check.sh
sed -i 's/^nahuel;\(.*\);vencida;/nahuel;\1;no vence;/' trabajo/tabla.csv
r=0; bash check.sh || r=$?
exigir 'tabla con un error' 1 "$r"

echo '== limpieza'
bash vivero.sh borrar
userdel -r teo 2> /dev/null
getent passwd | cut -d: -f1 | sort | diff /evidencia/antes.txt - && echo 'Las cuentas quedaron como al principio.'
exigir 'restos' '' "$(buscar -nouser)"
rm -rf trabajo
