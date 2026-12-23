#!/usr/bin/env bash
# Prueba el programa y el comprobador. No abre conexiones ni usa sudo.
# Comprueba también las salidas que citan la práctica y las soluciones.
set -euo pipefail
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R "$lab"/redes "$lab"/capturas "$lab"/*.py "$lab"/*.sh "$tmp"
cd "$tmp"

falla() { echo "FALLA: $*" >&2; exit 1; }
d() { python3 -I diagnostico.py "$@" 2>&1 || true; }
da() { # lo que tiene que decir, y la orden
    local espera=$1; shift
    local dio; dio=$(d "$@")
    [[ $dio == "$espera" ]] || falla "$*: esperaba «${espera}» y dio «${dio}»"
}
red=trabajo/aeroclub.txt
url=https://planes.aero.test:9443/
nada='planes.aero.test, puerto 9443: sin respuesta'
cambiar() { sed "$1" "$red" > nueva; cmp -s nueva "$red" && falla "no cambió nada: $1"; mv nueva "$red"; }
rechaza() { # qué tiene que decir, y el nombre de la prueba
    local dio; if dio=$(bash check.sh); then falla "aceptó: $2"; fi
    grep -qF -- "$1" <<< "$dio" || falla "$2: faltó «$1» en «${dio}»"
}
acepta() { bash check.sh > salida || falla "rechazó: $1: $(cat salida)"; }

echo '== preparar.sh no pisa'
bash preparar.sh > /dev/null
echo '# mío' >> "$red"
bash preparar.sh | grep -q 'ya está y no se toca' || falla 'preparar.sh no avisó'
tail -1 "$red" | grep -q '# mío' || falla 'preparar.sh pisó un archivo'
[[ $(ls trabajo) == $'aeroclub.txt\nrefugio.txt' ]] || falla 'cambió lo que hay en trabajo/'

echo '== la captura del astillero'
d intentos redes/astillero.txt pizarra | cmp - capturas/astillero.txt || falla 'la captura no sale del programa'
python3 -I - <<'PY'
import sys
sys.path.insert(0, ".")
from diagnostico import numeros_rst
# RFC 9293, §3.5.2: con ACK, el RST lleva ese número; sin ACK, seq 0 y ack = seq + largo.
assert numeros_rst(990314555, 2718840021, 48) == "Flags [R], seq 2718840021, length 0"
assert numeros_rst(1804220117, None, 1) == "Flags [R.], seq 0, ack 1804220118, length 0"
assert numeros_rst(2**32 - 1, None, 1) == "Flags [R.], seq 0, ack 0, length 0"
PY

echo '== el aeroclub, falla por falla'
da 'planes.aero.test, puerto 9443: conexión rechazada' pedir $red despacho $url
da 'planes.aero.test, puerto 9443: conexión rechazada' pedir $red tablero $url
da "$nada" pedir $red despacho $url -6
da $'A    10.112.40.20\nAAAA 2001:db8:a1:40::26' nombre $red despacho planes.aero.test
da '200 OK. Contestó 2001:db8:a1:40::20' pedir $red despacho http://archivo.aero.test:8200/
da 'sin respuesta' ping $red despacho 10.112.40.26
da 'sin respuesta' ping $red despacho 10.112.40.20
da 'contesta, ttl 64' ping $red despacho 10.112.4.1
da 'rechazada' conectar $red despacho 10.112.40.20 9443
da 'sin respuesta' conectar $red despacho 10.112.40.26 9443
da '(no pasó nada por ahí)' capturar $red despacho 10.112.40.20 9443 planes
da $'IP (ttl 63) 10.112.4.30.41000 > 10.112.40.20.9443: Flags [S], seq 1000, length 0\nIP (ttl 64) 10.112.40.20.9443 > 10.112.4.30.41000: Flags [R.], seq 0, ack 1001, length 0' \
    capturar $red despacho 10.112.40.20 9443 archivo
rechaza 'fila 1, desde oficina' 'la red del principio'

cambiar 's/registro planes.aero.test A .*/registro planes.aero.test A 10.112.40.26/'
da "$nada" pedir $red despacho $url
da "$nada" pedir $red tablero $url
da 'IP (ttl 64) 10.112.4.30.41000 > 10.112.40.26.9443: Flags [S], seq 1000, length 0' capturar $red despacho 10.112.40.26 9443 r1:oficina
da '(no pasó nada por ahí)' capturar $red despacho 10.112.40.26 9443 r1:equipos
rechaza 'fila 1, desde hangar' 'solo el nombre'

