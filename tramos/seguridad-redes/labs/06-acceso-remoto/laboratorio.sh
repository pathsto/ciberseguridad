#!/usr/bin/env bash
# El túnel y el router del taller de organillos, simulados con cinco network namespaces.
# Todavía no se corrió en ninguna máquina virtual: se escribió con las páginas wg(8), ip-netns(8), ip-link(8) y nft(8).
#
# Uso, dentro de tu máquina virtual:
#   sudo bash laboratorio.sh armar | cargar FILTRO | probar [sin-PEER] | ver | borrar
# Todo queda dentro de los namespaces sr06-*: no toca las interfaces, las rutas ni las reglas de la máquina.
# Las claves se generan al armar, viven solo en las interfaces simuladas y desaparecen con «borrar».
set -euo pipefail
cd "$(dirname "$0")"

R1=sr06-r1
PEERS=(irma bruno camioneta)
RED=organillos/red.txt

existe() {
    local lista
    lista=$(ip netns list | awk '{print $1}')
    grep -qxF "$1" <<< "$lista"
}

borrar() {
    local nombre
    for nombre in "$R1" sr06-servicios "${PEERS[@]/#/sr06-}"; do
        if ! existe "$nombre"; then continue; fi
        # Los programas que quedaron escuchando adentro son solo los de «probar».
        ip netns pids "$nombre" | xargs -r kill
        ip netns del "$nombre"
    done
}

campo() { awk -v q="$1" -v n="$2" -v c="$3" '$1 == q && $2 == n { print $c }' "$RED"; }

armar() {
    borrar
    local llaves n=10 ns peer que nombre lado ip4 ip6 clave cifra
    llaves=$(mktemp -d)       # mktemp la deja solo para root
    # shellcheck disable=SC2064
    trap "rm -rf '$llaves'" EXIT
    trap 'echo "No se pudo armar: borro lo que quedó a medias." >&2; borrar' ERR
    ip netns add "$R1"
    ip -n "$R1" link set lo up

    # Los servicios, detrás de la interfaz «servicios». Cada equipo es una dirección.
    ip netns add sr06-servicios
    ip -n sr06-servicios link set lo up
    ip -n "$R1" link add servicios type veth peer name eth0 netns sr06-servicios
    ip -n "$R1" addr add "$(campo interfaz servicios 3)" dev servicios
    ip -n "$R1" addr add "$(campo interfaz servicios 4)" dev servicios nodad
    ip -n "$R1" link set servicios up
    ip -n sr06-servicios link set eth0 up
    while read -r que nombre lado ip4 ip6; do
        if [[ "$que $lado" != 'equipo servicios' ]]; then continue; fi
        ip -n sr06-servicios addr add "$ip4/24" dev eth0
        if [[ -n "$ip6" ]]; then ip -n sr06-servicios addr add "$ip6/64" dev eth0 nodad; fi
    done < <(sed 's/#.*//' "$RED")
    ip -n sr06-servicios route add default via 10.61.30.1
    ip -n sr06-servicios -6 route add default via 2001:db8:61:30::1

    # «afuera» es un switch simulado dentro del router, con un cable a cada peer: hace de internet.
    ip -n "$R1" link add afuera type bridge
    ip -n "$R1" addr add "$(campo interfaz afuera 3)" dev afuera
    ip -n "$R1" link set afuera up

    # El túnel del router. En la configuración van claves inventadas: acá se cambian por las recién generadas.
    wg genkey > "$llaves/r1"
    sed '/^Address/d' organillos/wg0.conf > "$llaves/wg0.conf"
    ip -n "$R1" link add wg0 type wireguard
    for peer in "${PEERS[@]}"; do
        wg genkey > "$llaves/$peer"
        clave=$(campo peer "$peer" 3)
        cifra=$(wg pubkey < "$llaves/$peer")
        awk -v a="$clave" -v b="$cifra" '$1 == "PublicKey" && $3 == a { $3 = b } { print }' "$llaves/wg0.conf" > "$llaves/nuevo"
        mv "$llaves/nuevo" "$llaves/wg0.conf"
    done
    ip netns exec "$R1" wg setconf wg0 "$llaves/wg0.conf"
    ip netns exec "$R1" wg set wg0 private-key "$llaves/r1"
    ip -n "$R1" addr add "$(campo interfaz wg0 3)" dev wg0
    ip -n "$R1" addr add "$(campo interfaz wg0 4)" dev wg0
    ip -n "$R1" link set wg0 up
    ip -n "$R1" route add 10.61.40.0/28 dev wg0

    for peer in "${PEERS[@]}"; do
        ns=sr06-$peer
        ip netns add "$ns"
        ip -n "$ns" link set lo up
        ip -n "$R1" link add "af-$peer" type veth peer name eth0 netns "$ns"
        ip -n "$R1" link set "af-$peer" master afuera
        ip -n "$R1" link set "af-$peer" up
        ip -n "$ns" addr add "203.0.113.$n/24" dev eth0
        ip -n "$ns" link set eth0 up
        n=$((n + 1))
        ip -n "$ns" link add wg0 type wireguard
        ip netns exec "$ns" wg set wg0 private-key "$llaves/$peer" peer "$(wg pubkey < "$llaves/r1")" \
            endpoint 203.0.113.2:51820 allowed-ips 0.0.0.0/0,::/0
        ip -n "$ns" addr add "$(campo peer "$peer" 4)/32" dev wg0
        ip -n "$ns" addr add "$(campo peer "$peer" 5)/128" dev wg0
        ip -n "$ns" link set wg0 up
        ip -n "$ns" route add 10.61.0.0/16 dev wg0
        ip -n "$ns" -6 route add 2001:db8:61::/48 dev wg0
        echo "$peer: $(wg pubkey < "$llaves/$peer")"
    done
    ip -n sr06-camioneta addr add 10.61.40.5/32 dev lo       # la impresora
    # Estos ajustes son de la red de sr06-r1, no de la máquina.
    ip netns exec "$R1" sysctl -qw net.ipv4.ip_forward=1
    ip netns exec "$R1" sysctl -qw net.ipv6.conf.all.forwarding=1
    trap - ERR
    echo 'Armado, sin ningún filtro: el router reenvía todo. Arriba están las claves públicas de esta vez.'
}

