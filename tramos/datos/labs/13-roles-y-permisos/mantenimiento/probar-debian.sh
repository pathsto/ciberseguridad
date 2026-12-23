#!/usr/bin/env bash
# Corre al construir la imagen, con root: arranca el PostgreSQL que deja «apt install» en
# Debian 13, sin tocar su configuración, y hace la práctica con una cuenta común y sudo.
set -euo pipefail
version=$(ls /etc/postgresql)
pg_ctlcluster "$version" main start
echo '== pg_hba.conf tal como lo deja Debian'
grep -Ev '^\s*(#|$)' "/etc/postgresql/$version/main/pg_hba.conf"
useradd -m estudiante
chmod 700 /home/estudiante
echo 'estudiante ALL=(postgres) NOPASSWD: ALL' > /etc/sudoers.d/estudiante
cp -R /mapoteca /home/estudiante/lab
chown -R estudiante: /home/estudiante/lab
runuser -u estudiante -- env -u CLASE HOME=/home/estudiante bash -c '
    set -euo pipefail
    cd ~/lab
    super() { sudo -u postgres psql -X "$@"; }
    source mantenimiento/recorrido.sh
    recorrido
'
pg_ctlcluster "$version" main stop
userdel -r estudiante 2> /dev/null
rm /etc/sudoers.d/estudiante
echo 'Todo bien con la instalación de Debian.'
