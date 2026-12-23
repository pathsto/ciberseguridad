#!/usr/bin/env bash
# Prueba el programa, las rondas y el comprobador de reglas. No abre conexiones ni usa sudo.
# De laboratorio.sh solo mira qué órdenes daría, con un «ip» de mentira:
# eso no reemplaza correrlo en una máquina virtual.
set -euo pipefail
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R "$lab"/reglas "$lab"/paquetes "$lab"/capturas "$lab"/red.txt "$lab"/*.py "$lab"/*.sh "$tmp"
cd "$tmp"

falla() { echo "FALLA: $*" >&2; exit 1; }
filtro() { python3 -I filtro.py "$@"; }

# Una línea por paquete: quién decide y si pasa.
resumen() {
    filtro pasar "reglas/$1.nft" "paquetes/$2.txt" | awk '
        /^   estado/ { sub(/^   /, ""); sub(/:.*/, ""); d = $0 }
        /^   no cruza/ { print "no cruza"; next }
        /^   (NO )?PASA/ { print d "; " ($1 == "NO" ? "no" : "si") }'
}
espera() { diff <(resumen "$1" "$2") - || falla "cambió el resultado de $1 con $2"; }

echo '== los casos de la clase'
espera lectura lectura << 'F'
estado new; decide forward, regla 3; si
estado established; decide forward, regla 1; si
estado new; decide forward, regla 4; si
estado established; decide forward, regla 1; si
estado new; decide forward, política drop; no
F
espera orden orden << 'F'
estado new; decide forward, regla 5; si
estado established; decide forward, regla 4; si
estado new; decide forward, regla 2; si
estado new; decide forward, regla 3; no
estado new; decide forward, regla 6; si
estado established; decide forward, regla 4; si
estado new; decide forward, regla 6; si
estado invalid; decide input, política drop; no
estado new; decide forward, regla 7; si
estado new; decide input, regla 2; si
F
espera radio radio << 'F'
estado new; decide forward, regla 2; si
estado new; decide forward, regla 2; si
estado new; decide input, política drop; no
estado new; decide forward, regla 3; no
estado new; decide forward, política accept; si
no cruza
estado new; decide forward, política accept; si
estado established; decide forward, regla 1; si
estado untracked; decide input, regla 3; no
estado untracked; decide input, regla 3; no
estado untracked; decide input, regla 3; no
F
[[ $(resumen solo-ipv4 seis | grep -c 'ninguna regla; si') == 6 ]] || falla 'con una tabla «ip», los seis de IPv6 tenían que pasar'
[[ $(resumen solo-ipv4 seis | grep -c 'política drop; no') == 2 ]] || falla 'con una tabla «ip», los dos de IPv4 no tenían que pasar'
[[ $(resumen nat sin-entrada | grep -c 'ninguna regla; si') == 3 ]] || falla 'sin filtro tenían que pasar los tres'

echo '== traducción'
for lado in dentro fuera; do
    filtro capturas reglas/nat.nft paquetes/manana.txt "$lado" | diff - "capturas/$lado.txt" || falla "capturas/$lado.txt quedó vieja"
done
cat > paquetes/ecos.txt << 'F'
dentro icmp 192.168.30.20 > 198.51.100.7 echo-request id=9
dentro icmp 192.168.30.21 > 198.51.100.7 echo-request id=9
fuera icmp 198.51.100.7 > 203.0.113.5 echo-reply id=1024
fuera icmp 198.51.100.7 > 203.0.113.5 echo-reply id=77
dentro tcp 192.168.30.21:51000 > 198.51.100.7:443 S
fuera icmp 203.0.113.99 > 203.0.113.5 destination-unreachable sobre tcp 203.0.113.5:51000 > 198.51.100.7:443 S
fuera tcp 198.51.100.9:39000 > 203.0.113.5:443 S
fuera icmp 198.51.100.9 > 203.0.113.5 destination-unreachable sobre tcp 203.0.113.5:443 > 198.51.100.9:39000 S.
F
ecos=$(filtro pasar reglas/nat.nft paquetes/ecos.txt)
for frase in 'icmp 198.51.100.7 > 192.168.30.21 echo-reply id=9' 'estado invalid' \
    'icmp 203.0.113.99 > 192.168.30.21 destination-unreachable sobre tcp 192.168.30.21:51000 > 198.51.100.7:443 S' \
    'icmp 198.51.100.9 > 192.168.30.80 destination-unreachable sobre tcp 192.168.30.80:443 > 198.51.100.9:39000 S.'; do
    grep -qF -- "$frase" <<< "$ecos" || falla "faltó «$frase» en: $ecos"
