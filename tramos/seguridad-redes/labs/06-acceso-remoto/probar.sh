#!/usr/bin/env bash
# Prueba el programa y los comprobadores, y corre un sshd de verdad si la máquina es Linux y lo tiene. No usa sudo ni
# sale de la máquina. De laboratorio.sh mira qué órdenes daría, con «ip» y «wg» de mentira: eso no reemplaza correrlo.
set -euo pipefail
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R "$lab"/organillos "$lab"/quesos "$lab"/marmol "$lab"/ssh "$lab"/*.py "$lab"/*.sh "$tmp"
cd "$tmp"

falla() { echo "FALLA: $*" >&2; exit 1; }
tunel() { python3 -I tunel.py "$@"; }

# El sshd de verdad va aparte, a la vez que lo demás.
con_sshd=
if [[ "$(uname -s)" == Linux ]] && PATH="$PATH:/usr/sbin" command -v sshd > /dev/null; then
    con_sshd=si
    # Uno después del otro: usan las mismas direcciones y puertos.
    { timeout 60 bash ssh/ensayo.sh > ensayo 2>&1 && timeout 120 bash ssh/ensayo.sh comparar > comparar 2>&1; } & ensayo=$!
fi

echo '== los números de la clase'
cuenta() {
    local salida
    salida=$(tunel probar "${@:2}" || true)
    grep -qxF "$1 como dice la tabla." <<< "$salida" || falla "esperaba «$1» en ${*:2}: $salida"
}
cuenta '14 de 20' organillos
cuenta '7 de 7' quesos
cuenta '5 de 7' quesos quesos/wg0.conf quesos/abierto.nft
cuenta '6 de 7' marmol
cuenta '6 de 7' marmol marmol/en-uso.conf marmol/filtro.nft
es() { [[ $(tunel "${@:2}" | head -1) == "$1" ]] || falla "${*:2}: $(tunel "${@:2}")"; }
nadie='se descarta: ningún peer tiene esa dirección en sus AllowedIPs'
acepta='el túnel lo acepta. A dónde puede ir lo decide el filtro'
es 'va a refugio' sale quesos 10.34.50.8
es "$nadie" sale quesos 10.34.51.8
es "$acepta" entra quesos distribuidor 10.34.99.3
es "$acepta" entra quesos refugio 10.34.50.77
es 'se descarta: esa dirección no está en los AllowedIPs que le tocan a distribuidor' entra quesos distribuidor 10.34.99.2
abierto=(quesos/wg0.conf quesos/abierto.nft)
es 'pasa (el filtro: forward, regla 2)' conecta quesos distribuidor 10.34.99.3 10.34.30.11 8443 "${abierto[@]}"
es 'no pasa (el filtro: input, política drop)' conecta quesos distribuidor 10.34.99.3 10.34.99.1 22 "${abierto[@]}"
es 'pasa (el filtro: forward, regla 2)' conecta quesos distribuidor 10.34.99.3 10.34.99.2 22 "${abierto[@]}"
sed 's/iifname "wg0" ip saddr 10.34.99.2/ip saddr 10.34.99.2/' quesos/filtro.nft > sin-interfaz.nft
es 'pasa (el filtro: forward, regla 2)' conecta quesos afuera 10.34.99.2 10.34.30.12 8080 quesos/wg0.conf sin-interfaz.nft
es 'no pasa (el filtro: forward, política drop)' conecta quesos afuera 10.34.99.2 10.34.30.12 8080
# Mármol: con la grúa en uso, su dirección es de ella; sin ella, le toca a la red más amplia de gerardo.
es 'se descarta: esa dirección no está en los AllowedIPs que le tocan a gerardo' entra marmol gerardo 10.72.99.13 marmol/en-uso.conf
es "$acepta" entra marmol gerardo 10.72.99.13
es 'pasa (el filtro: forward, regla 4)' conecta marmol gerardo 10.72.99.13 10.72.30.13 8080
sed 's|10.72.99.0/24|10.72.99.11/32|' marmol/wg0.conf > angosto.conf
grep -v '# 4$' marmol/filtro.nft > sin4.nft
cuenta '7 de 7' marmol angosto.conf sin4.nft

echo '== los paquetes'
mkdir trabajo; echo mio > trabajo/notas
if bash preparar.sh 2> /dev/null; then falla 'pisó trabajo/ con otros archivos'; fi
[[ $(ls trabajo) == notas ]] || falla 'agregó archivos a una carpeta ajena'
rm trabajo/notas
bash preparar.sh > /dev/null || falla 'no aceptó una carpeta vacía'
rm -r trabajo
bash preparar.sh > /dev/null
if bash preparar.sh 2> /dev/null; then falla 'pisó trabajo/'; fi
if bash check.sh paquetes > salida; then falla 'aceptó respuestas vacías'; fi
bien=('a = bruno' 'b = camioneta' 'c = nadie' 'd = irma' 'e = nadie' 'f = acepta' 'g = descarta' 'h = acepta' 'i = descarta' 'j = descarta')
printf '%s\n' "${bien[@]}" > trabajo/paquetes.txt; bash check.sh paquetes > salida || falla "rechazó las buenas: $(cat salida)"
printf '%s\n' "${bien[@]}" | sed 's/nadie/Nobody # none/; s/acepta/accept/; s/descarta/DROP/; s/ = /=/' > trabajo/paquetes.txt
bash check.sh paquetes > salida || falla "rechazó las mismas en inglés: $(cat salida)"
for cambio in 'c = camioneta' 'g = acepta' 'j = acepta' 'e = camioneta'; do
    printf '%s\n' "${bien[@]/#${cambio%% *} = */$cambio}" > trabajo/paquetes.txt
    if bash check.sh paquetes > salida; then falla "aceptó «$cambio»"; fi
    [[ $(grep -c '^MAL' salida) == 1 ]] || falla "«$cambio»: $(cat salida)"
