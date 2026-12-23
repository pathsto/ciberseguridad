#!/usr/bin/env bash
# Una transferencia con demora o con pérdida, con tres network namespaces.
# Todavía no se corrió en ninguna máquina virtual: se escribió con las páginas
# ip-netns(8), veth(4), tc(8), tc-netem(8) y ethtool(8).
#
#   cabina 192.168.90.10 --- r1 --- 192.168.91.20 videoteca
#
# Uso, dentro de tu máquina virtual:
#   sudo bash laboratorio.sh armar | normal | demora | perdida | ver | borrar
# Todo queda dentro de rd9-cabina, rd9-r1 y rd9-videoteca: no cambia la red de la
# máquina. «armar» borra primero esos tres nombres, así que se puede repetir.
# -E: sin eso, la trampa ERR de «armar» no vería una falla de tc dentro de «red».
set -Eeuo pipefail

NOMBRES=(rd9-cabina rd9-r1 rd9-videoteca)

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

# La demora y la pérdida van en r1 y no en cabina: Linux limita cuánto deja en
# cola TCP dentro del equipo que manda, y eso cambiaría la medición.
red() { # red DEMORA [pérdida hacia videoteca]
    local demora=$1
    shift
    tc -n rd9-r1 qdisc replace dev eth0 root netem limit 10000 delay "$demora"
    tc -n rd9-r1 qdisc replace dev eth1 root netem limit 10000 delay "$demora" "$@"
}

normal() { red 10ms; echo 'Ida y vuelta de unos 20 ms, sin pérdida.'; }
demora() { red 110ms; echo 'Ida y vuelta de unos 220 ms, sin pérdida.'; }
perdida() { red 10ms loss 2% seed 9; echo 'Ida y vuelta de unos 20 ms; r1 descarta al azar 2 de cada 100 hacia videoteca.'; }

armar() {
    borrar
    trap 'echo "No se pudo armar: borro lo que quedó a medias." >&2; borrar' ERR
    local nombre
    for nombre in "${NOMBRES[@]}"; do
        ip netns add "$nombre"
        ip -n "$nombre" link set lo up
    done
    ip -n rd9-r1 link add eth0 type veth peer name eth0 netns rd9-cabina
    ip -n rd9-r1 link add eth1 type veth peer name eth0 netns rd9-videoteca

    # Sin esto, el kernel junta varios segmentos y los pasa como uno solo: la
    # captura no mostraría segmentos, y cada descarte se llevaría varios.
    ip netns exec rd9-cabina ethtool -K eth0 tso off gso off gro off
    ip netns exec rd9-r1 ethtool -K eth0 tso off gso off gro off
    ip netns exec rd9-r1 ethtool -K eth1 tso off gso off gro off
    ip netns exec rd9-videoteca ethtool -K eth0 tso off gso off gro off

    ip -n rd9-cabina addr add 192.168.90.10/24 dev eth0
    ip -n rd9-r1 addr add 192.168.90.1/24 dev eth0
    ip -n rd9-r1 addr add 192.168.91.1/24 dev eth1
    ip -n rd9-videoteca addr add 192.168.91.20/24 dev eth0
    ip -n rd9-cabina link set eth0 up
    ip -n rd9-r1 link set eth0 up
    ip -n rd9-r1 link set eth1 up
    ip -n rd9-videoteca link set eth0 up
    ip netns exec rd9-r1 sysctl -qw net.ipv4.ip_forward=1
    ip -n rd9-cabina route add default via 192.168.90.1
    ip -n rd9-videoteca route add default via 192.168.91.1
    red 10ms
    trap - ERR
    echo 'Armado, con ida y vuelta de unos 20 ms.'
}

ver() {
    local nombre
    for nombre in "${NOMBRES[@]}"; do
        if ! existe "$nombre"; then echo "No está $nombre: corré «armar»." >&2; return 1; fi
        echo "== $nombre"
        ip -n "$nombre" -br addr
    done
    echo '== qué hace r1 con lo que sale, y cuántos descartó'
    tc -n rd9-r1 -s qdisc show
}

case "${1:-}" in
    armar | normal | demora | perdida | ver | borrar) ;;
    *) echo 'Uso: sudo bash laboratorio.sh armar | normal | demora | perdida | ver | borrar' >&2; exit 2 ;;
esac
[[ "$(uname -s)" == Linux ]] || { echo 'Va dentro de una máquina virtual Linux.' >&2; exit 2; }
[[ "$(id -u)" == 0 ]] || { echo 'Hace falta sudo, dentro de tu máquina virtual.' >&2; exit 2; }
"$1"
