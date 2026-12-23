#!/usr/bin/env bash
# Para quien mantiene la clase: el sshd de Debian 13 tal como se instala, con root, PAM y una contraseña de verdad.
# Solo corre adentro de la imagen de prueba (ver Dockerfile). NO lo corras en tu computadora: cambia la configuración del sistema.
set -euo pipefail
[[ ${IMAGEN_DE_PRUEBA:-} == si && $(id -u) == 0 ]] || { echo 'Solo corre al construir la imagen de prueba.' >&2; exit 1; }
falla() { echo "FALLA: $*" >&2; cat /tmp/registro >&2 || true; exit 1; }
cd /root
cat /etc/debian_version
ssh -V
echo '-- lo que trae /etc/ssh/sshd_config'
grep -vE '^(#|$)' /etc/ssh/sshd_config
echo '-- cómo recarga el servicio'
grep -E '^Exec' /usr/lib/systemd/system/ssh.service
echo '-- tipos de clave y de firma'
ssh -Q key | tr '\n' ' '; echo
if ssh -Q key-sig | grep -i mldsa; then falla 'esta versión ya firma con ML-DSA: hay que cambiar la clase'; fi
rm -f sola; ssh-keygen -q -N '' -f sola; ssh-keygen -lf sola.pub

useradd -m -s /bin/bash renata
clave='una contraseña de prueba'
echo "renata:$clave" | chpasswd
ssh-keygen -q -t ecdsa -b 384 -N '' -f clave
install -d -m 700 -o renata -g renata /home/renata/.ssh
install -m 600 -o renata -g renata clave.pub /home/renata/.ssh/authorized_keys
mkdir -p /run/sshd
/usr/sbin/sshd -E /tmp/registro -o ListenAddress=127.0.0.1 -o PerSourcePenalties=no
sleep 1
printf '#!/bin/sh\necho "[pregunta] $1" >&2\necho "%s"\n' "$clave" > /tmp/responder
chmod +x /tmp/responder
export SSH_ASKPASS=/tmp/responder SSH_ASKPASS_REQUIRE=force
c=(-o StrictHostKeyChecking=accept-new -o NumberOfPasswordPrompts=1)
metodo() { timeout 20 ssh "${c[@]}" -o PubkeyAuthentication=no -o PreferredAuthentications="$1" renata@127.0.0.1 'echo "adentro: $(id -un)"' 2>&1 < /dev/null || echo "[código de salida: $?]"; }
llave() { timeout 20 ssh "${c[@]}" -i clave -o PreferredAuthentications=publickey renata@127.0.0.1 'echo "adentro: $(id -un)"' 2>&1 < /dev/null || echo "[código de salida: $?]"; }
vigente() { /usr/sbin/sshd -T | grep -E '^(usepam|pubkeyauthentication|passwordauthentication|kbdinteractiveauthentication|persourcepenalties) '; }
recargar() { /usr/sbin/sshd -t; kill -HUP "$(cat /run/sshd.pid)"; sleep 1; }
espera() { [[ $2 == *"$1"* ]] || falla "se esperaba «$1» y dijo: $2"; echo "$2"; }

echo '-- como se instala: la contraseña entra'
vigente
espera 'adentro: renata' "$(metodo password)"
espera 'adentro: renata' "$(llave)"
echo '-- solo PasswordAuthentication no, con KbdInteractiveAuthentication yes: la misma contraseña entra igual'
printf 'PasswordAuthentication no\nKbdInteractiveAuthentication yes\n' > /etc/ssh/sshd_config.d/10-acceso.conf
recargar
vigente
espera 'Permission denied' "$(metodo password)"
espera 'adentro: renata' "$(metodo keyboard-interactive)"
echo '-- las dos en no'
printf 'PasswordAuthentication no\nKbdInteractiveAuthentication no\n' > /etc/ssh/sshd_config.d/10-acceso.conf
recargar
vigente
espera 'Permission denied (publickey)' "$(metodo password)"
espera 'Permission denied (publickey)' "$(metodo keyboard-interactive)"
espera 'adentro: renata' "$(llave)"
echo '-- el archivo principal dice yes y el otro no: gana el primero que se lee'
echo 'PasswordAuthentication yes' >> /etc/ssh/sshd_config
vigente
echo '-- con la contraseña bloqueada, la clave entra'
usermod -L renata
espera 'adentro: renata' "$(llave)"
echo '-- el registro'
grep -E 'Accepted|Failed' /tmp/registro
echo '-- los frenos por fallar'
/usr/sbin/sshd -T -o PerSourcePenalties=yes | grep -i persourcepenalties
kill "$(cat /run/sshd.pid)"
echo '== todo bien'