armado() { existe "$R1" || { echo "No está $R1: corré «armar»." >&2; return 1; }; }

cargar() {
    [[ -f "${1:-}" ]] || { echo 'Falta el archivo: sudo bash laboratorio.sh cargar trabajo/filtro.nft' >&2; return 2; }
    armado
    local tmp dio=0
    tmp=$(mktemp)
    # Todo en un solo archivo: si una línea está mal, nft no cambia nada.
    { echo 'flush ruleset'; cat "$1"; } > "$tmp"
    { ip netns exec "$R1" nft -c -f "$tmp" && ip netns exec "$R1" nft -f "$tmp"; } || dio=1
    rm -f "$tmp"
    [[ "$dio" == 0 ]] || { echo "No se cargó $1: siguen las reglas que había." >&2; return 1; }
    echo "Cargado en $R1: $1"
}

probar() {
    armado
    local espera quien origen destino proto puerto nota ns salida codigo mal=0 procesos=()
    ip netns exec sr06-servicios python3 -I conectar.py escuchar 22 8080 8443 > /dev/null & procesos+=($!)
    ip netns exec "$R1" python3 -I conectar.py escuchar 22 > /dev/null & procesos+=($!)
    ip netns exec sr06-camioneta python3 -I conectar.py escuchar 22 9100 > /dev/null & procesos+=($!)
    sleep 1
    while read -r espera quien origen destino proto puerto nota; do
        if [[ -z "$espera" || "$espera" == '#'* ]]; then continue; fi
        # Las de afuera y las que usan la dirección de otro quedan solo calculadas.
        if [[ "$quien" == afuera || "$nota" == *'con la dirección de'* ]]; then echo "salteada  $nota"; continue; fi
        if [[ "${1:-}" == "sin-$quien" ]]; then espera=no; fi
        codigo=0
        salida=$(ip netns exec "sr06-$quien" python3 -I conectar.py probar "$origen" "$destino" "$puerto" < /dev/null) || codigo=$?
        if [[ "$espera $codigo" == 'si 0' || "$espera $codigo" == 'no 1' ]]; then
            echo "bien      $nota: $salida"
        else
            echo "MAL       $nota: $salida"
            mal=1
        fi
    done < organillos/conexiones.txt
    kill "${procesos[@]}" 2> /dev/null || true
    wait "${procesos[@]}" 2> /dev/null || true
    return "$mal"
}

ver() {
    armado
    ip netns exec "$R1" wg show wg0
    ip netns exec "$R1" nft -a list ruleset
}

case "${1:-}" in
    armar | cargar | probar | ver | borrar) ;;
    *) echo 'Uso: sudo bash laboratorio.sh armar | cargar FILTRO | probar [sin-PEER] | ver | borrar' >&2; exit 2 ;;
esac
[[ "$(uname -s)" == Linux ]] || { echo 'Va dentro de una máquina virtual Linux.' >&2; exit 2; }
[[ "$(id -u)" == 0 ]] || { echo 'Hace falta sudo, dentro de tu máquina virtual.' >&2; exit 2; }
"$@"
