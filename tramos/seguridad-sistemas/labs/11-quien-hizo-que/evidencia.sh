#!/usr/bin/env bash
# Para quien mantiene la clase: exploración dentro de la máquina virtual.
export LC_ALL=C.UTF-8 PATH=/usr/sbin:/usr/bin:/sbin:/bin
cd /laboratorio
mkdir -p /salida
explorar() {
set -x
uname -r; cat /etc/debian_version; dpkg-query -W systemd auditd sudo openssh-server util-linux
systemctl is-system-running; systemctl --no-pager status auditd ssh | cat
ls -l /etc/audit /etc/audit/rules.d; cat /etc/audit/rules.d/*; cat /etc/audit/audit.rules; auditctl -l; auditctl -s; grep -v '^#' /etc/audit/auditd.conf
grep -rl loginuid /etc/pam.d
useradd -m -s /bin/bash maia; echo 'maia:campana-22' | chpasswd
useradd -m -s /bin/bash bruno; echo 'bruno:campana-33' | chpasswd
install -d -m 755 /srv/fundicion
echo 'campana chica: 78 cobre, 22 estano' > /srv/fundicion/aleaciones.txt
echo 'maia ALL=(root) /usr/bin/tee -a /srv/fundicion/aleaciones.txt' > /etc/sudoers.d/fundicion; chmod 440 /etc/sudoers.d/fundicion; visudo -c
auditctl -a always,exit -F arch=b64 -F path=/srv/fundicion/aleaciones.txt -F perm=wa -F key=aleaciones
auditctl -l
cat /proc/1/loginuid /proc/self/loginuid; echo
S='ssh -o StrictHostKeyChecking=no maia@127.0.0.1'
printf 'password:\tmal\npassword:\tmal2\npassword:\tmal3\n' | python3 teclado.py "$S"
printf '%s\t%s\n' 'password:' 'campana-22' '$ ' 'cat /proc/self/loginuid /proc/self/sessionid; echo; id' '$ ' 'echo "campana grande: 80 cobre, 20 estano" | sudo tee -a /srv/fundicion/aleaciones.txt' 'password for' 'campana-22' '$ ' "logger -t sudo 'bruno : TTY=pts/9 ; PWD=/home/bruno ; USER=root ; COMMAND=/usr/bin/tee -a /srv/fundicion/aleaciones.txt'" '$ ' "printf '%s\\n' 'MESSAGE=otra vez' SYSLOG_IDENTIFIER=sudo _UID=0 _COMM=sudo _AUDIT_LOGINUID=0 _PID=1 | logger --journald" '$ ' 'su - bruno' 'Password' 'campana-33' '$ ' 'cat /proc/self/loginuid; echo; logger -t prueba-su hola; exit' '$ ' 'sudo tee -a /srv/fundicion/aleaciones.txt < /dev/null' '$ ' exit > /tmp/g
python3 teclado.py "$S" < /tmp/g
sleep 1
stat /srv/fundicion/aleaciones.txt
systemd-run --wait --unit=ajuste-aleaciones /bin/sh -c 'echo "campana mediana" >> /srv/fundicion/aleaciones.txt'
sleep 3
sed -i 's/22/23/' /srv/fundicion/aleaciones.txt
sleep 3
journalctl -b --no-pager -t sshd -t sshd-session -t sudo -t su -t prueba-su
echo; journalctl -b --no-pager -o json-pretty -t sudo
journalctl -b --no-pager -o json-pretty _COMM=sshd-session
echo; journalctl -b --no-pager _COMM=sudo
journalctl -b --no-pager _TRANSPORT=audit | tail -30
ausearch -i -k aleaciones
ausearch -i -k aleaciones --format text
ausearch --start boot -m USER_LOGIN,USER_AUTH,LOGIN,USER_START,USER_CMD,USER_ACCT,USER_END -i
cat /var/log/audit/audit.log
}
explorar > /salida/salida.txt 2>&1
cp /var/log/audit/audit.log /salida/
tar -C /salida -cf /dev/vdb .
sync
