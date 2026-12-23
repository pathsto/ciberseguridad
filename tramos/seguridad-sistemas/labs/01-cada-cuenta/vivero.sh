#!/usr/bin/env bash
# Vivero Quintral: caso ficticio. Usalo solo en una máquina virtual tuya con Debian 13.
#   sudo bash vivero.sh crear      cuentas del caso
#   sudo bash vivero.sh prueba     cuenta «prueba», con contraseña y clave, y su servidor de SSH
#   sudo bash vivero.sh servidor   vuelve a encender ese servidor (después de reiniciar)
#   sudo bash vivero.sh borrar     saca lo que creó este script
set -euo pipefail
cd "$(dirname "$0")"
aqui=$PWD
datos=/var/lib/vivero-quintral
planillas=/srv/vivero-quintral
anotadas=$datos/cuentas        # una línea por cuenta creada acá: nombre y UID
puerto=2222

falla() { echo "ERROR: $*" >&2; exit 1; }

controles() {
    [[ $(id -u) == 0 ]] || falla 'hace falta root: sudo bash vivero.sh ...'
    [[ -f /etc/debian_version ]] || falla 'esto no es Debian: usá tu máquina virtual.'
}

anotar() { echo "$1 $(id -u "$1")" >> "$anotadas"; }

libres() {
    local c
    for c in "$@"; do
        if getent passwd "$c" > /dev/null; then
            falla "ya existe una cuenta «$c» y no la toco. Usá una máquina virtual sin esa cuenta."
        fi
    done
}

al_azar() { od -An -N9 -tx1 /dev/urandom | tr -d ' \n'; }

crear() {
    [[ ! -e $anotadas ]] || falla 'el caso ya está creado. Para empezar de nuevo: sudo bash vivero.sh borrar'
    [[ ! -e $planillas ]] || falla "ya existe $planillas y no es de este script."
    libres irupe bruno nahuel turnos etiquetas teo prueba
    install -d -m 755 "$datos" "$planillas"
    : > "$anotadas"

    useradd -m -s /bin/bash -c 'Irupé Sosa' irupe; anotar irupe
    useradd -m -s /bin/bash -c 'Bruno Ledesma' bruno; anotar bruno
    useradd -m -s /bin/bash -c 'Nahuel Ortega' nahuel; anotar nahuel
    useradd --system -M -d "$planillas" -s /usr/sbin/nologin -c 'Servicio de turnos' turnos; anotar turnos
    useradd --system -M -d /nonexistent -s /usr/sbin/nologin -c 'Etiquetas' etiquetas; anotar etiquetas

    # Contraseñas al azar que no se muestran: nadie las necesita.
    local c
    for c in irupe bruno nahuel; do printf '%s:%s\n' "$c" "$(al_azar)" | chpasswd; done
    chage -E 2026-06-01 bruno
    passwd -l nahuel > /dev/null

    # Una clave para nahuel. La parte privada se borra: nadie puede entrar con ella.
    local tmp; tmp=$(mktemp -d)
    ssh-keygen -q -t ecdsa -b 384 -N '' -C 'nahuel@notebook' -f "$tmp/clave"
    install -d -m 700 -o nahuel -g nahuel /home/nahuel/.ssh
    install -m 600 -o nahuel -g nahuel "$tmp/clave.pub" /home/nahuel/.ssh/authorized_keys
    rm -r "$tmp"

    printf 'Lunes: riego. Martes: trasplante.\n' > "$planillas/turnos.txt"
    chown turnos:turnos "$planillas/turnos.txt"
    printf 'Pedido de macetas de marzo\n' > "$planillas/macetas.txt"
    chown nahuel:nahuel "$planillas/macetas.txt"
    echo 'Listo: las cuentas del caso están creadas. La lista del vivero es lista.csv.'
}

servidor() {
    [[ -f $datos/sshd_config ]] || falla 'primero corré: sudo bash vivero.sh prueba'
    if [[ -f $datos/sshd.pid ]] && kill -0 "$(cat "$datos/sshd.pid")" 2> /dev/null; then
        echo 'El servidor de práctica ya está encendido.'
        return
    fi
    install -d -m 755 /run/sshd
    /usr/sbin/sshd -t -f "$datos/sshd_config"
    /usr/sbin/sshd -f "$datos/sshd_config" -E "$datos/sshd.log"
    echo "Servidor de práctica en 127.0.0.1:$puerto, solo para la cuenta «prueba»."
}

