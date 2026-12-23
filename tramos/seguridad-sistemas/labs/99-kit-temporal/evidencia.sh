#!/usr/bin/env bash
set -uo pipefail
[[ ${EQUIPO_DESCARTABLE:-} == si && $(id -u) == 0 ]] || { echo 'Solo dentro del contenedor.' >&2; exit 1; }
export LC_ALL=C.UTF-8 SYSTEMD_PAGER='' SYSTEMD_COLORS=0
t() { printf '\n=== %s\n' "$*"; }
m() { echo "\$ $*"; "$@" 2>&1; echo "(salida: $?)"; }
: > /tmp/fallas
exigir() { if [[ $2 == "$3" ]]; then echo "BIEN  $1: $3"; else echo "FALLA $1: esperaba «$2» y dio «$3»" | tee -a /tmp/fallas; fi; }
si() { if "${@:2}" > /tmp/o 2>&1; then r=si; else r=no; fi; tail -n 2 /tmp/o | sed 's/^/      /'; echo "$r" > /tmp/r; }
prueba() { local n=$1 e=$2; shift 2; si x "$@"; exigir "$n" "$e" "$(cat /tmp/r)"; }

mkdir -p /run/sshd /root/k
ssh-keygen -A > /dev/null
systemctl start ssh; sleep 1
O=(-o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o LogLevel=ERROR -o ConnectTimeout=5)
for p in edgar perla viento fabio; do ssh-keygen -q -t ecdsa -b 384 -N '' -f "/root/k/$p" -C "$p"; done
poner() { install -d -m 700 -o "$1" -g "$1" "/home/$1/.ssh"; printf '%s%s\n' "$2" "$(cat "/root/k/$1.pub")" > "/home/$1/.ssh/authorized_keys"; chown "$1:$1" "/home/$1/.ssh/authorized_keys"; chmod 600 "/home/$1/.ssh/authorized_keys"; }
clave() { ssh "${O[@]}" -o BatchMode=yes -i "/root/k/$1" "$1@127.0.0.1" "${@:2}"; }
cat > /root/pass.sh <<'P'
#!/bin/sh
echo secreto-de-prueba
P
chmod 755 /root/pass.sh
contra() { SSH_ASKPASS=/root/pass.sh SSH_ASKPASS_REQUIRE=force DISPLAY=x timeout 15 ssh "${O[@]}" -o NumberOfPasswordPrompts=1 -o PubkeyAuthentication=no -o PreferredAuthentications="$1" "$2@127.0.0.1" true < /dev/null; }
printf 'PerSourcePenalties no\n' > /etc/ssh/sshd_config.d/00-prueba.conf; systemctl reload ssh

