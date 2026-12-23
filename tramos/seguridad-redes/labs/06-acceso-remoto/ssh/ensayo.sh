#!/usr/bin/env bash
# De acá sale salidas.txt: corre un sshd de verdad, con un usuario común y todo en esta máquina, y prueba las dos líneas.
# Cada equipo es una dirección 127.0.30.x: 10.61.30.13, piezas, acá es 127.0.30.13. Solo en Linux, que las tiene todas.
# Uso: bash ensayo.sh            muestra lo que está en salidas.txt
#      bash ensayo.sh comparar   prueba muchas líneas y compara al servidor con tunel.py
set -euo pipefail
cd "$(dirname "$0")"
aca=$PWD
[[ "$(uname -s)" == Linux ]] || { echo 'Va en Linux: hacen falta varias direcciones 127.x.' >&2; exit 2; }
[[ "$(id -u)" != 0 ]] || { echo 'Corré esto con tu usuario, sin sudo.' >&2; exit 2; }
sshd=$(PATH="$PATH:/usr/sbin" command -v sshd) || { echo 'Falta sshd: en Debian es el paquete openssh-server.' >&2; exit 2; }
umask 077
tmp=$(mktemp -d)
procesos=()
limpiar() { kill "${procesos[@]}" 2> /dev/null || true; wait 2> /dev/null || true; rm -rf "$tmp"; }
trap limpiar EXIT
falla() { echo "FALLA: $*" >&2; cat "$tmp/registro" >&2 2> /dev/null || true; exit 1; }

for k in servidor fuelles rodillos; do ssh-keygen -q -t ecdsa -b 384 -N '' -C "$k" -f "$tmp/$k"; done
cat > "$tmp/sshd_config" << F
ListenAddress 127.0.30.20:2222
HostKey $tmp/servidor
AuthorizedKeysFile $tmp/authorized_keys
PasswordAuthentication no
KbdInteractiveAuthentication no
StrictModes no
PidFile none
LogLevel VERBOSE
F
# Las mismas opciones que authorized_keys, con claves de un rato y las direcciones de esta máquina.
adaptar() {
    local linea
    while read -r linea; do
        case $linea in
            '#'* | '') ;;
            *) echo "${linea%%ecdsa-sha2-*}$(cat "$tmp/${linea##* }.pub")" | sed 's/10\.61\.30\./127.0.30./g' ;;
        esac
    done < "$1"
}
adaptar authorized_keys > "$tmp/authorized_keys"
echo "[127.0.30.20]:2222 $(cut -d' ' -f1,2 "$tmp/servidor.pub")" > "$tmp/known_hosts"
python3 -I servicios.py servir > "$tmp/servicios" & procesos+=($!)
"$sshd" -D -f "$tmp/sshd_config" -E "$tmp/registro" & procesos+=($!)
for _ in $(seq 100); do
    [[ -s $tmp/servicios ]] && (: < /dev/tcp/127.0.30.20/2222) 2> /dev/null && break
    sleep 0.1
done
# Con «fondo=exec con … &», el proceso que queda en $! es ssh, y no una copia de este script.
con() { local clave=$1; shift; ${fondo:-} ssh -F none -o BatchMode=yes -o UserKnownHostsFile="$tmp/known_hosts" -o IdentitiesOnly=yes -b 127.0.50.7 -p 2222 -i "$tmp/$clave" "$@"; }
yo=$(id -un)@127.0.30.20

if [[ "${1:-}" == comparar ]]; then
    clave=$(cat "$tmp/fuelles.pub")
    igual=0
    while read -r opciones; do
        [[ "$opciones" != - ]] || opciones=
        echo "${opciones:+$opciones }$clave" > "$tmp/authorized_keys"
        for destino in '127.0.30.11 8443' '127.0.30.12 8443' '127.0.30.13 8080'; do
            read -r equipo puerto <<< "$destino"
            calculado=$(python3 -I ../tunel.py redirige "$tmp/authorized_keys" fuelles "$equipo" "$puerto")
            visto='el servidor lo rechaza'
            if con fuelles -W "$equipo:$puerto" "$yo" < /dev/null > "$tmp/salida" 2> "$tmp/errores"; then visto='el servidor lo acepta'
            else grep -q 'administratively prohibited' "$tmp/errores" || falla "otro error con «$opciones»: $(cat "$tmp/errores")"; fi
            [[ "$calculado" == "$visto" ]] || falla "«$opciones» a $destino: tunel.py dice «$calculado» y sshd, «$visto»"
            igual=$((igual + 1))
        done
    done << 'F'