prueba() {
    [[ -f $anotadas ]] || falla 'primero corré: sudo bash vivero.sh crear'
    [[ -x /usr/sbin/sshd ]] || falla 'falta el servidor de SSH: sudo apt install openssh-server'
    libres prueba
    [[ ! -e /home/prueba ]] || falla 'quedó /home/prueba de otra vuelta. Empezá de nuevo con borrar y crear.'
    [[ ! -e trabajo/clave ]] || falla 'ya hay una clave en trabajo/. Empezá de nuevo con borrar y crear.'
    local quien=${SUDO_USER:-root} clave
    useradd -m -s /bin/bash -c 'Cuenta de prueba' prueba; anotar prueba
    clave=$(al_azar)
    printf 'prueba:%s\n' "$clave" | chpasswd

    mkdir -p trabajo
    printf '%s\n' "$clave" > trabajo/contrasena.txt
    ssh-keygen -q -t ecdsa -b 384 -N '' -C 'clave de práctica' -f trabajo/clave
    ssh-keygen -q -t ecdsa -b 384 -N '' -C 'servidor de práctica' -f "$datos/clave_servidor"
    install -d -m 700 -o prueba -g prueba /home/prueba/.ssh
    install -m 600 -o prueba -g prueba trabajo/clave.pub /home/prueba/.ssh/authorized_keys
    printf 'Notas de la prueba\n' > "$planillas/notas.txt"
    printf 'Copia vieja\n' > /var/tmp/prueba-copia.txt
    chown prueba:prueba "$planillas/notas.txt" /var/tmp/prueba-copia.txt
    chmod 600 "$planillas/notas.txt"

    cat > "$datos/sshd_config" <<FIN
# Servidor de práctica: no toca /etc/ssh.
ListenAddress 127.0.0.1:$puerto
HostKey $datos/clave_servidor
PidFile $datos/sshd.pid
AllowUsers prueba
PasswordAuthentication yes
KbdInteractiveAuthentication no
# Como en Debian: PAM revisa la cuenta, entre por donde entre.
UsePAM yes
# Sin esto, varios rechazos seguidos frenan también los intentos que tendrían que andar.
PerSourcePenalties no
FIN
    printf '[127.0.0.1]:%s %s\n' "$puerto" "$(cut -d' ' -f1,2 "$datos/clave_servidor.pub")" > trabajo/known_hosts
    cat > trabajo/ssh_config <<FIN
Host con-clave con-contrasena
    HostName 127.0.0.1
    Port $puerto
    User prueba
    UserKnownHostsFile "$aqui/trabajo/known_hosts"
    StrictHostKeyChecking yes
Host con-clave
    IdentityFile "$aqui/trabajo/clave"
    IdentitiesOnly yes
    PreferredAuthentications publickey
Host con-contrasena
    PubkeyAuthentication no
    PreferredAuthentications password
    NumberOfPasswordPrompts 1
FIN
    chown -R "$quien:" trabajo
    chmod 700 trabajo
    chmod 600 trabajo/contrasena.txt
    servidor
    echo 'La contraseña de «prueba» está en trabajo/contrasena.txt.'
}

borrar() {
    [[ -f $anotadas ]] || falla 'no hay nada creado por este script.'
    if [[ -f $datos/sshd.pid ]]; then kill "$(cat "$datos/sshd.pid")" 2> /dev/null || true; fi
    local c uid
    while read -r c uid; do
        if [[ $(id -u "$c" 2> /dev/null) == "$uid" ]]; then
            pkill -KILL -u "$c" || true
            sleep 0.2
            userdel "$c"
        fi
        case $c in irupe|bruno|nahuel|prueba) rm -rf "/home/$c" ;; esac
    done < "$anotadas"
    rm -rf "$datos" "$planillas"
    rm -f /var/tmp/prueba-copia.txt
    rm -f trabajo/clave trabajo/clave.pub trabajo/contrasena.txt trabajo/known_hosts trabajo/ssh_config
    echo 'Listo. Tu tabla sigue en trabajo/.'
    if getent passwd teo > /dev/null; then
        echo 'La cuenta «teo» la creaste vos: si ya no la querés, sudo userdel -r teo'
    fi
}

case ${1:-} in
    crear|prueba|servidor|borrar) controles; "$1" ;;
    *) sed -n '2,6s/^# \{0,1\}//p' "$0"; exit 2 ;;
esac
