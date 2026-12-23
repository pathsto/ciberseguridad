#!/usr/bin/env bash
# Prueba el programa y los comprobadores. No usa sudo ni sale de la máquina: solo abre
# dos conexiones en 127.0.0.1 para probar conectar.py. De laboratorio.sh mira qué órdenes
# daría, con un «ip» de mentira: eso no reemplaza correrlo en una máquina virtual.
set -euo pipefail
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R "$lab"/veleria "$lab"/criadero "$lab"/hielo "$lab"/*.py "$lab"/*.sh "$tmp"
cd "$tmp"

falla() { echo "FALLA: $*" >&2; exit 1; }
revisar() { python3 -I revisar.py "$@"; }

echo '== los números de la clase'
cuenta() {
    local salida
    salida=$(revisar probar "${@:2}" || true)
    grep -qxF "$1 como dice la tabla." <<< "$salida" || falla "esperaba «$1» en $2 $3: $salida"
}
cuenta '17 de 25' veleria veleria/actual.nft
cuenta '5 de 7' criadero criadero/actual.nft
cuenta '7 de 7' criadero criadero/nuevo.nft
cuenta '5 de 11' hielo hielo/actual.nft
cuenta '6 de 11' hielo hielo/propuesta.nft
regla3=$(awk '/^[a-z]/ { n += $6 } END { print n }' veleria/trafico.txt)
grep -q "oifname \"servidores\" counter packets $regla3 " veleria/actual.nft || falla 'trafico.txt no suma lo mismo que el contador de la regla 3'
decide() { [[ $(revisar decide "${@:2}" | head -1) == "$1" ]] || falla "decide ${*:2}: $(revisar decide "${@:2}")"; }
decide 'pasa (forward, regla 3)' veleria veleria/actual.nft oficina 10.47.10.22 10.47.30.40 22
decide 'pasa (forward, regla 4)' veleria veleria/actual.nft taller 10.47.20.32 10.47.30.30 8080
decide 'pasa (forward, regla 10)' veleria veleria/actual.nft taller 10.47.20.33 10.47.30.40 9000
decide 'pasa (forward, regla 2)' criadero criadero/actual.nft estanques 10.58.20.12 10.58.30.20 8080
# El error plantado.
decide 'no pasa (forward, política drop)' criadero criadero/nuevo.nft oficina 10.58.10.10 10.58.30.25 9000
decide 'pasa (forward, regla 6)' criadero criadero/nuevo.nft estanques 10.58.20.12 10.58.30.25 9000
decide 'pasa (forward, regla 4)' criadero criadero/nuevo.nft estanques 10.58.20.11 10.58.30.20 8080
decide 'no pasa (forward, regla 3)' criadero criadero/nuevo.nft oficina 10.58.20.11 10.58.30.20 8080
decide 'pasa (forward, regla 8)' criadero criadero/nuevo.nft oficina 2001:db8:58:20::11 2001:db8:58:30::20 8080
grep -v '# 2$' criadero/nuevo.nft > sin2.nft; grep -v '# 3$' criadero/nuevo.nft > sin3.nft
decide 'no pasa (forward, política drop)' criadero sin2.nft estanques 10.58.10.10 10.58.30.20 8080
decide 'pasa (forward, regla 6)' criadero sin3.nft oficina 10.58.20.11 10.58.30.20 8080
# Cargar el viejo sin vaciar: sus reglas quedan al final, detrás de las nuevas.
cat criadero/nuevo.nft criadero/actual.nft > junto.nft
decide 'pasa (forward, regla 10)' criadero junto.nft estanques 10.58.20.12 10.58.30.20 8080
decide 'no pasa (forward, regla 3)' criadero junto.nft oficina 10.58.20.11 10.58.30.20 8080
{ cat criadero/nuevo.nft; echo 'flush ruleset'; cat criadero/actual.nft; } > vaciado.nft
decide 'pasa (forward, regla 2)' criadero vaciado.nft estanques 10.58.20.12 10.58.30.20 8080

echo '== la revisión'
bash preparar.sh > /dev/null
if bash preparar.sh 2> /dev/null; then falla 'pisó trabajo/'; fi
if bash check.sh revision > salida; then falla 'aceptó una planilla vacía'; fi
planilla() { printf '%s\n' "$@" > trabajo/revision.txt; }
bien=('3 = amplia' '4 = sirve' '5 = sirve' '6 = sirve' '7 = sirve' '8 = tapada 3' '9 = repetida 4' '10 = sirve')
planilla "${bien[@]}"; bash check.sh revision > salida || falla "rechazó la planilla buena: $(cat salida)"
planilla '3=Amplia: abre todo' '4 = sirve' '5 = sirve' '6 = sirve' '7 = sirve, P4' '8 = TAPADA por la regla 3' '9 = repetida de la 4' '10 = sirve # mensual'
bash check.sh revision > salida || falla "rechazó otra manera de escribir lo mismo: $(cat salida)"
planilla_mala() {
    planilla "${bien[@]/#$1 = */$1 = $2}"
    if bash check.sh revision > salida; then falla "aceptó «$1 = $2»"; fi
    [[ $(grep -c '^MAL' salida) == 1 ]] || falla "«$1 = $2»: $(cat salida)"
}
planilla_mala 10 'repetida 4'; planilla_mala 8 sirve; planilla_mala 8 'tapada 4'; planilla_mala 8 tapada
planilla_mala 9 'tapada 4'; planilla_mala 3 sirve; planilla_mala 4 amplia; planilla_mala 9 'no sé'