t 'A: cuentas'
for c in noelia bastian rufina edgar; do useradd -m -s /bin/bash "$c"; echo "$c:secreto-de-prueba" | chpasswd; done
gpasswd -a noelia sudo > /dev/null
passwd -l edgar > /dev/null; poner edgar ''
m passwd -S edgar; chage -l edgar | grep 'Account expires'
prueba 'edgar entra con su clave, contraseña bloqueada' si clave edgar id
usermod -e 1 edgar
prueba 'edgar, cuenta vencida' no clave edgar id
t 'A: servicio'
useradd --system -M -d /nonexistent -s /usr/sbin/nologin pedidos
mkdir -p /srv/alfajores /srv/sueldos; echo a > /srv/alfajores/pedidos.csv; echo s > /srv/sueldos/noviembre.csv
cat > /etc/systemd/system/pedidos.service <<'U'
[Service]
User=pedidos
StateDirectory=pedidos
StateDirectoryMode=0750
ProtectSystem=strict
NoNewPrivileges=yes
ExecStart=/usr/bin/python3 -m http.server 8061 --bind 127.0.0.1 --directory /srv/alfajores
U
systemctl daemon-reload; systemctl start pedidos; sleep 1
sonda() { systemd-run -q --pipe --wait -p User=pedidos -p StateDirectory=pedidos -p StateDirectoryMode=0750 -p ProtectSystem=strict -p NoNewPrivileges=yes "$@"; }
prueba 'sonda lee sueldos' si sonda cat /srv/sueldos/noviembre.csv
prueba 'sonda escribe estado' si sonda touch /var/lib/pedidos/x
prueba 'sonda no escribe alfajores' no sonda touch /srv/alfajores/x
veo() { ls "/proc/$(systemctl show pedidos -p MainPID --value)/root/srv/sueldos" | wc -l; }
exigir 'el proceso ve sueldos' 1 "$(veo)"
sed -i '/ProtectSystem/a InaccessiblePaths=/srv/sueldos' /etc/systemd/system/pedidos.service; systemctl daemon-reload
exigir 'sin reiniciar, el proceso ve' 1 "$(veo)"
prueba 'sonda con InaccessiblePaths' no sonda -p InaccessiblePaths=/srv/sueldos cat /srv/sueldos/noviembre.csv
systemctl restart pedidos; sleep 1
exigir 'reiniciado, el proceso ve' 0 "$(veo)"
prueba 'pedidos contesta' si curl -sS --retry 5 --retry-delay 1 --retry-connrefused http://127.0.0.1:8061/pedidos.csv
t 'A: sudo'
echo 'bastian ALL=(root) NOPASSWD: /usr/bin/systemctl restart pedidos*' > /etc/sudoers.d/bastian; chmod 440 /etc/sudoers.d/bastian; m visudo -cf /etc/sudoers.d/bastian
m sudo -l -U bastian
prueba 'bastian reinicia pedidos.service' si runuser -u bastian -- sudo -n systemctl restart pedidos.service
prueba 'bastian reinicia pedidos y ssh' si runuser -u bastian -- sudo -n systemctl restart pedidos.service ssh.service
prueba 'bastian no para' no runuser -u bastian -- sudo -n systemctl stop pedidos.service
sed -i 's/pedidos\*/pedidos.service/' /etc/sudoers.d/bastian
prueba 'regla exacta: pedidos.service' si runuser -u bastian -- sudo -n systemctl restart pedidos.service
prueba 'regla exacta: y ssh' no runuser -u bastian -- sudo -n systemctl restart pedidos.service ssh.service
t 'A: errores.txt'
echo e > /var/lib/pedidos/errores.txt; chown pedidos:pedidos /var/lib/pedidos/errores.txt; chmod 640 /var/lib/pedidos/errores.txt; ls -ld /var/lib/pedidos; ls -l /var/lib/pedidos
echo 'rufina ALL=(pedidos) NOPASSWD: /usr/bin/cat /var/lib/pedidos/errores.txt' > /etc/sudoers.d/rufina; chmod 440 /etc/sudoers.d/rufina
prueba 'rufina como pedidos' si runuser -u rufina -- sudo -n -u pedidos cat /var/lib/pedidos/errores.txt
prueba 'rufina como root' no runuser -u rufina -- sudo -n cat /var/lib/pedidos/errores.txt
prueba 'rufina otro archivo' no runuser -u rufina -- sudo -n -u pedidos cat /etc/hostname
chmod 644 /var/lib/pedidos/errores.txt
prueba 'rufina sin sudo, archivo 644 y carpeta 750' no runuser -u rufina -- cat /var/lib/pedidos/errores.txt

t 'A2: cuentas'
for c in samuel yamila otto perla; do useradd -m -s /bin/bash "$c"; echo "$c:secreto-de-prueba" | chpasswd; done
gpasswd -a samuel sudo; gpasswd -a yamila sudo; gpasswd -a otto adm
poner perla ''
printf 'import time\nwhile True: time.sleep(5)\n' > /home/perla/subir.py
prueba 'perla entra' si clave perla id
setsid runuser -u perla -- python3 /home/perla/subir.py > /dev/null 2>&1 &
sleep 1
usermod -L -e 2026-12-05 perla
m passwd -S perla; chage -l perla | grep 'Account expires'
prueba 'perla vencida' no clave perla id
m ps -u perla -o user,pid,args
mkdir -p /etc/catalogo; echo 'copa 1' > /etc/catalogo/precios.conf
echo 'yamila ALL=(root) sudoedit /etc/catalogo/precios.conf' > /etc/sudoers.d/yamila; chmod 440 /etc/sudoers.d/yamila; m visudo -cf /etc/sudoers.d/yamila
m sudo -l -U yamila
gpasswd -d yamila sudo; m sudo -l -U yamila
pide() { runuser -u yamila -- sh -c "echo secreto-de-prueba | sudo -S -k $*"; }
prueba 'yamila para catalogo' no pide systemctl stop catalogo
prueba 'yamila sudoedit' si runuser -u yamila -- sh -c 'echo secreto-de-prueba | SUDO_EDITOR=/usr/bin/touch sudo -S -e /etc/catalogo/precios.conf'
t 'A2: el registro'
useradd --system -M -s /usr/sbin/nologin catalogo
mkdir -p /srv/cristal/fotos; groupadd fotos; echo f > /srv/cristal/fotos/copa.txt; chown -R otto:fotos /srv/cristal/fotos; chmod 750 /srv/cristal/fotos; chmod 640 /srv/cristal/fotos/copa.txt
cat > /etc/systemd/system/catalogo.service <<'U'
[Service]
User=catalogo
ExecStart=/bin/sh -c 'echo "pido stock con la clave cri_9prueba"; exec sleep infinity'
U
systemctl daemon-reload; systemctl start catalogo; sleep 1; journalctl --flush; sleep 1
buscar() { runuser -u otto -- journalctl -u catalogo -g cri_ -o cat --no-pager; }
prueba 'otto ve la clave en el registro' si buscar
sed -i 's/echo.*exec/echo arranco; exec/' /etc/systemd/system/catalogo.service; systemctl daemon-reload; systemctl restart catalogo; sleep 1
prueba 'otto la sigue viendo después' si buscar
prueba 'rufina, sin adm, no la ve' no sh -c 'runuser -u rufina -- journalctl -u catalogo -g cri_ -o cat --no-pager 2> /dev/null | grep cri_'
prueba 'catalogo lee fotos' no systemd-run -q --pipe --wait -p User=catalogo cat /srv/cristal/fotos/copa.txt
prueba 'catalogo con SupplementaryGroups' si systemd-run -q --pipe --wait -p User=catalogo -p SupplementaryGroups=fotos cat /srv/cristal/fotos/copa.txt
prueba 'y no escribe' no systemd-run -q --pipe --wait -p User=catalogo -p SupplementaryGroups=fotos touch /srv/cristal/fotos/x
pkill -KILL -u perla; sleep 1
exigir 'procesos de perla' 0 "$(ps -u perla -o pid= | wc -l)"

