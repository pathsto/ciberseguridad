#!/usr/bin/env bash
# La red de la veterinaria con un servidor y un cliente DHCP de verdad,
# simulada con cuatro network namespaces.
# Todavía no se corrió en ninguna máquina virtual: se escribió con las páginas
# ip-netns(8), veth(4), ip-link(8), dnsmasq(8) y dhcpcd(8).
#
#   recepcion ---+--------+--- servidor 10.40.0.2 (dnsmasq)
#                | switch |
#                +--------+--- router 10.40.0.1 (y detrás, turnos 10.40.7.20)
#
# Uso, dentro de tu máquina virtual:
#   sudo bash laboratorio.sh armar | pedir | servidor mal|bien|apagado | ver | borrar
# Todo queda dentro de los cuatro namespaces rd10-..., de /run/rd10-lab y de los
# archivos de dhcpcd para la interfaz rd10c. No cambia la red, el nombre ni el
# resolv.conf de la máquina. «armar» borra primero lo suyo: se puede repetir.
set -euo pipefail

NOMBRES=(rd10-switch rd10-recepcion rd10-servidor rd10-router)
CARPETA=/run/rd10-lab
# dhcpcd guarda archivos por nombre de interfaz: este no choca con uno de la máquina.
CABLE=rd10c

existe() {
    local lista
    lista=$(ip netns list | awk '{print $1}')
    grep -qxF "$1" <<< "$lista"
}

terminar() {
    # Corta los programas de un namespace y espera a que salgan. Con un segundo
    # dato, solo los de ese nombre: así no corta la captura que tengas abierta.
    local vuelta pid pids
    for vuelta in 1 2 3 4 5; do
        pids=()
        for pid in $(ip netns pids "$1"); do
            if [[ -z "${2:-}" || "$(cat "/proc/$pid/comm" 2> /dev/null)" == "$2" ]]; then pids+=("$pid"); fi
        done
        ((${#pids[@]})) || return 0
        if ((vuelta < 5)); then kill "${pids[@]}" 2> /dev/null || true; else kill -9 "${pids[@]}" 2> /dev/null || true; fi
        sleep 0.5
    done
}

borrar() {
    local nombre
    for nombre in "${NOMBRES[@]}"; do
        if existe "$nombre"; then
            terminar "$nombre"
            ip netns del "$nombre"
        fi
    done
    rm -rf "$CARPETA"
    rm -f "/var/lib/dhcpcd/$CABLE.lease"
}

servidor() {
    local opciones=()
    case "${1:-}" in
        # Sin la opción router, dnsmasq entrega su propia dirección como router.
        mal) ;;
        bien) opciones=(--dhcp-option=option:router,10.40.0.1) ;;
        apagado) terminar rd10-servidor dnsmasq; echo 'Servidor apagado.'; return ;;
        *) echo 'Va: servidor mal, servidor bien o servidor apagado.' >&2; return 2 ;;
    esac
    terminar rd10-servidor dnsmasq
    # --port=0: solo DHCP, sin DNS. La duración es la mínima que acepta dnsmasq.
    ip netns exec rd10-servidor dnsmasq --conf-file=/dev/null --port=0 --user=root \
        --interface=eth0 --bind-interfaces --dhcp-authoritative \
        --dhcp-range=10.40.0.114,10.40.0.150,255.255.255.0,2m \
        --dhcp-option=option:dns-server,10.40.0.2 ${opciones[@]+"${opciones[@]}"} \
        --dhcp-leasefile="$CARPETA/entregadas" --pid-file="$CARPETA/dnsmasq.pid" \
        --log-dhcp --log-facility="$CARPETA/dnsmasq.log"
    echo "Servidor andando ($1). Su registro: $CARPETA/dnsmasq.log"
}