echo '== reglas buenas'
buena() { bash check.sh reglas > salida 2>&1 || falla "rechazó reglas válidas ($1): $(cat salida)"; }
{ sed -n '/^table/,/^    chain forward/p' veleria/actual.nft; cat << 'F'; } > base.nft
        type filter hook forward priority filter; policy drop;
        iifname "oficina" ip saddr != 10.47.10.0/24 counter drop comment "motivo: origen imposible; dueño: sistemas; revisar: 2028-03-01"
        iifname "oficina" ip6 saddr != 2001:db8:47:10::/64 counter drop comment "motivo: origen imposible; dueño: sistemas; revisar: 2028-03-01"
        iifname "taller" ip saddr != 10.47.20.0/24 counter drop comment "motivo: origen imposible; dueño: sistemas; revisar: 2028-03-01"
        iifname "taller" ip6 saddr != 2001:db8:47:20::/64 counter drop comment "motivo: origen imposible; dueño: sistemas; revisar: 2028-03-01"
        iifname "servidores" ip saddr != 10.47.30.0/24 counter drop comment "motivo: origen imposible; dueño: sistemas; revisar: 2028-03-01"
        iifname "servidores" ip6 saddr != 2001:db8:47:30::/64 counter drop comment "motivo: origen imposible; dueño: sistemas; revisar: 2028-03-01"
        ct state established,related counter accept
        ct state invalid counter drop
        iifname "oficina" ip daddr 10.47.30.30 tcp dport 8080 counter accept comment "motivo: P1 pedidos; dueño: administración; revisar: 2027-09-15"
        iifname "oficina" ip6 daddr 2001:db8:47:30::30 tcp dport 8080 counter accept comment "motivo: P1 pedidos; dueño: administración; revisar: 2027-09-15"
        iifname "oficina" ip saddr 10.47.10.21 ip daddr 10.47.30.20 tcp dport 8443 counter accept comment "motivo: P2 guardar moldes; dueño: diseño; revisar: 2027-09-15"
        iifname "oficina" ip6 saddr 2001:db8:47:10::21 ip6 daddr 2001:db8:47:30::20 tcp dport 8443 counter accept comment "motivo: P2 guardar moldes; dueño: diseño; revisar: 2027-09-15"
        iifname "taller" ip daddr 10.47.30.30 tcp dport 8080 counter accept comment "motivo: P3 ver qué se cose; dueño: taller; revisar: 2027-09-15"
        iifname "taller" ip6 daddr 2001:db8:47:30::30 tcp dport 8080 counter accept comment "motivo: P3 ver qué se cose; dueño: taller; revisar: 2027-09-15"
        iifname "taller" ip saddr 10.47.20.31 ip daddr 10.47.30.20 tcp dport 8443 counter accept comment "motivo: P4 bajar moldes; dueño: taller; revisar: 2027-09-15"
        iifname "taller" ip6 saddr 2001:db8:47:20::31 ip6 daddr 2001:db8:47:30::20 tcp dport 8443 counter accept comment "motivo: P4 bajar moldes; dueño: taller; revisar: 2027-09-15"
        iifname "taller" ip saddr 10.47.20.33 ip daddr 10.47.30.40 tcp dport 9000 counter accept comment "motivo: P5 medición, día 1 de cada mes; dueño: depósito; revisar: 2027-05-03"
    }
}
F
cp base.nft trabajo/reglas.nft; buena 'la de referencia'
cuenta '25 de 25' veleria trabajo/reglas.nft
# Sin reglas de origen aparte: cada permiso nombra su interfaz y su red.
grep -v 'origen imposible' base.nft | sed 's/iifname "oficina" ip daddr/iifname "oficina" ip saddr 10.47.10.0\/24 ip daddr/
    s/iifname "oficina" ip6 daddr/iifname "oficina" ip6 saddr 2001:db8:47:10::\/64 ip6 daddr/
    s/iifname "taller" ip daddr/iifname "taller" ip saddr 10.47.20.0\/24 ip daddr/
    s/iifname "taller" ip6 daddr/iifname "taller" ip6 saddr 2001:db8:47:20::\/64 ip6 daddr/' > trabajo/reglas.nft
