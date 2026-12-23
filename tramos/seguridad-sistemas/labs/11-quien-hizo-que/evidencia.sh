#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica como root, dentro de la máquina virtual.
# Al final escribe sobre el segundo disco (/dev/vdb): no lo corras en tu máquina.
[[ ${EQUIPO_DESCARTABLE:-} == si && $(id -u) == 0 ]] || { echo 'Solo dentro de la máquina virtual de prueba.' >&2; exit 1; }
export LC_ALL=C.UTF-8 PATH=/usr/sbin:/usr/bin:/sbin:/bin PS4='$ '
cd /laboratorio
mkdir -p /salida
P=/srv/fundicion/aleaciones.txt
practica() {
echo '== versiones'; uname -r; cat /etc/debian_version
dpkg-query -W systemd auditd sudo openssh-server util-linux
echo '== crear'
bash caso.sh crear | tee /tmp/crear
clave=$(sed -n 's/^Listo. Contraseña de maia: //p' /tmp/crear)
bash caso.sh crear && echo 'MAL: crear pisó un caso que ya estaba'
echo '== una cuenta sin sesión'
set -x
cat /proc/1/loginuid; echo
auditctl -a always,exit -F arch=b64 -F path=$P -F perm=wa -F key=aleaciones
auditctl -l | tail -c 80
date
{ set +x; } 2> /dev/null
echo '== la sesión de maia'
{
    printf 'password:\tno-es-esta\n'
    printf 'password:\t%s\n' "$clave"
    printf '$ \t%s\n' 'id -un; cat /proc/self/loginuid; echo'
    printf '$ \t%s\n' "echo 'campana grande: molde 9, fundida en julio' | sudo tee -a $P"
    printf 'password for\t%s\n' "$clave"
    printf '$ \t%s\n' "sudo tee -a $P < /dev/null"
    printf '$ \t%s\n' "logger -t sudo 'bruno : TTY=pts/9 ; USER=root ; COMMAND=/usr/bin/tee -a $P'"
    printf '$ \t%s\n' 'cat falso.txt'
    printf '$ \t%s\n' 'logger --journald=falso.txt'
    printf '$ \texit\n'
} > /tmp/guion
printf '%s\n' 'MESSAGE=bruno : otro aviso' SYSLOG_IDENTIFIER=sudo _COMM=sudo _UID=0 _AUDIT_LOGINUID=0 > /home/maia/falso.txt
python3 teclado.py 'ssh -o StrictHostKeyChecking=accept-new maia@127.0.0.1' < /tmp/guion
sleep 3
echo '== lo que se busca'
set -x
journalctl -b --no-pager -t sshd-session
journalctl -b --no-pager -t sudo
journalctl -b --no-pager _COMM=sudo
journalctl -b --no-pager -t sudo _UID="$(id -u maia)" -n 3 -o json-pretty --output-fields=MESSAGE,SYSLOG_IDENTIFIER,_COMM,_EXE,_UID,_AUDIT_LOGINUID,_PID
ausearch -i -k aleaciones
ausearch -i --start boot -m USER_LOGIN,LOGIN,USER_CMD
stat -c '%y  %s bytes' $P
cat $P
{ set +x; } 2> /dev/null
echo '== juntar y revisar'
runuser -u nobody -- true
bash preparar.sh
bash recolectar.sh
# Las respuestas salen de otras herramientas que las del verificador.
pid() { journalctl -b --no-pager "${@:2}" | grep -m1 "$1" | sed 's/.*\[\([0-9]*\)\]:.*/\1/'; }
evento() { sed -n "${1}s/.*audit([^)]*:\([0-9]*\)).*/\1/p"; }
eventos=$(ausearch --input-logs -k aleaciones --raw | grep 'type=SYSCALL.*comm="tee"')
cat > trabajo/linea.txt <<FIN
fallido = journal $(pid 'Failed password' -t sshd-session)
ingreso = journal $(pid 'Accepted password' -t sshd-session)
sudo = journal $(pid 'COMMAND=' _COMM=sudo)
cambio = audit $(evento 1 <<< "$eventos")
abrio = audit $(evento 2 <<< "$eventos")
falso = journal $(pid 'bruno' -t sudo)
sesion = $(sed -n '1s/.* ses=\([0-9]*\) .*/\1/p' <<< "$eventos")
auid = maia
uid = root
FIN
cat trabajo/linea.txt
bash check.sh && echo 'VERIFICADOR: bien con registros recién hechos'
echo '== para las lecturas: su, un servicio y sed'
set -x
runuser -l maia -c 'cat /proc/self/loginuid; echo'
systemd-run --quiet --wait --unit=ajuste-aleaciones /bin/sh -c "echo 'campana de prueba: molde 2' >> $P"
sleep 3
ausearch -i -k aleaciones --start recent | grep SYSCALL | tail -n 1
{ set +x; } 2> /dev/null
echo '== borrar'
bash caso.sh borrar
getent passwd maia bruno; ls -d /srv/fundicion /etc/sudoers.d/fundicion /var/lib/fundicion-laboratorio; auditctl -l
bash caso.sh crear > /dev/null && bash caso.sh borrar && echo 'CASO: se puede crear y borrar dos veces'
}
practica > /salida/salida.txt 2>&1
cp trabajo/{journal.jsonl,audit.log,planilla.txt} /salida/
tar -C /salida -cf /dev/vdb .
sync