armar() {
    local programa nombre i final
    for programa in dnsmasq dhcpcd; do
        command -v "$programa" > /dev/null || { echo "Falta $programa: instalalo y volvé a probar." >&2; return 1; }
    done
    borrar
    trap 'echo "No se pudo armar: borro lo que quedó a medias." >&2; borrar' ERR
    trap 'trap "" INT TERM; echo "Interrumpido: borro lo que quedó a medias." >&2; borrar; exit 130' INT TERM
    for nombre in "${NOMBRES[@]}"; do
        ip netns add "$nombre"
        # Sin IPv6, para que en la captura quede solo lo que interesa.
        ip netns exec "$nombre" sysctl -qe -w net.ipv6.conf.all.disable_ipv6=1
        ip netns exec "$nombre" sysctl -qe -w net.ipv6.conf.default.disable_ipv6=1
        # El servidor no es un router: que no reenvíe aunque la máquina lo haga.
        ip netns exec "$nombre" sysctl -qw net.ipv4.ip_forward=0
        ip -n "$nombre" link set lo up
    done
    ip -n rd10-switch link add br0 type bridge stp_state 0 mcast_snooping 0
    ip -n rd10-switch link set br0 up

    ip -n rd10-switch link add p1 type veth peer name "$CABLE" netns rd10-recepcion
    ip -n rd10-switch link add p2 type veth peer name eth0 netns rd10-servidor
    ip -n rd10-switch link add p3 type veth peer name eth0 netns rd10-router
    ip -n rd10-recepcion link set "$CABLE" address 00:00:5e:00:53:21
    ip -n rd10-servidor link set eth0 address 00:00:5e:00:53:02
    ip -n rd10-router link set eth0 address 00:00:5e:00:53:01
    for i in 1 2 3; do
        ip -n rd10-switch link set "p$i" master br0
        ip -n rd10-switch link set "p$i" up
    done
    ip -n rd10-servidor addr add 10.40.0.2/24 dev eth0
    ip -n rd10-router addr add 10.40.0.1/24 dev eth0
    # turnos vive en el propio router, para no armar otra red más.
    ip -n rd10-router addr add 10.40.7.20/32 dev lo
    ip -n rd10-recepcion link set "$CABLE" up
    ip -n rd10-servidor link set eth0 up
    ip -n rd10-router link set eth0 up

    mkdir -m 755 "$CARPETA"
    servidor mal
    trap - ERR INT TERM
    echo 'Armado. recepcion todavía no tiene dirección: corré «pedir».'
}

pedir() {
    # Empieza de cero, como un equipo que no recuerda ninguna dirección.
    terminar rd10-recepcion dhcpcd
    rm -f "/var/lib/dhcpcd/$CABLE.lease"
    ip -n rd10-recepcion addr flush dev "$CABLE"
    # /bin/true en lugar de sus scripts: son los que tocan resolv.conf y el nombre
    # de la máquina, que no están separados por el namespace de red.
    ip netns exec rd10-recepcion dhcpcd --config /dev/null --script /bin/true \
        --ipv4only --noipv4ll --timeout 20 \
        --option subnet_mask --option routers --option domain_name_servers "$CABLE" \
        || echo 'dhcpcd terminó con un error: leé el mensaje de arriba.' >&2
    ver
}

ver() {
    echo '== recepcion'
    ip -n rd10-recepcion -4 addr show dev "$CABLE"
    ip -n rd10-recepcion route
    echo '== lo que anotó el servidor'
    cat "$CARPETA/entregadas" 2> /dev/null || echo 'nada todavía'
}

case "${1:-}" in
    armar | pedir | servidor | ver | borrar) ;;
    *) echo 'Uso: sudo bash laboratorio.sh armar | pedir | servidor mal|bien|apagado | ver | borrar' >&2; exit 2 ;;
esac
[[ "$(uname -s)" == Linux ]] || { echo 'Va dentro de una máquina virtual Linux.' >&2; exit 2; }
[[ "$(id -u)" == 0 ]] || { echo 'Hace falta sudo, dentro de tu máquina virtual.' >&2; exit 2; }
# Un dhcpcd en modo general atiende órdenes en este socket (dhcpcd(8), «FILES»).
# Es un archivo y el namespace de red no lo separa: el cliente del laboratorio le
# pasaría la orden al de la máquina. Por eso se corta acá, antes de tocar nada.
if [[ "$1" == armar || "$1" == pedir ]] && [[ -S /run/dhcpcd/sock ]]; then
    echo 'Esta máquina ya usa dhcpcd para su propia red: seguí por la vía sin máquina virtual.' >&2
    exit 1
fi
if [[ "$1" != armar && "$1" != borrar ]]; then
    for nombre in "${NOMBRES[@]}"; do
        existe "$nombre" || { echo "No está $nombre: corré «armar»." >&2; exit 1; }
    done
fi
"$@"