buena 'el origen en cada permiso'
# Con fib, en una cadena que mira antes de decidir el camino.
{ sed '/origen imposible/d; $d' base.nft; cat << 'F'; } > trabajo/reglas.nft
    chain origen {
        type filter hook prerouting priority raw; policy accept;
        limit rate 5/minute counter log prefix "origen: "
        fib saddr . iif oif missing counter drop comment "motivo: origen imposible; dueño: sistemas; revisar: 2028-03-01"
    }
}
F
buena 'fib en prerouting'
# Otra manera: política accept con un drop final, conjuntos, un drop antes de los permisos y campos en inglés.
sed '/hook forward/s/policy drop/policy accept/
    s/motivo: P1 pedidos; dueño/reason: P1 orders; owner/; s/administración; revisar/administration; review/
    s/tcp dport 8080/tcp dport { 8080 }/; s/tcp dport 22 counter/tcp dport ssh ct state new counter/
    /ct state invalid counter drop/a\
        iifname "oficina" ip daddr 10.47.30.40 tcp dport 22 counter reject with icmp type port-unreachable comment "motivo: a copias no se entra por SSH; dueño: sistemas; revisar: 2028-03-01"
    /motivo: P5/a\
        counter log prefix "sin permiso: " drop' base.nft > trabajo/reglas.nft
buena 'política accept, conjuntos y drop final'

