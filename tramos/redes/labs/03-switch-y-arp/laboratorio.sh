#!/usr/bin/env bash
# Cuatro equipos unidos por un switch, simulados con cinco network namespaces.
# Todavía no se corrió en ninguna máquina virtual: se escribió con las páginas
# ip-netns(8), veth(4), ip-link(8), bridge(8) e ip-neighbour(8).
#
#   edicion .20 --- p1 +--------+ p3 --- notebook .40
#                      | switch |
#   impresora .30 - p2 +--------+ p4 --- router .1     (red 192.168.30.0/24)
#
# Uso, dentro de tu máquina virtual: sudo bash laboratorio.sh armar | ver | borrar
# Todo queda dentro de los cinco namespaces rd3-...: no crea interfaces ni
# rutas en la red de la máquina. «armar» borra primero esos cinco nombres, así
# que se puede correr las veces que haga falta.
set -euo pipefail

EQUIPOS=(rd3-edicion rd3-impresora rd3-notebook rd3-router)
NOMBRES=(rd3-switch "${EQUIPOS[@]}")
FINALES=(20 30 40 1)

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
    # Con Ctrl+C también borra; otro Ctrl+C en el medio no lo interrumpe.
    trap 'trap "" INT TERM; echo "Interrumpido: borro lo que quedó a medias." >&2; borrar; exit 130' INT TERM
    local nombre i puerto final
    for nombre in "${NOMBRES[@]}"; do
        ip netns add "$nombre"
        # Sin IPv6: al encenderse manda tramas propias y el switch aprendería
        # las direcciones antes de que empieces. Vale solo para ese namespace.
        ip netns exec "$nombre" sysctl -qe -w net.ipv6.conf.all.disable_ipv6=1
        ip netns exec "$nombre" sysctl -qe -w net.ipv6.conf.default.disable_ipv6=1
        ip -n "$nombre" link set lo up
    done

    # El switch es un bridge de Linux, sin dirección IP.
    ip -n rd3-switch link add br0 type bridge stp_state 0 mcast_snooping 0
    ip -n rd3-switch link set br0 up

    # Un cable por equipo: una punta es un puerto del switch, la otra es su eth0.
    for i in "${!EQUIPOS[@]}"; do
        nombre=${EQUIPOS[i]} puerto=p$((i + 1)) final=${FINALES[i]}
        ip -n rd3-switch link add "$puerto" type veth peer name eth0 netns "$nombre"
        ip -n "$nombre" link set eth0 address "00:00:5e:00:53:$(printf '%02d' "$final")"
        ip -n "$nombre" addr add "192.168.30.$final/24" dev eth0
        ip -n rd3-switch link set "$puerto" master br0
        ip -n rd3-switch link set "$puerto" up
        ip -n "$nombre" link set eth0 up
    done

    # La dirección de «otra red» vive en el propio router, para no armar otra más.
    ip -n rd3-router addr add 198.51.100.7/32 dev lo
    ip -n rd3-edicion route add default via 192.168.30.1
    trap - ERR INT TERM
    echo 'Armado: cuatro equipos y un switch.'
}

ver() {
    local nombre
    for nombre in "${NOMBRES[@]}"; do
        if ! existe "$nombre"; then echo "No está $nombre: corré «armar»." >&2; return 1; fi
    done
    echo '== tabla del switch (lo que aprendió)'
    bridge -n rd3-switch fdb show br br0 dynamic
    for nombre in "${EQUIPOS[@]}"; do
        echo "== vecinos de $nombre"
        ip -n "$nombre" neigh show
    done
}

case "${1:-}" in
    armar | ver | borrar) ;;
    *) echo 'Uso: sudo bash laboratorio.sh armar | ver | borrar' >&2; exit 2 ;;
esac
[[ "$(uname -s)" == Linux ]] || { echo 'Va dentro de una máquina virtual Linux.' >&2; exit 2; }
[[ "$(id -u)" == 0 ]] || { echo 'Hace falta sudo, dentro de tu máquina virtual.' >&2; exit 2; }
"$1"