-
command="/usr/bin/false"
restrict
restrict,command="/usr/bin/false"
no-port-forwarding
restrict,port-forwarding
port-forwarding,restrict
RESTRICT,Port-Forwarding,permitopen="127.0.30.13:8080"
restrict,permitopen="127.0.30.13:8080"
permitopen="127.0.30.13:8080"
permitopen="127.0.30.13:8443"
permitopen="127.0.30.12:*",command="/usr/bin/false"
permitopen="127.0.30.13:8080",permitopen="127.0.30.11:8443"
permitopen="piezas:8080"
F
    echo "tunel.py y sshd coinciden en $igual pedidos."
    exit 0
fi

# pedir CLAVE EQUIPO PUERTO: abre una redirección con -L, se conecta por ahí y muestra las dos puntas.
pedir() {
    echo
    echo "\$ ssh -N -L 127.0.0.1:18080:$2:$3 -p 2222 -i $1 visitas@127.0.30.20 &"
    fondo=exec con "$1" -N -o ExitOnForwardFailure=yes -L "127.0.0.1:18080:$2:$3" "$yo" 2> "$tmp/errores" & local tunel=$!
    for _ in $(seq 50); do ss -Hltn 'sport = :18080' | grep -q . && break; sleep 0.1; done
    echo '$ python3 servicios.py pedir 127.0.0.1 18080'
    mkfifo "$tmp/soltar"
    python3 -I servicios.py pedir 127.0.0.1 18080 < "$tmp/soltar" > "$tmp/salida" & local cliente=$!
    exec 9> "$tmp/soltar"
    for _ in $(seq 50); do [[ -s $tmp/salida ]] && break; sleep 0.1; done
    cat "$tmp/salida" "$tmp/errores"
    if [[ "${4:-}" == mirar ]]; then
        echo
        echo '$ ss -Htn state established     # mientras sigue abierta; una punta de cada conexión'
        ss -Htn state established | awk '$4 ~ /^127\.0\.30\./ { print "de " $3 " a " $4 }' | sort -r
        echo '(La que sale de 127.0.0.1 la abrió sshd, en puente. Como acá todo es una sola máquina, el sistema le pone esa dirección;'
        echo 'en el taller saldría de la de puente, 10.61.30.20.)'
    fi
    exec 9>&-
    wait "$cliente" || true
    rm "$tmp/soltar"
    kill "$tunel" 2> /dev/null || falla "ssh se cortó antes de tiempo: $(cat "$tmp/errores")"
    wait "$tunel" 2> /dev/null || true
}
ssh -V
echo
echo '== authorized_keys, con las direcciones del ensayo (la clave va cortada)'
cut -c1-150 "$tmp/authorized_keys" | sed -E 's/(ecdsa-sha2-nistp384 .{12}).*/\1…/'
echo
echo '== la clave de fuelles'
pedir fuelles 127.0.30.13 8080
pedir fuelles 127.0.30.12 8443 mirar
echo
echo '== la clave de rodillos'
pedir rodillos 127.0.30.11 8443
pedir rodillos 127.0.30.12 8443
echo
echo '== lo que anotó puente'
sed -n '/Accepted publickey/p; /refused/p; /request was denied/p; /port forward/p' "$tmp/registro" | sed "s/for $(id -un) /for visitas /; s/SHA256:\(.\{6\}\)[^ ]*/SHA256:\1…/" | awk '!v[$0]++'
echo
echo '== lo que permitopen no mira: pedirle a puente que escuche (-R), con la clave de rodillos'
escucha() {
    fondo=exec con rodillos -N -o ExitOnForwardFailure=yes -R 127.0.0.1:19090:127.0.0.1:18080 "$yo" 2> "$tmp/errores" & local tunel=$!
    for _ in $(seq 30); do ss -Hltn 'sport = :19090' | grep -q . && break; kill -0 "$tunel" 2> /dev/null || break; sleep 0.1; done
    ss -Hltn 'sport = :19090' | awk '{ print "puente escucha en " $4 }'
    cat "$tmp/errores"
    kill "$tunel" 2> /dev/null || true; wait "$tunel" 2> /dev/null || true
    # El servidor tarda un momento en soltar el puerto.
    for _ in $(seq 50); do ss -Hltn 'sport = :19090' | grep -q . || return 0; sleep 0.1; done
    falla 'puente siguió escuchando en 19090 después de cortar'
}
echo '$ ssh -N -R 127.0.0.1:19090:127.0.0.1:18080 -p 2222 -i rodillos visitas@127.0.30.20 &'
escucha
echo '-- con «AllowTcpForwarding local» en sshd_config'
kill "${procesos[1]}"; wait "${procesos[1]}" 2> /dev/null || true
echo 'AllowTcpForwarding local' >> "$tmp/sshd_config"
"$sshd" -D -f "$tmp/sshd_config" -E "$tmp/registro" & procesos[1]=$!
for _ in $(seq 100); do (: < /dev/tcp/127.0.30.20/2222) 2> /dev/null && break; sleep 0.1; done
escucha