t 'B: ssh'
for c in leandro zoe fabio viento; do useradd -m -s /bin/bash "$c"; echo "$c:secreto-de-prueba" | chpasswd; done
printf '#!/bin/sh\necho guardado\n' > /usr/local/bin/guardar-viento; chmod 755 /usr/local/bin/guardar-viento
poner viento 'command="/usr/local/bin/guardar-viento" '; poner fabio ''
sed -i '1a PasswordAuthentication no' /etc/ssh/sshd_config
grep -n -i -E '^(include|passwordauth|kbd|usepam)' /etc/ssh/sshd_config
echo 'PasswordAuthentication yes' > /etc/ssh/sshd_config.d/10-visita.conf
sed -i '/^PasswordAuthentication no/d' /etc/ssh/sshd_config; echo 'PasswordAuthentication no' >> /etc/ssh/sshd_config
systemctl reload ssh; sleep 1
m sh -c "sshd -T | grep -E '^(password|kbdinteractive)authentication'"
prueba 'fabio con contraseña' si contra password fabio
reenvio() { python3 - "$1" <<'P'
import socket,subprocess,sys,time
p=subprocess.Popen(["ssh","-o","StrictHostKeyChecking=no","-o","UserKnownHostsFile=/dev/null","-o","BatchMode=yes","-i","/root/k/viento","-N","-L","127.0.0.1:9099:127.0.0.1:8061","viento@127.0.0.1"],stderr=subprocess.PIPE,text=True)
time.sleep(2); ok=False
try:
    s=socket.create_connection(("127.0.0.1",9099),3); s.settimeout(4); s.sendall(b"GET /pedidos.csv HTTP/1.0\r\n\r\n"); ok=b"200" in s.recv(200)
except OSError as e: print(e)
p.kill(); print("reenvío:",ok, p.stderr.read()[-200:]); sys.exit(0 if ok else 1)
P
}
prueba 'el sensor pide otro comando' si sh -c "ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o BatchMode=yes -i /root/k/viento viento@127.0.0.1 id | grep guardado"
prueba 'el sensor reenvía' si reenvio x
echo 'PasswordAuthentication no' > /etc/ssh/sshd_config.d/10-visita.conf
poner viento 'restrict,command="/usr/local/bin/guardar-viento" '
m sh -c "sshd -T | grep -E '^(password|kbdinteractive)authentication'"
prueba 'sin recargar, fabio con contraseña' si contra password fabio
prueba 'sin recargar, el sensor reenvía' no reenvio x
prueba 'el sensor guarda' si sh -c "ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o BatchMode=yes -i /root/k/viento viento@127.0.0.1 id | grep guardado"
systemctl reload ssh; sleep 1
prueba 'recargado, fabio con contraseña' no contra password fabio
prueba 'recargado, fabio con clave' si clave fabio true

