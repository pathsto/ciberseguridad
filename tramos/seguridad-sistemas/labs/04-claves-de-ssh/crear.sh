#!/usr/bin/env bash
# Crea el servidor de práctica y lo arranca. Todo queda en la carpeta trabajo/.
# Uso: bash crear.sh        Si el puerto 2222 está ocupado: PUERTO=2223 bash crear.sh
source "$(dirname "$0")/comun.sh"
numero=${PUERTO:-2222}
[[ $numero =~ ^[0-9]+$ ]] && ((numero > 1023 && numero < 65536)) || aviso 'El puerto tiene que ser un número entre 1024 y 65535.'
[[ ! $aca =~ [^A-Za-z0-9/._-] ]] || aviso "La ruta de esta carpeta tiene espacios o signos: $aca
Copiá la carpeta del laboratorio a otro lugar, por ejemplo a tu carpeta personal, y probá de nuevo."
# sshd no usa una lista de claves que otra cuenta pueda cambiar: mira cada carpeta, desde ahí hasta tu carpeta personal.
subiendo=$aca
while true; do
    [[ -z $(find "$subiendo" -maxdepth 0 \( -perm /022 -o ! -user "$(id -u)" ! -user 0 \)) ]] ||
        aviso "Otras cuentas pueden cambiar la carpeta $subiendo, y sshd rechazaría las claves.
Si es tuya, corré: chmod go-w $subiendo    Si no, copiá el laboratorio a tu carpeta personal."
    [[ $subiendo != "$HOME" && $subiendo != / ]] || break
    subiendo=$(dirname "$subiendo")
done
[[ ! -e $servidor ]] || aviso 'Ya hay un servidor en trabajo/. Seguí con el próximo paso, o empezá de nuevo como dice el README.'
! escucha "$numero" || aviso "El puerto $numero está ocupado. Probá con otro: PUERTO=2223 bash crear.sh"
mkdir -p "$servidor/sshd_config.d"

# La clave del servidor y las de las dos tablets de mantenimiento. P-384, sin frase.
ssh-keygen -q -t ecdsa -b 384 -N '' -C esclusa -f "$servidor/clave_host"
for t in a b; do
    ssh-keygen -q -t ecdsa -b 384 -N '' -C tablet-mantenimiento -f "$trabajo/tablet-$t"
done
# Las dos entran, en un orden al azar, y una de las dos se perdió.
if ((RANDOM % 2)); then orden=(a b); else orden=(b a); fi
cat "$trabajo/tablet-${orden[0]}.pub" "$trabajo/tablet-${orden[1]}.pub" > "$servidor/authorized_keys"
if ((RANDOM % 2)); then perdida=a; else perdida=b; fi
{
    echo 'Aviso de pérdida (ficticio). Se perdió una tablet de mantenimiento.'
    echo 'La otra se sigue usando todos los días. La huella de la clave perdida es:'
    ssh-keygen -lf "$trabajo/tablet-$perdida.pub" | cut -d' ' -f2
} > "$trabajo/perdida.txt"

echo "$numero" > "$servidor/puerto.txt"
cat > "$servidor/sshd_config" <<FIN
# Configuración del sshd de práctica. La de un Debian está en /etc/ssh/sshd_config.
Include $servidor/sshd_config.d/*.conf

# Solo escucha en esta computadora.
ListenAddress 127.0.0.1
Port $numero

# Archivos de la práctica.
HostKey $servidor/clave_host
AuthorizedKeysFile $servidor/authorized_keys
PidFile $servidor/sshd.pid

# Anota también por qué rechaza una clave. Es solo para la práctica: DEBUG anota de más.
# Con VERBOSE queda la huella de cada clave que se presenta, y no el motivo.
LogLevel DEBUG

# Corre con un usuario común: no puede usar PAM ni comprobar contraseñas.
UsePAM no

# Quién puede entrar.
PubkeyAuthentication yes
PasswordAuthentication yes
FIN
cat > "$servidor/sshd_config.d/10-instalacion.conf" <<FIN
# Lo dejó el programa que instaló el equipo.
PasswordAuthentication yes
FIN
# Los sshd nuevos frenan un rato a quien falla varias veces. Los anteriores no conocen la opción y no arrancarían con ella.
if "$sshd" -T -f "$servidor/sshd_config" -o PerSourcePenalties=no > /dev/null 2>&1; then
    cat >> "$servidor/sshd_config" <<FIN

# Solo para la práctica: acá vas a fallar a propósito muchas veces seguidas.
# En un servidor de verdad no pongas esta línea.
PerSourcePenalties no
FIN
fi

cat > "$trabajo/cliente.conf" <<FIN
# Configuración del cliente, solo para esta práctica. No toca tu carpeta ~/.ssh.
Host esclusa
    HostName 127.0.0.1
    Port $numero
    UserKnownHostsFile $trabajo/known_hosts
    GlobalKnownHostsFile /dev/null
    IdentitiesOnly yes
    IdentityAgent none
FIN
bash servidor.sh iniciar
echo "Todo quedó en $trabajo"