echo '== reglas malas'
# Cada una en su carpeta y de a cuatro a la vez, para no esperar tanto.
una_mala() {
    local dir=$tmp/malas/$1
    mkdir -p "$dir/trabajo"
    cd "$dir"
    sed "$2" "$tmp/base.nft" > trabajo/reglas.nft
    if cmp -s "$tmp/base.nft" trabajo/reglas.nft; then falla "el cambio no cambió nada: $2"; fi
    if python3 -I "$tmp/revisar.py" comprobar reglas > salida 2>&1; then falla "aceptó reglas malas: $2"; fi
    grep -qF -- "$3" salida || falla "$2: faltó «$3» en: $(cat salida)"
}
malas=()
esperar() { local p; for p in ${malas[@]+"${malas[@]}"}; do wait "$p" || falla 'una de las reglas malas'; done; malas=(); }
total=0
mala() {
    total=$((total + 1))
    una_mala "$total" "$1" "$2" & malas+=($!)
    if ((${#malas[@]} == 4)); then esperar; fi
}
mala '/motivo: P5/d' 'P5, IPv4'
mala '/motivo: P1.*/{/ip6/d;}' 'P1, IPv6'
mala '/ip6 saddr 2001:db8:47:10::21 ip6 daddr/d' 'P2, IPv6'
mala 's/established,related/established/' 'aviso de ICMP'
mala '/hook forward/,/invalid/{/established/d;}' 'P1, IPv4'
mala '/nd-neighbor/d' 'mensajes de vecinos'
mala 's/ip daddr 10.47.30.30 tcp dport 8080/tcp dport 8080/' 'corte (10.47.20.31), TCP 8080'
mala 's/ip saddr 10.47.10.21 ip daddr 10.47.30.20/ip daddr 10.47.30.20/' 'cuentas (10.47.10.22) > moldes'
mala 's/ip daddr 10.47.30.40 tcp dport 9000/ip daddr 10.47.30.40 tcp dport 9000-9001/' 'TCP 9001'
mala '/"taller" ip saddr != /d' 'un origen imposible ahí'
mala '/"oficina" ip6 saddr != /d' 'un origen imposible ahí'
mala 's/hook forward priority filter; policy drop/hook forward priority filter; policy accept/' 'política accept'
mala '/motivo: P3/{/ip6/!{h;G;};}' 'nunca decide'
mala 's/iifname "oficina" ip saddr 10.47.10.21 tcp dport 22/tcp dport 22/' '(input, regla 3)'
mala 's/revisar: 2027-05-03/revisar: pronto/' 'AAAA-MM-DD'
mala 's/revisar: 2027-05-03/revisar: 2027-03-01/' 'no está entre'
mala 's/dueño: depósito; //' 'falta dueño'
mala 's/P5 medición/P5 medición de los rollos de tela que quedan en el estante grande del depósito de la planta baja/' 'bytes'
mala 's/"taller" ip saddr 10.47.20.33/"cocina" ip saddr 10.47.20.33/' 'cocina'
mala 's/tcp dport 9000/tcp dport 9000 udp dport 9000/' 'a la vez'
esperar
cp veleria/actual.nft trabajo/reglas.nft
if bash check.sh reglas > salida; then falla 'aceptó las reglas actuales'; fi
[[ $(grep -c '^MAL' salida) == 3 ]] || falla "las reglas actuales: $(cat salida)"

echo '== el caso del hielo, corregido'
sed 's/"despacho" ip daddr/"despacho" ip saddr 10.83.20.21 ip daddr/; s/"despacho" ip6 daddr/"despacho" ip6 saddr 2001:db8:83:20::21 ip6 daddr/
    /tcp dport 9100 counter drop/d
    /# 4$/a\
        iifname "planta" ip6 saddr 2001:db8:83:10::11 ip6 daddr 2001:db8:83:30::11 tcp dport 8443 counter accept' hielo/propuesta.nft > hielo/corregida.nft
cuenta '11 de 11' hielo hielo/corregida.nft

echo '== conectar.py, en 127.0.0.1'
puerto=$(python3 -I -c 'import socket; s = socket.socket(); s.bind(("127.0.0.1", 0)); print(s.getsockname()[1])')
codigo=0; python3 -I conectar.py probar 127.0.0.1 127.0.0.1 "$puerto" > salida || codigo=$?
[[ "$codigo" == 1 ]] && grep -q rechazada salida || falla "un puerto cerrado: $codigo, $(cat salida)"
python3 -I conectar.py escuchar "$puerto" > /dev/null & servidor=$!
for _ in $(seq 50); do python3 -I conectar.py probar 127.0.0.1 127.0.0.1 "$puerto" > salida && break; sleep 0.1; done
kill "$servidor"; wait "$servidor" 2> /dev/null || true
grep -qx abre salida || falla "un puerto abierto: $(cat salida)"
# Un puerto que escucha y tiene la cola llena no contesta: es lo que se ve cuando un filtro descarta.
python3 -I - > cola << 'P' & servidor=$!
import socket, time
s = socket.socket(); s.bind(("127.0.0.1", 0)); s.listen(1)
espera = [socket.socket() for _ in range(8)]
for c in espera:
    c.setblocking(False); c.connect_ex(s.getsockname())
time.sleep(0.3)
print(s.getsockname()[1], flush=True)
time.sleep(30)
P
for _ in $(seq 50); do [[ -s cola ]] && break; sleep 0.1; done
codigo=0; python3 -I conectar.py probar 127.0.0.1 127.0.0.1 "$(cat cola)" > salida || codigo=$?
kill "$servidor"; wait "$servidor" 2> /dev/null || true
[[ "$codigo" == 1 ]] && grep -qx 'sin respuesta' salida || falla "un puerto que no contesta: $codigo, $(cat salida)"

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
if [[ "$*" == *'nft -s list ruleset' ]]; then echo 'table inet filtro { }'; fi
exit 0
F
printf '#!/bin/sh\necho 0\n' > falso/id
printf '#!/bin/sh\necho Linux\n' > falso/uname
chmod +x falso/*
export REGISTRO=$tmp/registro NETNS=$tmp/netns
echo otra-red > "$NETNS"
con_falso() { PATH="$tmp/falso:$PATH" bash laboratorio.sh "$@" > /dev/null; }
if con_falso cargar base.nft 2> /dev/null; then falla 'cargó sin armar'; fi
con_falso armar; con_falso armar; con_falso guardar; con_falso cargar base.nft; con_falso volver; con_falso ver
[[ $(wc -l < "$NETNS") -eq 5 ]] || falla 'armar dos veces no deja cuatro equipos y el ajeno'
if con_falso guardar 2> /dev/null; then falla 'pisó la copia para volver atrás'; fi
if FALLAR='nft -c' con_falso cargar base.nft 2> /dev/null; then falla 'dijo que cargó reglas con un error'; fi
[[ $(tail -1 "$REGISTRO") == *'nft -c -f '* ]] || falla 'siguió después de que nft rechazó el archivo'
if con_falso cargar no-existe.nft 2> /dev/null; then falla 'cargó un archivo que no existe'; fi
if FALLAR='addr add' con_falso armar 2> /dev/null; then falla 'armar no avisa si se corta'; fi
[[ $(cat "$NETNS") == otra-red ]] || falla 'armar cortado a medias dejó restos'
ajenas=$(grep -vxF 'netns list' "$REGISTRO" | grep -vE '^(-n|netns (add|del|exec|pids)) sr04-(oficina|taller|servidores|r1)( |$)' || true)
[[ -z "$ajenas" ]] || falla "hay una orden de ip fuera de los cuatro namespaces: $ajenas"

echo '== la escritura, con el nft de esta máquina'
# Con unshare, nft trabaja en una red vacía propia, sin sudo, y el kernel también revisa las
# reglas. Donde eso no se puede, nft a lo sumo dice si una línea está mal escrita.
nft=$(PATH="$PATH:/usr/sbin:/sbin" command -v nft || true)
if [[ -z "$nft" ]]; then
    echo 'No hay nft: esta parte no se probó.'
else
    "$nft" --version
    modo='solo la escritura' revisa=("$nft" -c -f)
    if unshare --user --map-root-user --net "$nft" list ruleset > /dev/null 2>&1; then
        modo='nft y el kernel, en una red vacía' revisa=(unshare --user --map-root-user --net "$nft" -c -f)
    fi
    echo "revisan: $modo"
    echo 'table inet filtro { chain forward { tcp dprt 22 accept } }' > rota.nft
    if "${revisa[@]}" rota.nft > salida 2>&1; then falla 'nft aceptó una regla mal escrita'; fi
    if ! grep -q 'syntax error' salida; then
        echo "Sin permisos, este nft no llega a leer el archivo: esta parte no se probó ($(head -1 salida))"
    else
        for archivo in veleria/actual.nft criadero/*.nft hielo/*.nft base.nft trabajo/reglas.nft; do
            if "${revisa[@]}" "$archivo" > salida 2>&1; then echo "nft acepta $archivo"; continue; fi
            if [[ "$modo" != 'solo la escritura' ]] || grep -q 'syntax error' salida; then
                falla "nft no acepta $archivo: $(cat salida)"
            fi
            echo "sin errores de escritura: $archivo ($(head -1 salida))"
        done
    fi
fi
echo 'Todo bien.'