cambiar 's/40.20 tcp dport 9443/40.26 tcp dport 9443/'
da "$nada" pedir $red despacho $url
da 'certificado rechazado: no conozco la autoridad que lo firmó' pedir $red tablero $url
da $'IP (ttl 63) 10.112.4.30.41000 > 10.112.40.26.9443: Flags [S], seq 1000, length 0\nARP, Request who-has 10.112.4.30 tell 10.112.40.26' \
    capturar $red despacho 10.112.40.26 9443 r1:equipos
rechaza 'fila 1, desde oficina' 'el nombre y la regla'

cambiar 's#40.26/18#40.26/24#'
da 'certificado rechazado: no conozco la autoridad que lo firmó' pedir $red despacho $url
rechaza 'fila 1, desde oficina' 'también el prefijo'
cambiar 's/| Instalador/| Autoridad del aeroclub/'
da '200 OK. Contestó 10.112.40.26' pedir $red despacho $url
da '200 OK. Contestó 10.112.40.26' pedir $red tablero $url
da "$nada" pedir $red despacho $url -6
rechaza 'fila 1, desde oficina' 'anda por IPv4 y no por IPv6'
regla='    regla iifname { "oficina", "hangar" } ip6 daddr 2001:db8:a1:40::26 tcp dport 9443 accept'
cambiar "s/^    regla ct state.*/&\\
$regla/"
da '200 OK. Contestó 2001:db8:a1:40::26' pedir $red despacho $url
da '200 OK. Contestó 10.112.40.26' pedir $red despacho $url -4
acepta 'la red reparada'
cp "$red" bien

echo '== la predicción del cierre y el extra'
cambiar 's/registro planes.aero.test A .*/registro planes.aero.test A 10.112.40.20/'
da '200 OK. Contestó 2001:db8:a1:40::26' pedir $red despacho $url
da "$nada" pedir $red despacho $url -4
da '200 OK. Contestó 2001:db8:a1:40::26' pedir $red despacho $url -6
cp bien "$red"
cambiar 's/certificado .*/certificado planes-nuevo.aero.test | Instalador | 2027-03-31/'
da 'certificado rechazado: no conozco la autoridad que lo firmó' pedir $red despacho $url -4
cambiar 's/| Instalador/| Autoridad del aeroclub/'
da 'certificado rechazado: no vale para el nombre que pedí' pedir $red despacho $url -4

echo '== otras reparaciones que valen'
vale() { cp bien "$red"; cambiar "$2"; acepta "$1"; }
vale 'una ruta más específica en lugar del prefijo' 's#40.26/24#40.26/18#; s#^    escucha \*:9443 https#    ruta 10.112.4.0/23 via 10.112.40.1\
&#'
vale 'un certificado para todos los nombres' 's/planes.aero.test |/*.aero.test |/'
vale 'un certificado con los dos nombres' 's/planes.aero.test |/planes-nuevo.aero.test, planes.aero.test |/'
vale 'la dirección de la red como origen, además de la interfaz' 's#regla iifname "oficina" ip daddr#regla iifname "oficina" ip saddr 10.112.4.0/23 ip daddr#'
vale 'la política escrita como última regla' 's/^    politica drop/    politica accept/; $s/$/\
    regla drop/'
vale 'dos escuchas en lugar de una' 's/^    escucha \*:9443 https/    escucha 0.0.0.0:9443 https\
    escucha [::]:9443 https/'