done
printf '%s\n' "${bien[@]}" > trabajo/paquetes.txt

echo '== filtros buenos'
{ sed '/provisional/d; /T1 irma/,$d' organillos/filtro.nft; cat << 'F'; } > base.nft
        iifname "wg0" ip saddr 10.61.99.11 ip daddr 10.61.30.11 tcp dport 8443 counter accept comment "T1 irma"
        iifname "wg0" ip6 saddr 2001:db8:61:99::11 ip6 daddr 2001:db8:61:30::11 tcp dport 8443 counter accept comment "T1 irma"
        iifname "wg0" ip saddr 10.61.99.12 ip daddr 10.61.30.12 tcp dport 8443 counter accept comment "T2 bruno"
        iifname "wg0" ip6 saddr 2001:db8:61:99::12 ip6 daddr 2001:db8:61:30::12 tcp dport 8443 counter accept comment "T2 bruno"
        iifname "wg0" ip saddr 10.61.99.13 ip daddr 10.61.30.13 tcp dport 8080 counter accept comment "T3 camioneta"
        iifname "wg0" ip6 saddr 2001:db8:61:99::13 ip6 daddr 2001:db8:61:30::13 tcp dport 8080 counter accept comment "T3 camioneta"
    }
}
F
cp base.nft trabajo/filtro.nft
buena() { bash check.sh filtro > salida 2>&1 || falla "rechazó un filtro válido ($1): $(cat salida)"; }
buena 'el de referencia'
cuenta '20 de 20' organillos organillos/wg0.conf trabajo/filtro.nft
sed 's/iifname "wg0" ip/iifname "wg0" oifname "servicios" ip/; s/tcp dport 8443/tcp dport { 8443 }/; s/ counter accept comment.*/ accept/' base.nft > trabajo/filtro.nft
buena 'con oifname, conjuntos y sin comentarios'
sed '/hook forward/s/policy drop/policy accept/; /T3 camioneta/{/ip6/a\
        counter drop
}' base.nft > trabajo/filtro.nft
buena 'política accept con un drop final'
sed '/T4 etiquetas/a\
        iifname "wg0" ip daddr 10.61.30.20 counter reject with icmp type port-unreachable\
        iifname "wg0" ip saddr 10.61.40.0/28 counter drop' base.nft > trabajo/filtro.nft
buena 'con prohibiciones que no hacían falta'
sed 's/ct state established,related counter accept/ct state { established, related } accept/; s/iifname "wg0" ip saddr 10.61.99.11/ct state new meta iifname wg0 ip saddr 10.61.99.11/' base.nft > trabajo/filtro.nft
buena 'con ct state new y meta iifname'

