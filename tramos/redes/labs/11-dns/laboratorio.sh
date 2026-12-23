#!/usr/bin/env bash
# Tres servidores con autoridad (BIND) y una caché (dnsmasq) en un solo network namespace.
# Todavía no se corrió en ninguna máquina virtual: se escribió con las páginas
# ip-netns(8), named(8) y dnsmasq(8) y con el manual de BIND.
#
#   192.0.2.53     raíz de prueba     BIND
#   198.51.100.53  test.              BIND
#   203.0.113.53   bicis.test.        BIND
#   10.11.0.53     caché              dnsmasq, que le pregunta directo a 203.0.113.53
#
# Desde la versión 2.61, el historial de dnsmasq dice que no guarda respuestas de un
# servidor que no ofrece recursión. Por eso el de bicis.test se la ofrece solo a
# 10.11.0.53. Como todas las direcciones están en lo, dnsmasq tiene que preguntar desde
# la suya: sin fijarla, usaría 203.0.113.53, igual que tu dig.
#
# Uso, dentro de tu máquina virtual:
#   sudo bash laboratorio.sh armar | cambiar DIRECCION | callar | contestar | borrar
# Las cuatro direcciones quedan en la interfaz lo de rd11, sin cable hacia afuera.
# Los archivos van en /var/cache/bind/rd11 porque en Debian AppArmor solo le deja
# leer a named algunas carpetas. «armar» borra primero lo que este script haya dejado.
set -Eeuo pipefail
umask 022

RED=rd11
DIR=${DIR_LAB:-/var/cache/bind/rd11}
AQUI=$(cd "$(dirname "$0")" && pwd)

existe() {
    local lista
    lista=$(ip netns list | awk '{print $1}')
    grep -qxF "$RED" <<< "$lista"
}

procesos() { if existe; then ip netns pids "$RED"; fi; }

borrar() {
    local pid
    for pid in $(procesos); do
        # Uno frenado con «callar» no atiende la señal de terminar hasta que sigue.
        kill -CONT "$pid" 2> /dev/null || true
        kill -TERM "$pid" 2> /dev/null || true
    done
    for _ in 1 2 3 4 5 6 7 8 9 10; do
        if [[ -z "$(procesos)" ]]; then break; fi
        sleep 0.5
    done
    for pid in $(procesos); do kill -KILL "$pid" 2> /dev/null || true; done
    if existe; then ip netns del "$RED"; fi
    rm -rf "$DIR"
}

servidor() {
    local quien=$1 direccion=$2 zona=$3 recursion=${4:-'recursion no;'}
    mkdir -p "$DIR/$quien"
    cp "$AQUI/zonas/$quien.zone" "$DIR/$quien/zona"
    cat > "$DIR/$quien/named.conf" << FIN
options {
    directory "$DIR/$quien";
    pid-file "$DIR/$quien/pid";
    session-keyfile none;
    listen-on { $direccion; };
    listen-on-v6 { none; };
    $recursion
    allow-transfer { none; };
    dnssec-validation no;
};
controls { };
zone "$zona" { type primary; file "zona"; };
FIN
    chown -R bind: "$DIR/$quien"
    ip netns exec "$RED" named -4 -u bind -c "$DIR/$quien/named.conf"
}

pedir() { ip netns exec "$RED" dig +time=2 +tries=1 "@$1" "$2" "$3"; }

contesta() {
    local salida
    for _ in 1 2 3; do
        salida=$(pedir "$@") || true
        if grep -q 'status: NOERROR' <<< "$salida"; then return 0; fi
        sleep 1
    done
    echo "$1 no contesta por $2" >&2
    return 1
}

ttl() { pedir 10.11.0.53 ns.bicis.test. A | awk '$1 == "ns.bicis.test." && $4 == "A" { print $2; exit }'; }

