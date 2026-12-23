#!/usr/bin/env bash
# La red de la clínica, simulada con cuatro network namespaces.
# Todavía no se corrió en ninguna máquina virtual: se escribió con las páginas
# ip-netns(8), veth(4), ip-route(8), ping(8) y nft(8).
#
#   recepcion 192.168.50.20 --- r1 --- MTU 1400 --- r2 --- 192.168.60.30 placas
#
# Uso, dentro de tu máquina virtual:
#   sudo bash laboratorio.sh armar | ver | callar | hablar | borrar
# Todo queda dentro de rd5-recepcion, rd5-r1, rd5-r2 y rd5-placas: no crea
# interfaces, rutas ni filtros en la red de la máquina. «armar» borra primero
# esos cuatro nombres, así que se puede correr las veces que haga falta.
set -euo pipefail

NOMBRES=(rd5-recepcion rd5-r1 rd5-r2 rd5-placas)

existe() {
    local lista
    lista=$(ip netns list | awk '{print $1}')
    grep -qxF "$1" <<< "$lista"
}

borrar() {
    local nombre
    for nombre in "${NOMBRES[@]}"; do
        if existe "$nombre"; then ip netns del "$nombre"; fi
    done
}

armar() {
    borrar
    trap 'echo "No se pudo armar: borro lo que quedó a medias." >&2; borrar' ERR
    local nombre
    for nombre in "${NOMBRES[@]}"; do
        ip netns add "$nombre"
        ip -n "$nombre" link set lo up
    done

    # Cada veth es un cable: nace con una punta en un router y la otra en su vecino.
    ip -n rd5-r1 link add eth0 type veth peer name eth0 netns rd5-recepcion
    ip -n rd5-r1 link add eth1 type veth peer name eth0 netns rd5-r2
    ip -n rd5-r2 link add eth1 type veth peer name eth0 netns rd5-placas

    # El enlace angosto: las dos puntas con el mismo MTU.
    ip -n rd5-r1 link set eth1 mtu 1400
    ip -n rd5-r2 link set eth0 mtu 1400

    ip -n rd5-recepcion addr add 192.168.50.20/24 dev eth0
    ip -n rd5-r1 addr add 192.168.50.1/24 dev eth0
    ip -n rd5-r1 addr add 10.5.0.1/30 dev eth1
    ip -n rd5-r2 addr add 10.5.0.2/30 dev eth0
    ip -n rd5-r2 addr add 192.168.60.1/24 dev eth1
    ip -n rd5-placas addr add 192.168.60.30/24 dev eth0

    ip -n rd5-recepcion link set eth0 up
    ip -n rd5-r1 link set eth0 up
    ip -n rd5-r1 link set eth1 up
    ip -n rd5-r2 link set eth0 up
    ip -n rd5-r2 link set eth1 up
    ip -n rd5-placas link set eth0 up

    # Estos ajustes son de la red de cada router, no de la máquina.
    ip netns exec rd5-r1 sysctl -qw net.ipv4.ip_forward=1
    ip netns exec rd5-r2 sysctl -qw net.ipv4.ip_forward=1
    ip -n rd5-recepcion route add default via 192.168.50.1
    ip -n rd5-r1 route add 192.168.60.0/24 via 10.5.0.2
    ip -n rd5-r2 route add 192.168.50.0/24 via 10.5.0.1
    ip -n rd5-placas route add default via 192.168.60.1
    trap - ERR
    echo 'Armado.'
}

ver() {
    local nombre
    for nombre in "${NOMBRES[@]}"; do
        if ! existe "$nombre"; then echo "No está $nombre: corré «armar»." >&2; return 1; fi
        echo "== $nombre"
        ip -n "$nombre" -br addr
        ip -n "$nombre" link | grep -o 'eth[0-9].*mtu [0-9]*' || true
        ip -n "$nombre" route
    done
}

# r1 deja de mandar y de pasar estos dos avisos. Muestra un error de configuración.
callar() {
    hablar
    ip netns exec rd5-r1 nft -f - << 'N'
table ip avisos {
    chain propios {
        type filter hook output priority 0; policy accept;
        icmp type { destination-unreachable, time-exceeded } drop
    }
    chain ajenos {
        type filter hook forward priority 0; policy accept;
        icmp type { destination-unreachable, time-exceeded } drop
    }
}
N
    echo 'r1 ya no manda ni deja pasar esos avisos.'
}

hablar() {
    if ip netns exec rd5-r1 nft list table ip avisos > /dev/null 2>&1; then
        ip netns exec rd5-r1 nft delete table ip avisos
    fi
}

case "${1:-}" in
    armar | ver | callar | hablar | borrar) ;;
    *) echo 'Uso: sudo bash laboratorio.sh armar | ver | callar | hablar | borrar' >&2; exit 2 ;;
esac
[[ "$(uname -s)" == Linux ]] || { echo 'Va dentro de una máquina virtual Linux.' >&2; exit 2; }
[[ "$(id -u)" == 0 ]] || { echo 'Hace falta sudo, dentro de tu máquina virtual.' >&2; exit 2; }
"$1"