vale 'otra dirección para planes' 's/10\.112\.40\.26/10.112.40.31/'
vale 'una regla por red' "s/^$regla/    regla iifname \"oficina\" ip6 daddr 2001:db8:a1:40::26 tcp dport 9443 accept\\
    regla iifname \"hangar\" ip6 daddr 2001:db8:a1:40::26 tcp dport 9443 accept/"
vale 'th dport' '/tcp dport 53/d; s/udp dport 53/th dport 53/'

# No son el prefijo de la red, y la clase lo dice: el comprobador no compara con el plano.
for n in 19 20 21 25 26 27; do vale "el prefijo /$n" "s#40.26/24#40.26/$n#"; done
vale 'ct state new' 's/tcp dport 9443 accept/tcp dport 9443 ct state new accept/'

echo '== reparaciones que no valen'
no() { cp bien "$red"; cambiar "$3"; rechaza "$2" "$1"; }
mas='ninguna fila permite'
no 'confiar en el instalador' 'autoridades' 's/planes.aero.test | Autoridad del aeroclub/planes.aero.test | Instalador/; s/^    confia Autoridad del aeroclub/&\
    confia Instalador/'
no 'sin mirar la interfaz' "$mas" 's/regla iifname { "oficina", "hangar" } ip daddr/regla ip daddr/'
no 'un origen que se puede escribir' "$mas" 's#regla iifname "oficina" ip daddr#regla ip saddr 10.112.4.0/23 ip daddr#'
no 'todos los puertos' "$mas" 's/ip daddr 10.112.40.26 tcp dport 9443/ip daddr 10.112.40.26/'
no 'cualquier destino' "$mas" 's/ip6 daddr 2001:db8:a1:40::26 tcp/tcp/'
no 'política accept' "$mas" 's/politica drop/politica accept/'
no 'conexiones nuevas desde equipos' "$mas" 's/^    politica drop/&\
    regla iifname "equipos" accept/'
no 'respuestas por puerto de origen' "$mas" 's/^    politica drop/&\
    regla tcp sport 9443 accept/'
no 'también visitas' "$mas" 's/{ "oficina", "hangar" } ip6/{ "oficina", "hangar", "visitas" } ip6/'
no 'la regla vieja quedó' "$mas" 's/^    politica drop/&\
    regla iifname "oficina" ip daddr 10.112.40.20 tcp dport 9443 accept/'
no 'paquetes inválidos' "$mas" 's/established,related accept/established,related,invalid accept/'
no 'todo lo que no sea nuevo' "$mas" 's/ct state established,related accept/ct state != new accept/'
no 'dos registros A' 'fila 1, desde oficina' 's/^    registro planes.aero.test A .*/&\
    registro planes.aero.test A 10.112.40.20/'
no 'dos registros A, al revés' 'fila 1, desde hangar' 's/^    registro planes.aero.test A .*/    registro planes.aero.test A 10.112.40.20\
&/'
no 'un AAAA de más' 'fila 1, desde oficina' 's/^    registro planes.aero.test AAAA .*/&\
    registro planes.aero.test AAAA 2001:db8:a1:40::99/'
for n in 16 17 18 28; do no "el prefijo /$n" 'fila 1, desde oficina' "s#40.26/24#40.26/$n#"; done
no 'otro DNS' 'no se toca' 's/^    dns 10.112.40.53/    dns 10.112.40.20/'
no 'sin DNS' 'no se toca' '/^    dns /d'
no 'media oficina' 'fila 2, desde oficina' 's#regla iifname "oficina" ip daddr#regla iifname "oficina" ip saddr 10.112.4.0/24 ip daddr#'
no 'un solo equipo' 'fila 2, desde oficina' 's#regla iifname "oficina" ip daddr#regla iifname "oficina" ip saddr 10.112.4.30 ip daddr#'
no 'una ruta para media oficina' 'fila 1, desde oficina' 's#40.26/24#40.26/18#; s#^    escucha \*:9443 https#    ruta 10.112.4.0/24 via 10.112.40.1\
&#'
no 'certificado vencido' 'fila 1' 's/2027-03-31/2026-03-31/'
no 'solo IPv4 en planes' 'fila 1' 's/escucha \*:9443/escucha 0.0.0.0:9443/'
no 'DNS sin TCP' 'fila 3' '/ip daddr 10.112.40.53 tcp dport 53/d'
no 'sin las respuestas' 'fila 1' '/established/d'
no 'un puerto nuevo en archivo' 'no se toca' 's/^    escucha \*:8200 http/&\
    escucha *:9443 https/'