t 'B2: teclado interactivo'
for c in mirta hilario candela; do useradd -m -s /bin/bash "$c"; echo "$c:secreto-de-prueba" | chpasswd; done
echo 'KbdInteractiveAuthentication yes' > /etc/ssh/sshd_config.d/20-kbd.conf; systemctl reload ssh; sleep 1
m sh -c "sshd -T | grep -E '^(password|kbdinteractive|usepam)'"
prueba 'hilario con password' no contra password hilario
prueba 'hilario contesta preguntas' si contra keyboard-interactive hilario
echo 'KbdInteractiveAuthentication no' > /etc/ssh/sshd_config.d/20-kbd.conf; systemctl reload ssh; sleep 1
prueba 'hilario después' no contra keyboard-interactive hilario
t 'B2: setuid'
mkdir -p /srv/almazara/viejos; touch /srv/almazara/viejos/{a,b,c}.csv; chmod 666 /srv/almazara/viejos/*
install -m 4755 /usr/bin/rm /usr/local/bin/limpiar
m find /usr/local/bin -perm /6000 -printf '%M %u:%g %p\n'; m dpkg -S /usr/local/bin/limpiar
prueba 'hilario borra con setuid' si runuser -u hilario -- /usr/local/bin/limpiar /srv/almazara/viejos/a.csv
chmod u-s /usr/local/bin/limpiar
prueba 'hilario sin setuid' no runuser -u hilario -- /usr/local/bin/limpiar -f /srv/almazara/viejos/b.csv
echo 'candela ALL=(root) NOPASSWD: /usr/local/bin/limpiar ""' > /etc/sudoers.d/candela; chmod 440 /etc/sudoers.d/candela
prueba 'candela sin argumentos: sudo la deja' si sudo -l -U candela /usr/local/bin/limpiar
prueba 'candela con argumentos' no sudo -l -U candela /usr/local/bin/limpiar /etc/hosts
runuser -u hilario -- strace -e trace=unlinkat /usr/bin/rm -f /srv/almazara/viejos/b.csv
ls -ld /srv/almazara/viejos; ls -l /srv/almazara/viejos
m dpkg --compare-versions 3.2.1-4+deb13u5 ge 3.2.1-4+deb13u4

t 'Agregados'
echo 'bastian ALL=(root) /usr/bin/systemctl restart pedidos*' > /etc/sudoers.d/bastian
prueba 'preguntar: pedidos' si sudo -l -U bastian /usr/bin/systemctl restart pedidos.service
prueba 'preguntar: pedidos y ssh, regla vieja' si sudo -l -U bastian /usr/bin/systemctl restart pedidos.service ssh.service
echo 'bastian ALL=(root) /usr/bin/systemctl restart pedidos.service' > /etc/sudoers.d/bastian
prueba 'preguntar: pedidos y ssh, regla nueva' no sudo -l -U bastian /usr/bin/systemctl restart pedidos.service ssh.service
G=$(getent group sudo | cut -d: -f3); U=$(id -u yamila)
prueba 'sesión vieja de yamila conserva el grupo' si setpriv --reuid "$U" --regid "$U" --groups "$U,$G" sh -c 'echo secreto-de-prueba | sudo -S -k true'
prueba 'yamila entra de nuevo' no runuser -u yamila -- sh -c 'echo secreto-de-prueba | sudo -S -k true'
echo x > /tmp/n.csv; touch -d '2026-12-03 09:12:44' /tmp/n.csv; tee -a /tmp/n.csv < /dev/null
exigir 'tee -a sin nada no cambia la hora' '2026-12-03 09:12:44' "$(stat -c %y /tmp/n.csv | cut -d. -f1)"
runuser -u rufina -- logger -t sudo 'noelia : USER=root ; COMMAND=/usr/bin/rm x'; journalctl --sync
journalctl -t sudo -o json --no-pager -n 1 | python3 -c 'import json,sys; d=json.loads(sys.stdin.readline()); print({k:d.get(k) for k in ("SYSLOG_IDENTIFIER","_COMM","_UID","MESSAGE")})'
echo 'rufina ALL=(root) NOPASSWD: /usr/bin/less /var/lib/pedidos/errores.txt' > /etc/sudoers.d/rufina
seq 200 > /var/lib/pedidos/errores.txt
(sleep 1; printf '!id -u > /tmp/quien\n'; sleep 1; printf '\nq'; sleep 1) | TERM=xterm runuser -u rufina -- script -qec 'sudo -n less /var/lib/pedidos/errores.txt' /dev/null > /dev/null 2>&1
exigir 'less con sudo corre una orden como root' 0 "$(cat /tmp/quien 2> /dev/null)"
F=/etc/ssh/sshd_config.d/10-visita.conf; echo 'PasswordAuthentication yes' > $F
for _ in 1 2 3; do echo 'PasswordAuthentication no' >> $F; done
exigir 'agregar tres veces: renglones' 4 "$(wc -l < $F)"
exigir 'agregar tres veces: valor' 'passwordauthentication yes' "$(sshd -T | grep ^passwordauth)"
for _ in 1 2 3; do echo 'PasswordAuthentication no' > $F; done
exigir 'escribir tres veces' 'passwordauthentication no' "$(sshd -T | grep ^passwordauth)"
prueba 'dpkg -S de una biblioteca' si dpkg -S "$(readlink -f /usr/lib/*/libcrypto.so.3)"

t Fallas
if [[ -s /tmp/fallas ]]; then cat /tmp/fallas; exit 1; fi
echo ninguna