echo '== filtros malos'
mala() {
    sed "$1" base.nft > trabajo/filtro.nft
    if cmp -s base.nft trabajo/filtro.nft; then falla "el cambio no cambió nada: $1"; fi
    if bash check.sh filtro > salida 2>&1; then falla "aceptó un filtro malo: $1"; fi
    grep -qF -- "$2" salida || falla "$1: faltó «$2» en: $(cat salida)"
}
mala '/T2 bruno/{/ip6/!d;}' 'T2, IPv4'
mala '/T3 camioneta/{/ip6/d;}' 'T3, IPv6'
mala 's/established,related/established/' 'un aviso de ICMP'
mala '/T4 etiquetas/d' 'T4, IPv4'
mala 's/iifname "wg0" ip saddr 10.61.99.11/ip saddr 10.61.99.11/' 'no vino por el túnel'
mala 's/ip saddr 10.61.99.13 ip daddr/ip daddr/' '10.61.40.'
mala 's/ip saddr 10.61.99.11 ip daddr 10.61.30.11/ip saddr 10.61.99.11/' 'con la clave de irma'
mala 's/ip daddr 10.61.30.12 tcp dport 8443/ip daddr 10.61.30.12/' 'con la clave de bruno'
mala 's/ip saddr 10.61.99.12 ip/ip saddr 10.61.99.0\/24 ip/' 'cuentas (10.61.30.12)'
mala 's/tcp dport 8080/tcp dport 8000-8080/' 'con la clave de camioneta'
mala 's/hook forward priority filter; policy drop/hook forward priority filter; policy accept/' 'política accept'
mala 's/hook input priority filter; policy drop/hook input priority filter; policy accept/' '(input, política accept)'
mala 's/iifname "wg0" ip saddr 10.61.99.13/iifname "wg1" ip saddr 10.61.99.13/' 'wg1'
cp organillos/filtro.nft trabajo/filtro.nft
if bash check.sh filtro > salida; then falla 'aceptó el filtro sin completar'; fi
[[ $(grep -c '^MAL' salida) == 1 ]] || falla "el filtro sin completar: $(cat salida)"
{ sed '/T1 irma/,$d' organillos/filtro.nft; sed -n '/T1 irma/,$p' base.nft; } > trabajo/filtro.nft
if bash check.sh filtro > salida; then falla 'aceptó la regla provisional'; fi

echo '== la baja'
baja() { bash check.sh baja > salida 2>&1; }
grep -v 'T2 bruno' base.nft > trabajo/filtro.nft
if baja; then falla 'aceptó la baja con la clave de bruno puesta'; fi
grep -q 'todavía acepta la clave BRUNO' salida || falla "$(cat salida)"
sed '/^# bruno/,/^AllowedIPs/d' organillos/wg0.conf > sin-bruno.conf
cp sin-bruno.conf trabajo/wg0.conf; baja || falla "rechazó la baja buena: $(cat salida)"
cuenta '20 de 20' organillos trabajo/wg0.conf trabajo/filtro.nft sin-bruno
sed '/^# bruno/,/^AllowedIPs/s/^/# /' organillos/wg0.conf > trabajo/wg0.conf; baja || falla "rechazó el bloque comentado: $(cat salida)"
mala_baja() { cp "$1" trabajo/wg0.conf; if baja; then falla "aceptó una baja mala: $2"; fi; grep -qF -- "$2" salida || falla "faltó «$2»: $(cat salida)"; }
sed 's|10.61.99.13/32|10.61.99.12/31|' sin-bruno.conf > otra.conf; mala_baja otra.conf 'ahora le toca a camioneta'
sed '/^# irma/,/^AllowedIPs/d' organillos/wg0.conf > otra.conf; mala_baja otra.conf 'irma: falta su clave'
sed 's|, 10.61.40.0/28||' sin-bruno.conf > otra.conf; mala_baja otra.conf 'T4, IPv4'
sed '/^PublicKey = BRUNO/d' organillos/wg0.conf > otra.conf; mala_baja otra.conf 'le falta PublicKey'
sed 's|CAMIONETA/clave|CAMIONETA/clav|' sin-bruno.conf > otra.conf; mala_baja otra.conf 'se cortó al copiarla'
cp base.nft trabajo/filtro.nft; mala_baja sin-bruno.conf 'bruno (10.61.99.12) > cuentas'
grep -v 'T2 bruno' base.nft > trabajo/filtro.nft

