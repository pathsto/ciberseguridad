#!/usr/bin/env bash
# El router de la librería, simulado con tres network namespaces.
# Todavía no se corrió en ninguna máquina virtual: se escribió con las páginas
# ip-netns(8), veth(4) y nft(8).
#
#   adentro 192.168.30.20 y .80 --- [dentro] r1 [fuera] --- 203.0.113.6 afuera
#
# Uso, dentro de tu máquina virtual:
#   sudo bash laboratorio.sh armar | cargar ARCHIVO | ver | borrar
# Todo queda dentro de rd14-adentro, rd14-r1 y rd14-afuera: no toca las
# interfaces, las rutas ni las reglas de la máquina. «armar» borra primero esos
# tres nombres. «cargar» vacía las reglas de rd14-r1 antes de poner las nuevas.
set -euo pipefail

NOMBRES=(rd14-adentro rd14-r1 rd14-afuera)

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

    # Las dos puntas del router se llaman como en las reglas: dentro y fuera.
    ip -n rd14-r1 link add dentro type veth peer name eth0 netns rd14-adentro
    ip -n rd14-r1 link add fuera type veth peer name eth0 netns rd14-afuera

    # Un solo equipo hace de caja (.20) y de catálogo (.80). «nodad» saltea la
    # espera para comprobar que la dirección esté libre: acá la elegimos nosotros.
    ip -n rd14-adentro addr add 192.168.30.20/24 dev eth0
    ip -n rd14-adentro addr add 192.168.30.80/24 dev eth0
    ip -n rd14-adentro addr add 2001:db8:30::20/64 dev eth0 nodad
    ip -n rd14-adentro addr add 2001:db8:30::80/64 dev eth0 nodad
    ip -n rd14-r1 addr add 192.168.30.1/24 dev dentro
    ip -n rd14-r1 addr add 2001:db8:30::1/64 dev dentro nodad
    ip -n rd14-r1 addr add 203.0.113.5/24 dev fuera
    ip -n rd14-r1 addr add 2001:db8:f::5/64 dev fuera nodad
    ip -n rd14-afuera addr add 203.0.113.6/24 dev eth0
    ip -n rd14-afuera addr add 2001:db8:f::6/64 dev eth0 nodad

    ip -n rd14-adentro link set eth0 up
    ip -n rd14-r1 link set dentro up
    ip -n rd14-r1 link set fuera up
    ip -n rd14-afuera link set eth0 up

    # Estos ajustes son de la red de rd14-r1, no de la máquina.
    ip netns exec rd14-r1 sysctl -qw net.ipv4.ip_forward=1
    ip netns exec rd14-r1 sysctl -qw net.ipv6.conf.all.forwarding=1

    ip -n rd14-adentro route add default via 192.168.30.1
    ip -n rd14-adentro -6 route add default via 2001:db8:30::1
    # En IPv6 no hay traducción: el de afuera necesita saber por dónde se llega adentro.
    ip -n rd14-afuera -6 route add 2001:db8:30::/64 via 2001:db8:f::5
    trap - ERR
    echo 'Armado, sin ninguna regla: r1 reenvía todo. Seguí con «cargar».'
}

cargar() {
    [[ -f "${1:-}" ]] || { echo 'Falta el archivo: sudo bash laboratorio.sh cargar trabajo/reglas.nft' >&2; return 2; }
    existe rd14-r1 || { echo 'No está rd14-r1: corré «armar».' >&2; return 1; }
    ip netns exec rd14-r1 nft -c -f "$1"     # -c revisa la sintaxis sin cambiar nada
    ip netns exec rd14-r1 nft flush ruleset
    ip netns exec rd14-r1 nft -f "$1"
    echo "Cargado en rd14-r1: $1"
}

ver() {
    local nombre
    for nombre in "${NOMBRES[@]}"; do
        if ! existe "$nombre"; then echo "No está $nombre: corré «armar»." >&2; return 1; fi
        echo "== $nombre"
        ip -n "$nombre" -br addr
        ip -n "$nombre" route
        ip -n "$nombre" -6 route
    done
    echo '== reglas de rd14-r1'
    ip netns exec rd14-r1 nft list ruleset
}

case "${1:-}" in
    armar | cargar | ver | borrar) ;;
    *) echo 'Uso: sudo bash laboratorio.sh armar | cargar ARCHIVO | ver | borrar' >&2; exit 2 ;;
esac
[[ "$(uname -s)" == Linux ]] || { echo 'Va dentro de una máquina virtual Linux.' >&2; exit 2; }
[[ "$(id -u)" == 0 ]] || { echo 'Hace falta sudo, dentro de tu máquina virtual.' >&2; exit 2; }
"$@"
