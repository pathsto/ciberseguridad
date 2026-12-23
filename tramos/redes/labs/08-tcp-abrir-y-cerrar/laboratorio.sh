#!/usr/bin/env bash
# Dos equipos y un router, simulados con tres network namespaces.
# Todavía no se corrió en ninguna máquina virtual: se escribió con las páginas
# ip-netns(8), veth(4) e ip-route(8).
#
#   estudio 192.168.30.20 --- r1 --- 192.168.40.10 fonoteca
#
# Uso, dentro de tu máquina virtual: sudo bash laboratorio.sh armar | ver | borrar
# Todo queda dentro de rd8-estudio, rd8-r1 y rd8-fonoteca: no crea interfaces ni
# rutas en la red de la máquina. «armar» borra primero esos tres nombres, así
# que se puede correr las veces que haga falta.
set -euo pipefail

NOMBRES=(rd8-estudio rd8-r1 rd8-fonoteca)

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

    # Cada veth es un cable: nace con una punta en r1 y la otra en el equipo.
    ip -n rd8-r1 link add eth0 type veth peer name eth0 netns rd8-estudio
    ip -n rd8-r1 link add eth1 type veth peer name eth0 netns rd8-fonoteca

    ip -n rd8-estudio addr add 192.168.30.20/24 dev eth0
    ip -n rd8-r1 addr add 192.168.30.1/24 dev eth0
    ip -n rd8-r1 addr add 192.168.40.1/24 dev eth1
    ip -n rd8-fonoteca addr add 192.168.40.10/24 dev eth0

    ip -n rd8-estudio link set eth0 up
    ip -n rd8-r1 link set eth0 up
    ip -n rd8-r1 link set eth1 up
    ip -n rd8-fonoteca link set eth0 up

    # Este ajuste es de la red de rd8-r1, no de la máquina.
    ip netns exec rd8-r1 sysctl -qw net.ipv4.ip_forward=1
    ip -n rd8-estudio route add default via 192.168.30.1
    trap - ERR
    echo 'Armado. A la fonoteca le falta la ruta de vuelta, a propósito.'
}

ver() {
    local nombre
    for nombre in "${NOMBRES[@]}"; do
        if ! existe "$nombre"; then echo "No está $nombre: corré «armar»." >&2; return 1; fi
        echo "== $nombre"
        ip -n "$nombre" -br addr
        ip -n "$nombre" route
    done
}

case "${1:-}" in
    armar | ver | borrar) ;;
    *) echo 'Uso: sudo bash laboratorio.sh armar | ver | borrar' >&2; exit 2 ;;
esac
[[ "$(uname -s)" == Linux ]] || { echo 'Va dentro de una máquina virtual Linux.' >&2; exit 2; }
[[ "$(id -u)" == 0 ]] || { echo 'Hace falta sudo, dentro de tu máquina virtual.' >&2; exit 2; }
"$1"
