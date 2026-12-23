#!/usr/bin/env bash
# Las tres redes de la sociedad de fomento, simuladas con cuatro network namespaces.
# Todavía no se corrió en ninguna máquina virtual: se escribió con las páginas
# ip-netns(8), veth(4) y nft(8).
#
#   trabajo   10.62.10.20 y .21 ------------- [trabajo]   \
#   servicios 10.62.20.10, .20, .40 y .53 --- [servicios]  r1
#   invitados 10.62.30.50 ------------------- [invitados] /
#
# Uso, dentro de tu máquina virtual:
#   sudo bash laboratorio.sh armar | cargar ARCHIVO | sin-reglas | ver | borrar
# Todo queda dentro de rd15-trabajo, rd15-servicios, rd15-invitados y rd15-r1: no
# toca las interfaces, las rutas ni las reglas de la máquina. «armar» borra primero
# esos cuatro nombres. «cargar» y «sin-reglas» vacían solo las reglas de rd15-r1.
set -euo pipefail

REDES=(trabajo servicios invitados)
NOMBRES=(rd15-trabajo rd15-servicios rd15-invitados rd15-r1)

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

# Un namespace hace de todos los equipos de su red: tiene una dirección por cada uno.
equipos_de() {
    case "$1" in
        trabajo) echo 10 20 21 ;;
        servicios) echo 20 10 20 40 53 ;;
        invitados) echo 30 50 ;;
    esac
}

armar() {
    borrar
    trap 'echo "No se pudo armar: borro lo que quedó a medias." >&2; borrar' ERR
    local nombre red numero equipo equipos
    for nombre in "${NOMBRES[@]}"; do
        ip netns add "$nombre"
        ip -n "$nombre" link set lo up
    done
    for red in "${REDES[@]}"; do
        read -r numero equipos <<< "$(equipos_de "$red")"
        # Las puntas del router se llaman como en las reglas: trabajo, servicios e invitados.
        ip -n rd15-r1 link add "$red" type veth peer name eth0 netns "rd15-$red"
        # «nodad» saltea la espera para comprobar que la dirección esté libre:
        # acá las elegimos nosotros.
        ip -n rd15-r1 addr add "10.62.$numero.1/24" dev "$red"
        ip -n rd15-r1 addr add "2001:db8:62:$numero::1/64" dev "$red" nodad
        for equipo in $equipos; do
            ip -n "rd15-$red" addr add "10.62.$numero.$equipo/24" dev eth0
            ip -n "rd15-$red" addr add "2001:db8:62:$numero::$equipo/64" dev eth0 nodad
        done
        ip -n rd15-r1 link set "$red" up
        ip -n "rd15-$red" link set eth0 up
        ip -n "rd15-$red" route add default via "10.62.$numero.1"
        ip -n "rd15-$red" -6 route add default via "2001:db8:62:$numero::1"
    done
    # Estos ajustes son de la red de rd15-r1, no de la máquina.
    ip netns exec rd15-r1 sysctl -qw net.ipv4.ip_forward=1
    ip netns exec rd15-r1 sysctl -qw net.ipv6.conf.all.forwarding=1
    trap - ERR
    echo 'Armado, sin ninguna regla: r1 reenvía todo. Probá así primero, y después «cargar».'
}

hay_router() {
    existe rd15-r1 || { echo 'No está rd15-r1: corré «armar».' >&2; return 1; }
}

cargar() {
    [[ -f "${1:-}" ]] || { echo 'Falta el archivo: sudo bash laboratorio.sh cargar trabajo/reglas.nft' >&2; return 2; }
    hay_router
    ip netns exec rd15-r1 nft -c -f "$1"     # -c revisa la sintaxis sin cambiar nada
    ip netns exec rd15-r1 nft flush ruleset
    ip netns exec rd15-r1 nft -f "$1"
    echo "Cargado en rd15-r1: $1"
}

sin-reglas() {
    hay_router
    ip netns exec rd15-r1 nft flush ruleset
    echo 'rd15-r1 quedó sin reglas: reenvía todo entre las tres redes de prueba.'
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
    echo '== reglas de rd15-r1'
    ip netns exec rd15-r1 nft list ruleset
}

case "${1:-}" in
    armar | cargar | sin-reglas | ver | borrar) ;;
    *) echo 'Uso: sudo bash laboratorio.sh armar | cargar ARCHIVO | sin-reglas | ver | borrar' >&2; exit 2 ;;
esac
[[ "$(uname -s)" == Linux ]] || { echo 'Va dentro de una máquina virtual Linux.' >&2; exit 2; }
[[ "$(id -u)" == 0 ]] || { echo 'Hace falta sudo, dentro de tu máquina virtual.' >&2; exit 2; }
"$@"