done

echo '== treinta rondas'
for _ in $(seq 30); do
    rm -rf trabajo
    bash preparar.sh > /dev/null
    if bash check.sh ronda > /dev/null; then falla 'aceptó una ronda sin contestar'; fi
    if bash preparar.sh 2> /dev/null; then falla 'pisó una ronda'; fi
    # Resuelve por otro camino, sin usar filtro.py: cada regla de la ronda, escrita a mano.
    python3 -I - << 'P'
import re
texto = open("trabajo/ronda.nft").read()
reglas = [l.strip() for l in texto.splitlines() if re.match(r"\s+(ct|iifname)", l)]
def coincide(regla, lado, proto, a, pa, b, pb, estado):
    m = re.search(r'iifname "(\w+)"', regla)
    if m and m[1] != lado: return False
    m = re.search(r"ct state (\S+)", regla)
    if m and estado not in m[1].split(","): return False
    m = re.search(r"ip6 saddr (\S+)", regla)
    if m and m[1] != a: return False
    m = re.search(r"ip6 daddr (\S+)", regla)
    if m and m[1] != b: return False
    m = re.search(r"(tcp|udp) dport (\{.*?\}|\d+)", regla)
    return not m or (m[1] == proto and str(pb) in re.findall(r"\d+", m[2]))
vistas, sal = set(), []
for linea in open("trabajo/ronda.txt"):
    if linea.startswith("#"): continue
    lado, proto, a, _, b, *resto = linea.split()
    if "sobre" in resto:
        dentro = resto[resto.index("sobre") + 1:]
        estado, par = ("related" if (dentro[0], dentro[1], dentro[3]) in vistas else "invalid"), ((a, 0), (b, 0))
    else:
        partir = lambda t: (t.rsplit(":", 1)[0].strip("[]"), int(t.rsplit(":", 1)[1]))
        par = partir(a), partir(b)
        estado = "established" if (proto, b, a) in vistas else "invalid" if resto[:1] == ["S."] else "new"
    decide = next((n for n, r in enumerate(reglas, 1) if coincide(r, lado, proto, *par[0], *par[1], estado)), 0)
    if estado == "new" and (reglas[decide - 1].endswith("accept") if decide else "policy accept" in texto):
        vistas.add((proto, a, b))
    sal.append(f"{len(sal) + 1} = {decide or 'politica'}\n")
open("trabajo/respuestas.txt", "w").writelines(sal)
P
    bash check.sh ronda > /dev/null || falla "la ronda resuelta no pasa: $(cat trabajo/r*; bash check.sh ronda)"
    sed 's/politica/Política/; s/= \([0-9]\)/= regla \1/' trabajo/respuestas.txt > otra && mv otra trabajo/respuestas.txt
    bash check.sh ronda > /dev/null || falla 'rechazó otra manera de escribir lo mismo'
    sed '$s/=.*/= 8/' trabajo/respuestas.txt > otra && mv otra trabajo/respuestas.txt
    if bash check.sh ronda > /dev/null; then falla 'aceptó una respuesta mala'; fi
done
sed '1s/=.*/= la tercera/' trabajo/respuestas.txt > otra && mv otra trabajo/respuestas.txt
{ bash check.sh ronda || true; } | grep -q 'no se entiende' || falla 'no avisó de una respuesta que no se entiende'

