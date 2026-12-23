#!/usr/bin/env bash
# La imprenta con IPv4 y con IPv6, simulada con tres network namespaces.
# Todavía no se corrió en ninguna máquina virtual: se escribió con las páginas
# ip-netns(8), ip-link(8), ip-address(8), radvd(8) y radvd.conf(5).
#
#   caja --- eth0 r1 eth1 --- plotter        (r1 manda los anuncios con radvd)
#
# Uso, dentro de tu máquina virtual: sudo bash laboratorio.sh armar [opaca] | ver | sin-ipv4 | borrar
# «armar» deja que el kernel forme las direcciones como viene; «armar opaca»
# le pide a la caja una parte final que no salga de la MAC.
# Todo queda dentro de rd6-caja, rd6-r1 y rd6-plotter y de /run/rd6-lab: no crea
# interfaces ni rutas en la red de la máquina. «armar» borra primero lo suyo,
# así que se puede correr las veces que haga falta.
set -euo pipefail

NOMBRES=(rd6-caja rd6-r1 rd6-plotter)
CARPETA=/run/rd6-lab

existe() {
    local lista
    lista=$(ip netns list | awk '{print $1}')
    grep -qxF "$1" <<< "$lista"
}

borrar() {
    local nombre pid
    for nombre in "${NOMBRES[@]}"; do
        if existe "$nombre"; then
            # Corta radvd y cualquier captura que haya quedado adentro.
            for pid in $(ip netns pids "$nombre"); do kill "$pid" 2> /dev/null || true; done
            ip netns del "$nombre"
        fi
    done
    rm -rf "$CARPETA"
}

armar() {
    local nombre modo=${1:-}
    [[ -z "$modo" || "$modo" == opaca ]] || { echo 'Después de «armar» va «opaca» o nada.' >&2; return 2; }
    command -v radvd > /dev/null || { echo 'Falta radvd: instalalo y volvé a probar.' >&2; return 1; }
    borrar
    trap 'echo "No se pudo armar: borro lo que quedó a medias." >&2; cat "$CARPETA/radvd.log" >&2 2> /dev/null || true; borrar' ERR
    for nombre in "${NOMBRES[@]}"; do
        ip netns add "$nombre"
        ip -n "$nombre" link set lo up
    done

    # Cada veth es un cable: nace con una punta en r1 y la otra en el equipo.
    ip -n rd6-r1 link add eth0 type veth peer name eth0 netns rd6-caja
    ip -n rd6-r1 link add eth1 type veth peer name eth0 netns rd6-plotter

    # MAC reservadas para ejemplos, las mismas de redes/imprenta.txt.
    ip -n rd6-r1 link set dev eth0 address 00:00:5e:00:53:01
    ip -n rd6-r1 link set dev eth1 address 00:00:5e:00:53:02
    ip -n rd6-caja link set dev eth0 address 00:00:5e:00:53:10
    ip -n rd6-plotter link set dev eth0 address 00:00:5e:00:53:30
    if [[ "$modo" == opaca ]]; then ip -n rd6-caja link set dev eth0 addrgenmode random; fi

    ip -n rd6-caja addr add 192.168.10.20/24 dev eth0
    ip -n rd6-r1 addr add 192.168.10.1/24 dev eth0
    ip -n rd6-r1 addr add 192.168.20.1/24 dev eth1
    ip -n rd6-plotter addr add 192.168.20.30/24 dev eth0
    ip -n rd6-r1 addr add 2001:db8:10::1/64 dev eth0
    ip -n rd6-r1 addr add 2001:db8:20::1/64 dev eth1
    ip -n rd6-plotter addr add 2001:db8:20::30/64 dev eth0

    # Estos ajustes son de la red de rd6-r1, no de la máquina.
    ip netns exec rd6-r1 sysctl -qw net.ipv4.ip_forward=1
    ip netns exec rd6-r1 sysctl -qw net.ipv6.conf.all.forwarding=1

    ip -n rd6-r1 link set eth0 up
    ip -n rd6-r1 link set eth1 up
    ip -n rd6-caja link set eth0 up
    ip -n rd6-plotter link set eth0 up
    ip -n rd6-caja route add default via 192.168.10.1
    ip -n rd6-plotter route add default via 192.168.20.1

    mkdir -m 755 "$CARPETA"
    # Un anuncio puede traer la dirección física del router. Acá se le pide a radvd
    # que no la ponga: si llegara una antes del ping, la caja no tendría que preguntarla.
    cat > "$CARPETA/radvd.conf" << 'F'
interface eth0 {
    AdvSendAdvert on;
    MinRtrAdvInterval 3;
    MaxRtrAdvInterval 10;
    AdvSourceLLAddress off;
    prefix 2001:db8:10::/64 { AdvOnLink on; AdvAutonomous on; };
};
interface eth1 {
    AdvSendAdvert on;
    MinRtrAdvInterval 3;
    MaxRtrAdvInterval 10;
    AdvSourceLLAddress off;
    prefix 2001:db8:20::/64 { AdvOnLink on; AdvAutonomous on; };
};
F
    chmod 644 "$CARPETA/radvd.conf"
    # Antes de anunciar, r1 tiene que terminar de comprobar sus direcciones.
    sleep 3
    ip netns exec rd6-r1 radvd -C "$CARPETA/radvd.conf" -p "$CARPETA/radvd.pid" -m logfile -l "$CARPETA/radvd.log"
    trap - ERR

    local vuelta
    for vuelta in {1..20}; do
        if [[ -n "$(ip -n rd6-caja -6 addr show dev eth0 scope global)" ]]; then
            echo "Armado: la caja recibió el anuncio (espera $vuelta)."
            return
        fi
        sleep 1
    done
    echo "Armado, pero la caja no recibió ningún anuncio. Mirá $CARPETA/radvd.log." >&2
    return 1
}

presentes() {
    local nombre
    for nombre in "${NOMBRES[@]}"; do
        if ! existe "$nombre"; then echo "No está $nombre: corré «armar»." >&2; return 1; fi
    done
}

ver() {
    presentes
    local nombre
    for nombre in "${NOMBRES[@]}"; do
        echo "== $nombre"
        ip -n "$nombre" addr show
        ip -n "$nombre" route
        ip -n "$nombre" -6 route
    done
}

# Quita las direcciones de IPv4 de los tres; las rutas que dependían de ellas se van con ellas.
sin_ipv4() {
    presentes
    local nombre
    for nombre in "${NOMBRES[@]}"; do ip -n "$nombre" -4 addr flush scope global; done
    echo 'Los tres quedaron sin IPv4. Para volver, corré «armar».'
}

case "${1:-}" in
    armar | ver | sin-ipv4 | borrar) ;;
    *) echo 'Uso: sudo bash laboratorio.sh armar [opaca] | ver | sin-ipv4 | borrar' >&2; exit 2 ;;
esac
[[ "$(uname -s)" == Linux ]] || { echo 'Va dentro de una máquina virtual Linux.' >&2; exit 2; }
[[ "$(id -u)" == 0 ]] || { echo 'Hace falta sudo, dentro de tu máquina virtual.' >&2; exit 2; }
"${1//-/_}" "${@:2}"