# Sin cualquiera de las reglas buenas, alguna fila deja de cumplirse.
for n in $(grep -n '^    regla' bien | cut -d: -f1); do no "sin la línea $n" 'No se cumple' "${n}d"; done

echo '== archivos mal escritos'
mal() { cp bien "$red"; cambiar "$2"; if d comprobar aeroclub | grep -qF -- "$1"; then return; fi; falla "«$1» no apareció: $(d comprobar aeroclub)"; }
mal 'está en dos equipos' 's/10\.112\.40\.26/10.112.40.20/'
mal 'le falta el prefijo' 's#10.112.40.26/24#10.112.40.26#'
mal 'no es de IPv4' 's/ip daddr 10.112.40.26/ip daddr 2001:db8:a1:40::26/'
mal 'no entiendo «puerto»' 's/tcp dport 9443/puerto 9443/'
mal 'le sobran bits: el de esa red es 10.112.40.0/24' 's#ip daddr 10.112.40.26#ip daddr 10.112.40.26/24#'
mal 'le sobran bits: el de esa red es 0.0.0.0/0' 's#ruta default via 10.112.40.1#ruta 10.112.40.1/0 via 10.112.40.1#'
mal 'se escribe «registro' 's/A 10.112.40.26/A 10.112.40.260/'
mal 'se escribe «interfaz' 's#interfaz equipos 10.112.40.26/24#interfaz 10.112.40.26/24#'
mal 'se escribe «certificado' 's/| 2027-03-31/| marzo/'
mal 'no entiendo «10.112.40.260»' 's/ip daddr 10.112.40.26/ip daddr 10.112.40.260/'
mal 'no entiendo «https»' 's/tcp dport 9443/tcp dport https/'
mal 'falta accept, drop o reject' 's/tcp dport 9443 accept/tcp dport 9443/'

echo '== el refugio del ensayo'
r=trabajo/refugio.txt; u=http://10.160.20.14:7700/
da '10.160.20.14, puerto 7700: sin respuesta' pedir $r guardia $u
da '(no pasó nada por ahí)' capturar $r guardia 10.160.20.14 7700 camas
if bash check.sh refugio > /dev/null; then falla 'aceptó el refugio sin reparar'; fi
sed '/0\/24 drop/d' $r > nueva && mv nueva $r
da '10.160.20.14, puerto 7700: conexión rechazada' pedir $r guardia $u
da $'IP (ttl 63) 10.160.10.21.41000 > 10.160.20.14.7700: Flags [S], seq 1000, length 0\nIP (ttl 64) 10.160.20.14.7700 > 10.160.10.21.41000: Flags [R.], seq 0, ack 1001, length 0' \
    capturar $r guardia 10.160.20.14 7700 camas
if bash check.sh refugio > /dev/null; then falla 'aceptó el refugio a medias'; fi
sed 's/127.0.0.1:7700/*:7700/' $r > nueva && mv nueva $r
da '200 OK. Contestó 10.160.20.14' pedir $r guardia $u
bash check.sh refugio > /dev/null || falla 'rechazó el refugio reparado'

echo '== sin nada de más'
[[ $(grep -cE '^(import|from) (socket|subprocess|requests|os)\b' diagnostico.py || true) == 0 ]] || falla 'el programa no tiene que abrir nada'
echo 'Todo bien.'