echo '== reglas buenas y malas'
nat=$(sed '/^table inet/,$d' reglas/plantilla.nft)
buenas() { bash check.sh reglas > salida || falla "rechazó reglas válidas ($1): $(cat salida)"; }
malas() {
    if bash check.sh reglas > salida; then falla "aceptó reglas malas: $1"; fi
    [[ -z "${2:-}" ]] || grep -qF -- "$2" salida || falla "$1: faltó «$2» en: $(cat salida)"
}
malas 'la plantilla sin tocar' 'fila 6'
{ echo "$nat"; cat << 'F'; } > base.nft
table inet filtro {
    chain input {
        type filter hook input priority filter; policy drop;
        iifname "lo" accept
        ct state established,related accept
        icmpv6 type { nd-router-solicit, nd-router-advert, nd-neighbor-solicit, nd-neighbor-advert } accept
        iifname "dentro" tcp dport 22 accept
    }
    chain forward {
        type filter hook forward priority filter; policy drop;
        ct state established,related accept
        ct state invalid drop
        iifname "dentro" oifname "fuera" tcp dport 443 accept
        iifname "dentro" oifname "fuera" udp dport 53 accept
        iifname "fuera" ip daddr 192.168.30.80 tcp dport 443 accept
        iifname "fuera" ip6 daddr 2001:db8:30::80 tcp dport 443 accept
    }
}
F
for _ in 1 2 3 4 5; do cp base.nft trabajo/reglas.nft; buenas 'la de referencia'; done
# Otra manera: política accept con un drop al final, y dos tablas separadas.
{ echo "$nat"; cat << 'F'; } > trabajo/reglas.nft
table ip cuatro {
    chain entra { type filter hook input priority filter; policy accept;
        ct state { established, related } accept
        iifname != "dentro" drop
        tcp dport != 22 drop
        meta l4proto udp drop
    }
    chain cruza { type filter hook forward priority filter; policy accept;
        ct state { established, related } accept
        ct state new iifname "dentro" tcp dport { 443 } accept
        ct state new iifname "dentro" udp dport 53 accept
        ct state new ip daddr 192.168.30.80 tcp dport 443 counter accept comment "el catálogo"
        drop
    }
}
table ip6 seis {
    chain entra { type filter hook input priority filter; policy drop
        meta l4proto icmpv6 accept; ct state established accept
        iifname "dentro" tcp dport 22 accept
    }
    chain cruza { type filter hook forward priority filter; policy drop
        ct state established,related accept
        iifname "dentro" tcp dport 443 accept
        iifname "dentro" udp dport 53 accept
        ip6 daddr 2001:db8:30::80/128 tcp dport 443 accept
    }
}
F
buenas 'dos tablas'
cambio() { sed "$1" base.nft > trabajo/reglas.nft; cmp -s base.nft trabajo/reglas.nft && falla "el cambio no cambió nada: $1"; malas "$1" "${2:-}"; }
cambio 's/^table inet/table ip/; /ip6/d; /icmpv6/d' 'fila 6, IPv6: desde afuera, SSH al router'
cambio '/icmpv6 type/d' 'fila 4: un equipo de adentro busca'
cambio 's/established,related accept/established accept/' 'fila 5, IPv6'
cambio 's/^\( *\)ct state invalid drop/\1meta l4proto ipv6-icmp drop/; s/^\( *\)ct state established,related accept/\1ct state established accept/' 'fila 5, IPv6'
cambio 's/ip6 daddr 2001:db8:30::80 //' 'TCP 443 de otro equipo'
cambio 's/ip daddr 192.168.30.80 //' 'directo a un equipo de adentro'
cambio 's/ct state invalid drop/tcp sport 443 accept/' 'sale del puerto 443'
cambio 's/ct state invalid drop/udp sport 53 accept/' 'sale del puerto 53'
cambio 's/iifname "dentro" tcp dport 22/tcp dport 22/' 'SSH al router'
cambio 's/iifname "dentro" oifname "fuera" tcp dport 443 accept/iifname "dentro" accept/' 'TCP 25'
cambio '/dnat to/d' 'fila 2, IPv4'
# Reglas que sobran o que quedaron anchas. Cada una tiene que caer en el caso que la nombra.
en_input() { cambio "s|iifname \"dentro\" tcp dport 22 accept|&; $1|" "$2"; }
en_forward() { cambio "s|ct state invalid drop|&; $1|" "$2"; }
cambio 's/ip daddr 192.168.30.80 tcp dport 443 accept/ip daddr 192.168.30.80 accept/' 'IPv4: desde el cable de afuera, otro puerto del catálogo'
cambio 's/ip6 daddr 2001:db8:30::80 tcp dport 443 accept/ip6 daddr 2001:db8:30::80 accept/' 'IPv6: desde afuera, SSH al catálogo'
en_input 'meta l4proto udp accept' 'IPv4: desde afuera, UDP al router'
en_input 'meta l4proto udp accept' 'IPv6: desde afuera, UDP al router'
en_input 'iifname "dentro" ip6 saddr 2001:db8:30::/64 accept' 'IPv6: desde adentro, TCP 8080 del router'
en_forward 'iifname "dentro" ip6 saddr 2001:db8:30::/64 meta l4proto udp accept' 'IPv6: desde adentro, UDP 123 afuera'
en_forward 'iifname "dentro" tcp dport 53 accept' 'IPv4: desde adentro, TCP 53 afuera'
en_forward 'iifname "dentro" ip6 saddr 2001:db8:30::/64 tcp dport 53 accept' 'IPv6: desde adentro, TCP 53 afuera'
en_forward 'ip6 daddr 2001:db8:30::80 udp dport 443 accept' 'IPv6: desde afuera, UDP 443 del catálogo'
en_forward 'ip daddr 192.168.30.80 udp dport 443 accept' 'IPv4: desde el cable de afuera, UDP 443 del catálogo'
en_forward 'ip daddr 192.168.30.80 tcp dport 22 accept' 'IPv4: desde el cable de afuera, SSH al catálogo'
cambio 's/ct state invalid drop/icmpv6 type packet-too-big accept/' 'fila 5, IPv6: un aviso de tamaño sobre una conexión que nadie abrió'
cambio 's/^\( *\)icmpv6 type .*/\1meta l4proto ipv6-icmp accept/; s/ct state invalid drop/meta l4proto ipv6-icmp accept/' 'fila 5, IPv6: un aviso de tamaño sobre una conexión que nadie abrió'
cambio 's/nd-router-advert, //' 'fila 4: el router del proveedor manda un anuncio'
# Más estrictas o con el ping permitido: también cumplen la tabla.
sed 's/iifname "dentro" oifname/ct state new iifname "dentro" oifname/; s/icmpv6 type {/ip6 saddr fe80::\/10 icmpv6 type {/; s/iifname "lo" accept/&; icmp type echo-request accept; icmpv6 type echo-request accept/' base.nft > trabajo/reglas.nft
buenas 'más estrictas y con ping'
no_entiende() {
    sed "s|ct state invalid drop|&; $1|" base.nft > trabajo/reglas.nft
    if bash check.sh reglas > salida 2>&1; then falla "aceptó «$1»"; fi
    grep -q "línea.*$2" salida || falla "«$1»: $(cat salida)"
}
no_entiende 'icmp type packet-too-big accept' 'packet-too-big'
no_entiende 'ip daddr 192.168.30.80 ip6 daddr 2001:db8:30::80 accept' 'a la vez'
no_entiende 'tcp dport 443 udp dport 443 accept' 'a la vez'
echo 'table inet filtro { chain forward { tcp dport 443 accept } }' > trabajo/reglas.nft
if bash check.sh reglas > salida 2>&1; then falla 'aceptó una cadena sin hook'; fi
grep -q 'no ve ningún paquete' salida || falla "sin hook: $(cat salida)"
sed 's/tcp dport 22 accept/tcp flags syn accept/' base.nft > trabajo/reglas.nft
if bash check.sh reglas > salida 2>&1; then falla 'aceptó algo que no entiende'; fi
grep -q 'línea' salida || falla "sin número de línea: $(cat salida)"

