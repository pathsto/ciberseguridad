#!/usr/bin/env bash
# El router de la velería, simulado con cuatro network namespaces.
# Todavía no se corrió en ninguna máquina virtual: se escribió con las páginas
# ip-netns(8), veth(4) y nft(8).
#
# Uso, dentro de tu máquina virtual:
#   sudo bash laboratorio.sh armar | cargar ARCHIVO | guardar | volver | probar | ver | borrar
# Todo queda dentro de sr04-oficina, sr04-taller, sr04-servidores y sr04-r1: no toca
# las interfaces, las rutas ni las reglas de la máquina.
set -euo pipefail
cd "$(dirname "$0")"

LADOS=(oficina taller servidores)
R1=sr04-r1
COPIA=trabajo/antes.nft

existe() {
    local lista
    lista=$(ip netns list | awk '{print $1}')
    grep -qxF "$1" <<< "$lista"
}

borrar() {
    local nombre
    for nombre in "$R1" "${LADOS[@]/#/sr04-}"; do
        if ! existe "$nombre"; then continue; fi
        # Los programas que quedaron escuchando adentro son solo los de «probar».
        ip netns pids "$nombre" | xargs -r kill
        ip netns del "$nombre"
    done
}

armar() {
    borrar
    trap 'echo "No se pudo armar: borro lo que quedó a medias." >&2; borrar' ERR
    local que nombre lado ip4 ip6 ns
    ip netns add "$R1"
    ip -n "$R1" link set lo up
    while read -r que nombre lado ip4 ip6; do
        if [[ "$que" == interfaz ]]; then
            # nombre es la red; lado e ip4, las direcciones del router en ella.
            ns=sr04-$nombre
            ip netns add "$ns"
            ip -n "$ns" link set lo up
            ip -n "$R1" link add "$nombre" type veth peer name eth0 netns "$ns"
            # «nodad» saltea la espera para ver si la dirección está libre: acá la elegimos nosotros.
            ip -n "$R1" addr add "$lado" dev "$nombre"
            ip -n "$R1" addr add "$ip4" dev "$nombre" nodad
            ip -n "$R1" link set "$nombre" up
            ip -n "$ns" link set eth0 up
        elif [[ "$que" == equipo ]]; then
            # Los equipos de una red son direcciones de un mismo namespace.
            ip -n "sr04-$lado" addr add "$ip4/24" dev eth0
            if [[ -n "$ip6" ]]; then ip -n "sr04-$lado" addr add "$ip6/64" dev eth0 nodad; fi
        fi
    done < <(sed 's/#.*//' veleria/red.txt)
    for lado in "${LADOS[@]}"; do
        ip4=$(awk -v l="$lado" '$1 == "interfaz" && $2 == l { sub("/.*", "", $3); print $3 }' veleria/red.txt)
        ip6=$(awk -v l="$lado" '$1 == "interfaz" && $2 == l { sub("/.*", "", $4); print $4 }' veleria/red.txt)
        ip -n "sr04-$lado" route add default via "$ip4"
        ip -n "sr04-$lado" -6 route add default via "$ip6"
    done
    # Estos ajustes son de la red de sr04-r1, no de la máquina.
    ip netns exec "$R1" sysctl -qw net.ipv4.ip_forward=1
    ip netns exec "$R1" sysctl -qw net.ipv6.conf.all.forwarding=1
    trap - ERR
    echo 'Armado, sin ninguna regla: r1 reenvía todo. Seguí con «cargar».'
}

armado() { existe "$R1" || { echo "No está $R1: corré «armar»." >&2; return 1; }; }

poner() {
    # Todo en un solo archivo: si una línea está mal, nft no cambia nada.
    { echo 'flush ruleset'; cat "$1"; } > "$2" &&
        ip netns exec "$R1" nft -c -f "$2" &&
        ip netns exec "$R1" nft -f "$2" &&
        echo "Cargado en $R1: $1"
}

con_temporal() {
    local tmp
    tmp=$(mktemp)
    if poner "$1" "$tmp"; then rm -f "$tmp"; else rm -f "$tmp"; echo "No se cargó $1: siguen las reglas que había." >&2; return 1; fi
}

cargar() {
    [[ -f "${1:-}" ]] || { echo 'Falta el archivo: sudo bash laboratorio.sh cargar trabajo/reglas.nft' >&2; return 2; }
    armado
    con_temporal "$1"
}

guardar() {
    armado
    if [[ -e "$COPIA" ]]; then echo "Ya hay una $COPIA: no la piso. Cambiale el nombre." >&2; return 1; fi
    ip netns exec "$R1" nft -s list ruleset > "$COPIA"
    echo "Guardado en $COPIA, sin los contadores."
}

volver() {
    armado
    [[ -s "$COPIA" ]] || { echo "No hay nada en $COPIA: corré «guardar» antes de cambiar las reglas." >&2; return 1; }
    con_temporal "$COPIA"
}

probar() {
    armado
    local espera entra origen destino proto puerto nota salida codigo mal=0 procesos=()
    ip netns exec sr04-servidores python3 -I conectar.py escuchar 22 8080 8443 9000 > /dev/null &
    procesos+=($!)
    ip netns exec "$R1" python3 -I conectar.py escuchar 22 > /dev/null &
    procesos+=($!)
    ip netns exec sr04-oficina python3 -I conectar.py escuchar 22 > /dev/null &
    procesos+=($!)
    sleep 1
    while read -r espera entra origen destino proto puerto nota; do
        if [[ -z "$espera" || "$espera" == '#'* ]]; then continue; fi
        if [[ "$nota" == *'con la dirección de'* ]]; then echo "salteada  $nota"; continue; fi
        codigo=0
        salida=$(ip netns exec "sr04-$entra" python3 -I conectar.py probar "$origen" "$destino" "$puerto" < /dev/null) || codigo=$?
        if [[ "$espera $codigo" == 'si 0' || "$espera $codigo" == 'no 1' ]]; then
            echo "bien      $nota: $salida"
        else
            echo "MAL       $nota: $salida"
            mal=1
        fi
    done < veleria/conexiones.txt
    kill "${procesos[@]}" 2> /dev/null || true
    wait "${procesos[@]}" 2> /dev/null || true
    return "$mal"
}

ver() {
    armado
    ip netns exec "$R1" nft -a list ruleset
}

case "${1:-}" in
    armar | cargar | guardar | volver | probar | ver | borrar) ;;
    *) echo 'Uso: sudo bash laboratorio.sh armar | cargar ARCHIVO | guardar | volver | probar | ver | borrar' >&2; exit 2 ;;
esac
[[ "$(uname -s)" == Linux ]] || { echo 'Va dentro de una máquina virtual Linux.' >&2; exit 2; }
[[ "$(id -u)" == 0 ]] || { echo 'Hace falta sudo, dentro de tu máquina virtual.' >&2; exit 2; }
"$@"