# Prueba con ns.bicis.test para no dejar una copia de turnos antes de que preguntes vos.
copia() {
    local uno dos
    uno=$(ttl) || true
    sleep 2
    dos=$(ttl) || true
    if [[ -n "$uno" && -n "$dos" && "$dos" -lt "$uno" ]]; then
        echo "dnsmasq guarda copias: el TTL de ns.bicis.test bajó de $uno a $dos."
    else
        echo "OJO: dnsmasq no está guardando copias (TTL «${uno}» y después «${dos}»)." >&2
        echo 'Los tres BIND contestan. Hacé los puntos 3 a 5 por la vía sin máquina virtual.' >&2
    fi
}

armar() {
    borrar
    trap 'echo "No se pudo armar: borro lo que quedó a medias." >&2; borrar' ERR
    mkdir "$DIR"
    ip netns add "$RED"
    ip -n "$RED" link set lo up
    local direccion
    for direccion in 192.0.2.53 198.51.100.53 203.0.113.53 10.11.0.53; do
        ip -n "$RED" addr add "$direccion/32" dev lo
    done
    servidor raiz 192.0.2.53 .
    servidor test 198.51.100.53 test
    servidor bicis 203.0.113.53 bicis.test \
        'recursion yes; allow-recursion { 10.11.0.53; }; allow-query-cache { 10.11.0.53; };'
    ip netns exec "$RED" dnsmasq --conf-file=/dev/null --no-resolv --no-hosts \
        --bind-interfaces --listen-address=10.11.0.53 --pid-file="$DIR/dnsmasq.pid" \
        --server=/bicis.test/203.0.113.53@10.11.0.53
    contesta 192.0.2.53 test. NS
    contesta 198.51.100.53 ns.test. A
    contesta 203.0.113.53 ns.bicis.test. A
    contesta 10.11.0.53 ns.bicis.test. A
    trap - ERR
    copia
    echo 'Armado. Preguntá con: sudo ip netns exec rd11 dig @SERVIDOR NOMBRE TIPO'
}

pid_bicis() {
    if [[ ! -f "$DIR/bicis/pid" ]]; then echo 'No está armado: corré «armar».' >&2; exit 1; fi
    cat "$DIR/bicis/pid"
}

cambiar() {
    local pid
    if [[ ! "${1:-}" =~ ^203\.0\.113\.([1-9][0-9]{0,2})$ || ${BASH_REMATCH[1]} -gt 254 ]]; then
        echo 'Va una dirección de 203.0.113.1 a 203.0.113.254.' >&2
        exit 2
    fi
    pid=$(pid_bicis)
    # Cambia la dirección de turnos y suma 1 al número de serie de la zona.
    awk -v ip="$1" '/ SOA /{ for (i = 1; i <= NF; i++) if ($i == "(") $(i + 1)++ }
        $1 == "turnos.bicis.test." { $NF = ip } { print }' "$DIR/bicis/zona" > "$DIR/bicis/nueva"
    cat "$DIR/bicis/nueva" > "$DIR/bicis/zona"
    kill -HUP "$pid"
    echo "Pedí que se relea la zona, con turnos en $1. Comprobalo preguntándole a 203.0.113.53."
}

callar() { kill -STOP "$(pid_bicis)"; echo 'El servidor de bicis.test está frenado: recibe y no contesta.'; }
contestar() { kill -CONT "$(pid_bicis)"; echo 'El servidor de bicis.test sigue.'; }

case "${1:-}" in
    armar | cambiar | callar | contestar | borrar) ;;
    *) echo 'Uso: sudo bash laboratorio.sh armar | cambiar DIRECCION | callar | contestar | borrar' >&2; exit 2 ;;
esac
[[ "$(uname -s)" == Linux ]] || { echo 'Va dentro de una máquina virtual Linux.' >&2; exit 2; }
[[ "$(id -u)" == 0 ]] || { echo 'Hace falta sudo, dentro de tu máquina virtual.' >&2; exit 2; }
"$@"