echo '== la radio, arreglada'
arreglo() { sed "$1" reglas/radio.nft > reglas/radio-2.nft; resumen radio-2 radio | awk '{print $NF}' | tr '\n' ' '; }
vecinos='s/meta l4proto ipv6-icmp drop/icmpv6 type { nd-router-solicit, nd-router-advert, nd-neighbor-solicit, nd-neighbor-advert } accept/'
bien='si si no no no cruza si si si si si '
[[ $(arreglo "$vecinos; /ip daddr 192.168.40.0/a\\
        iifname \"fuera\" ip6 daddr 2001:db8:40::/64 drop
") == "$bien" ]] || falla 'el arreglo con una regla más no da lo esperado'
[[ $(arreglo "$vecinos; /hook forward/s/policy accept/policy drop/; /ip daddr 192.168.40.0/a\\
        iifname \"dentro\" accept
") == "$bien" ]] || falla 'el arreglo con política drop no da lo esperado'
[[ $(arreglo '/ipv6-icmp drop/d') == 'si si no no si cruza si si no no no ' ]] || falla 'borrar la regla 3 no alcanzaba'

echo '== laboratorio.sh, sin correrlo de verdad'
bash -n laboratorio.sh
mkdir falso
cat > falso/ip << 'F'
#!/usr/bin/env bash
echo "$*" >> "$REGISTRO"
if [[ "$*" == 'netns list' ]]; then cat "$NETNS"; fi
if [[ -n "${FALLAR:-}" && "$*" == *"$FALLAR"* ]]; then exit 1; fi
if [[ "$1 $2" == 'netns add' ]]; then echo "$3" >> "$NETNS"; fi
if [[ "$1 $2" == 'netns del' ]]; then grep -vxF "$3" "$NETNS" > "$NETNS.n"; mv "$NETNS.n" "$NETNS"; fi
exit 0
F
printf '#!/bin/sh\necho 0\n' > falso/id
printf '#!/bin/sh\necho Linux\n' > falso/uname
chmod +x falso/*
export REGISTRO=$tmp/registro NETNS=$tmp/netns
echo otra-red > "$NETNS"
con_falso() { PATH="$tmp/falso:$PATH" bash laboratorio.sh "$@" > /dev/null; }
con_falso armar; con_falso armar; con_falso cargar base.nft; con_falso ver
[[ $(wc -l < "$NETNS") -eq 4 ]] || falla 'armar dos veces no deja tres equipos y el ajeno'
: > "$REGISTRO.antes"; cp "$REGISTRO" "$REGISTRO.antes"
if FALLAR='nft -c' con_falso cargar base.nft; then falla 'cargó reglas con un error'; fi
if tail -n +"$(($(wc -l < "$REGISTRO.antes") + 1))" "$REGISTRO" | grep -q flush; then falla 'vació las reglas antes de revisar las nuevas'; fi
if con_falso cargar no-existe.nft 2> /dev/null; then falla 'cargó un archivo que no existe'; fi
con_falso borrar; con_falso borrar
[[ $(cat "$NETNS") == otra-red ]] || falla 'borrar tocó algo ajeno'
ajenas=$(grep -vxF 'netns list' "$REGISTRO" | grep -vE '^(-n|netns (add|del|exec)) rd14-(adentro|r1|afuera)( |$)' || true)
[[ -z "$ajenas" ]] || falla "hay una orden de ip fuera de los tres namespaces: $ajenas"
if FALLAR='addr add' con_falso armar 2> /dev/null; then falla 'armar no avisa si se corta'; fi
[[ $(cat "$NETNS") == otra-red ]] || falla 'armar cortado a medias dejó restos'
echo 'Todo bien.'