echo '== authorized_keys'
linea() { sed "s|^command=\"/usr/bin/false\" |$1 |" ssh/authorized_keys > trabajo/authorized_keys; }
todo='restrict,port-forwarding,permitopen="10.61.30.13:8080",command="/usr/bin/false"'
for opciones in "$todo" 'command="/usr/bin/false",permitopen="10.61.30.13:8080"' \
    'restrict,command="/usr/sbin/nologin",permitopen="piezas:8080",permitopen="[2001:db8:61:30::13]:8080",Port-Forwarding'; do
    linea "$opciones"; bash check.sh ssh > salida || falla "rechazó «$opciones»: $(cat salida)"
done
mala_linea() { linea "$1"; if bash check.sh ssh > salida 2>&1; then falla "aceptó «$1»"; fi; grep -qF -- "$2" salida || falla "«$1»: faltó «$2» en $(cat salida)"; }
mala_linea 'command="/usr/bin/false"' 'no nombra destinos'
mala_linea 'restrict,permitopen="10.61.30.13:8080",command="/usr/bin/false"' 'el servidor rechaza ese pedido'
mala_linea 'port-forwarding,restrict,permitopen="10.61.30.13:8080",command="/usr/bin/false"' 'el servidor rechaza ese pedido'
mala_linea 'restrict,port-forwarding,command="/usr/bin/false"' 'no nombra destinos'
mala_linea 'restrict,port-forwarding,permitopen="10.61.30.13:*",command="/usr/bin/false"' 'que fuelles no necesita'
mala_linea 'restrict,port-forwarding,permitopen="10.61.30.13:8080",permitopen="10.61.30.12:8443",command="/usr/bin/false"' 'que fuelles no necesita'
mala_linea 'restrict,port-forwarding,permitopen="10.61.30.13:8080"' 'sin command'
mala_linea 'restrict,port-forwarding,permit-open="10.61.30.13:8080"' 'no es una opción'
mala_linea 'restrict, port-forwarding' 'sobra o falta una coma'
mala_linea 'restrict,port-forwarding,permitopen=10.61.30.13:8080' 'entre comillas'
linea "$todo"
bash check.sh > salida || falla "todo resuelto: $(cat salida)"

echo '== conectar.py, en 127.0.0.1'
puerto=$(python3 -I -c 'import socket; s = socket.socket(); s.bind(("127.0.0.1", 0)); print(s.getsockname()[1])')
codigo=0; python3 -I conectar.py probar 127.0.0.1 127.0.0.1 "$puerto" > salida || codigo=$?
[[ "$codigo" == 1 ]] && grep -q rechazada salida || falla "un puerto cerrado: $codigo, $(cat salida)"
python3 -I conectar.py escuchar "$puerto" > /dev/null & servidor=$!
for _ in $(seq 50); do python3 -I conectar.py probar 127.0.0.1 127.0.0.1 "$puerto" > salida && break; sleep 0.1; done
kill "$servidor"; wait "$servidor" 2> /dev/null || true
grep -qx abre salida || falla "un puerto abierto: $(cat salida)"

echo '== laboratorio.sh, sin correrlo de verdad'
bash -n laboratorio.sh
mkdir falso
cat > falso/ip << 'F'
#!/usr/bin/env bash
echo "$*" >> "$REGISTRO"
if [[ "$*" == 'netns list' ]]; then cat "$NETNS"; fi
if [[ -n "${FALLAR:-}" && "$*" == *"$FALLAR"* ]]; then exit 1; fi
case "$1 $2" in
    'netns add') echo "$3" >> "$NETNS" ;;
    'netns del') grep -vxF "$3" "$NETNS" > "$NETNS.n"; mv "$NETNS.n" "$NETNS" ;;
