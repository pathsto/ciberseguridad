#!/usr/bin/env bash
# Una red de prueba con cuatro network namespaces: taller, agente, servidores y el router r1.
#
# Uso, dentro de tu máquina virtual Linux:
#   sudo bash red.sh armar                  la arma, carga propia/filtro.nft y arranca el servidor
#   sudo bash red.sh probar                 intenta los accesos de propia/accesos.txt
#   sudo bash red.sh ronda N INTERFAZ       captura en esa interfaz de r1 y genera los eventos de la ronda N
#   sudo bash red.sh ronda N apagado        genera los eventos sin capturar nada
#   sudo bash red.sh borrar                 la borra
# Todo queda dentro de los namespaces sr15-*: no toca las interfaces ni las reglas de la máquina.
set -euo pipefail
cd "$(dirname "$0")"
REDES=(taller agente servidores)
R1=sr15-r1
uso() { sed -n '3,10s/^# \{0,1\}//p' "$0" >&2; exit 2; }
en() { local ns=sr15-$1; shift; ip netns exec "$ns" "$@"; }
hay() { local lista; lista=$(ip netns list | awk '{print $1}'); grep -qxF "$1" <<< "$lista"; }

borrar() {
    local ns
    for ns in "$R1" "${REDES[@]/#/sr15-}"; do
        if hay "$ns"; then
            ip netns pids "$ns" | xargs -r kill
            ip netns del "$ns"
        fi
    done
}

conectar() { # RED INTERFAZ PREFIJO
    ip netns add "sr15-$1"
    ip -n "sr15-$1" link set lo up
    ip -n "$R1" link add "$2" type veth peer name eth0 netns "sr15-$1"
    ip -n "$R1" addr add "$3.1/24" dev "$2"
    ip -n "$R1" link set "$2" up
    ip -n "sr15-$1" addr add "$3.10/24" dev eth0
    ip -n "sr15-$1" link set eth0 up
    ip -n "sr15-$1" route add default via "$3.1"
}

armar() {
    borrar
    trap 'echo "No se pudo armar: borro lo que quedó a medias." >&2; borrar' ERR
    ip netns add "$R1"
    ip -n "$R1" link set lo up
    conectar taller taller0 10.15.1
    conectar servidores serv0 10.15.2
    conectar agente agente0 10.15.3
    en r1 sysctl -qw net.ipv4.ip_forward=1
    en r1 nft -f propia/filtro.nft
    install -d -o "$dueno" -g "$grupo" trabajo
    en servidores python3 -I servidor.py "$PWD/trabajo/servidor.txt" "$dueno" "$grupo" > /dev/null 2>&1 &
    sleep 1
    en servidores ss -ltn | grep -q '10.15.2.10:80 ' || { echo 'El servidor no arrancó.' >&2; false; }
    # Las interfaces tardan unos segundos en pasar tráfico.
    local zona intento
    for zona in taller agente; do
        for intento in {1..15}; do
            if [[ $(pedir "$zona" 80 /lista) == 200 ]]; then break; fi
            [[ $intento != 15 ]] || { echo "$zona no llega al servidor." >&2; false; }
            sleep 1
        done
    done
    : > trabajo/servidor.txt
    trap - ERR
    echo 'Armada: taller 10.15.1.10, agente 10.15.3.10, servidor 10.15.2.10.'
}

pedir() { # ZONA PUERTO RUTA: el código de la respuesta, o 000 si no hubo
    en "$1" curl -s -m 2 -o /dev/null -w '%{http_code}' "http://10.15.2.10:$2$3" || true
}

probar() {
    local espera zona puerto codigo mal=0 paso
    while read -r espera zona puerto _; do
        [[ -n $espera && $espera != '#'* ]] || continue
        codigo=$(pedir "$zona" "$puerto" /acceso)
        paso=no; [[ $codigo == 000 ]] || paso=sí
        if [[ $paso == "$espera" ]]; then echo "bien  $zona -> :$puerto  pasa: $paso"
        else echo "MAL   $zona -> :$puerto  pasa: $paso, y se esperaba: $espera"; mal=1; fi
    done < propia/accesos.txt
    return "$mal"
}

eventos() {
    echo "taller, prueba:    $(pedir taller 80 "/prueba-del-sensor?ronda=$1")"
    echo "agente, prueba:    $(pedir agente 80 "/prueba-del-sensor?ronda=$1")"
    echo "agente, /sueldos:  $(pedir agente 80 /sueldos)"
}

ronda() {
    [[ $# == 2 && $1 =~ ^[0-9]+$ ]] || uso
    if [[ $2 == apagado ]]; then eventos "$1"; echo 'Nadie capturó.'; return; fi
    [[ ! -e trabajo/r$1.pcap ]] || { echo "Ya está trabajo/r$1.pcap: usá otro número." >&2; return 1; }
    en r1 tcpdump -i "$2" -U -Z "$(id -un "$dueno")" -w "trabajo/r$1.pcap" 2> "trabajo/r$1.txt" &
    local captura=$!
    sleep 1
    eventos "$1"
    sleep 1
    ip netns pids "$R1" | xargs -r kill -INT || true
    wait "$captura" || true
    chown "$dueno:$grupo" "trabajo/r$1.txt"
    cat "trabajo/r$1.txt"
}

[[ $# -ge 1 ]] || uso
case $1 in armar | probar | ronda | borrar) ;; *) uso ;; esac
[[ $(uname -s) == Linux ]] || { echo 'Va dentro de una máquina virtual Linux.' >&2; exit 2; }
[[ $(id -u) == 0 ]] || { echo 'Hace falta sudo, dentro de tu máquina virtual.' >&2; exit 2; }
dueno=${SUDO_UID:-0} grupo=${SUDO_GID:-0}
if [[ $1 == probar || $1 == ronda ]]; then hay "$R1" || { echo 'La red no está armada: sudo bash red.sh armar' >&2; exit 1; }; fi
"$@"