esac
if [[ "$*" == *'wg setconf'* ]]; then cp "${@: -1}" "$CONF"; fi
exit 0
F
cat > falso/wg << 'F'
#!/usr/bin/env bash
if [[ $1 == genkey ]]; then echo "privada$RANDOM$RANDOM"; else read -r k; echo "publica-de-$k"; fi
F
printf '#!/bin/sh\necho 0\n' > falso/id
printf '#!/bin/sh\necho Linux\n' > falso/uname
chmod +x falso/*
export REGISTRO=$tmp/registro NETNS=$tmp/netns CONF=$tmp/conf
echo otra-red > "$NETNS"
con_falso() { PATH="$tmp/falso:$PATH" bash laboratorio.sh "$@" > de-mentira; }
if con_falso cargar base.nft 2> /dev/null; then falla 'cargó sin armar'; fi
con_falso armar; con_falso armar
[[ $(wc -l < "$NETNS") -eq 6 ]] || falla 'armar dos veces no deja cinco equipos y el ajeno'
[[ $(grep -c 'PublicKey = publica-de-privada' "$CONF") == 3 && $(grep -c inventada/para "$CONF") == 0 ]] || falla "quedaron claves inventadas: $(cat "$CONF")"
if grep -q '^Address' "$CONF"; then falla 'wg setconf no entiende Address'; fi
[[ $(grep -c '^[a-z]*: publica-de' de-mentira) == 3 ]] || falla 'no muestra las tres claves'
if grep -q 'privada[0-9]*$' <(sed 's/publica-de-privada//' de-mentira); then falla 'muestra una clave privada'; fi
con_falso cargar base.nft; con_falso ver
if FALLAR='nft -c' con_falso cargar base.nft 2> /dev/null; then falla 'dijo que cargó un filtro con un error'; fi
if FALLAR='addr add' con_falso armar 2> /dev/null; then falla 'armar no avisa si se corta'; fi
[[ $(cat "$NETNS") == otra-red ]] || falla 'armar cortado a medias dejó restos'
ajenas=$(grep -vxF 'netns list' "$REGISTRO" | grep -vE '^(-n|netns (add|del|exec|pids)) sr06-(irma|bruno|camioneta|servicios|r1)( |$)' || true)
[[ -z "$ajenas" ]] || falla "hay una orden de ip fuera de los cinco namespaces: $ajenas"

echo '== la escritura, con el nft de esta máquina'
nft=$(PATH="$PATH:/usr/sbin:/sbin" command -v nft || true)
if [[ -z "$nft" ]]; then
    echo 'No hay nft: esta parte no se probó.'
else
    "$nft" --version
    echo 'table inet filtro { chain forward { tcp dprt 22 accept } }' > rota.nft
    if "$nft" -c -f rota.nft > salida 2>&1; then falla 'nft aceptó una regla mal escrita'; fi
    if ! grep -q 'syntax error' salida; then
        echo "Sin permisos, este nft no llega a leer el archivo: esta parte no se probó ($(head -1 salida))"
    else
        for archivo in organillos/*.nft quesos/*.nft marmol/*.nft base.nft; do
            if "$nft" -c -f "$archivo" > salida 2>&1; then echo "nft acepta $archivo"; continue; fi
            if grep -q 'syntax error' salida; then falla "nft no acepta $archivo: $(cat salida)"; fi
            echo "sin errores de escritura: $archivo ($(head -1 salida))"
        done
    fi
fi

echo '== SSH, con un sshd de verdad'
if [[ -z "$con_sshd" ]]; then
    echo 'No es Linux o falta sshd: esta parte no se probó.'
else
    wait "$ensayo" || falla "ensayo.sh: $(cat ensayo; cat comparar || true)"
    cat comparar ensayo
    # Cambian los puertos que elige el sistema, las claves y la versión; lo demás tiene que ser lo guardado, sin su encabezado.
    # OpenSSH termina sus avisos con \r\n, y el registro del CI, de donde salió lo guardado, le quita el \r.
    limpio() { tr -d '\r' < "$1" | sed -E '/^#/d; /^OpenSSH_/d; s/SHA256:[^ ]*/SHA256/; s/(nistp384 ).*/\1/; s/((port|a|de|originator) (127\.[0-9.]+ port |127\.[0-9.]+:)?)[0-9]{5}/\1N/g; s/:[34569][0-9]{4}/:N/g'; }
    if [[ -s ssh/salidas.txt ]]; then
        diff <(limpio ssh/salidas.txt) <(limpio ensayo) || falla 'salidas.txt no es lo que da ensayo.sh'
        echo 'salidas.txt coincide con esta corrida.'
    else
        falla 'falta ssh/salidas.txt: se arma con la salida de arriba'
    fi
fi
echo 'Todo bien.'
