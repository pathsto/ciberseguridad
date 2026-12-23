#!/usr/bin/env bash
# Prueba el programa y los dos comprobadores. No abre conexiones ni usa sudo.
# De laboratorio.sh solo mira qué órdenes daría, con un «ip» de mentira:
# eso no reemplaza correrlo en una máquina virtual.
set -euo pipefail
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R "$lab"/ejemplo "$lab"/casos "$lab"/informe "$lab"/plantillas "$lab"/red.txt "$lab"/*.py "$lab"/*.sh "$tmp"
cd "$tmp"

falla() { echo "FALLA: $*" >&2; exit 1; }
red() { python3 -I red.py "$@"; }
rechaza() { # texto que tiene que aparecer, y la orden que tiene que fallar
    local texto=$1; shift
    if "$@" > salida 2>&1; then falla "tenía que fallar: $* (buscaba «${texto}»)"; fi
    grep -qF -- "$texto" salida || falla "$*: faltó «${texto}» en: $(cat salida)"
}

echo '== la carpintería de las lecturas'
red revisar ejemplo/red.txt ejemplo/tabla.txt ejemplo/reglas.nft > salida || falla "$(cat salida)"
[[ $(red filas ejemplo/red.txt ejemplo/tabla.txt) == '10 filas: 15 pruebas que tienen que pasar y 6 que tienen que fallar' ]] || falla 'cambió la cuenta de filas'

echo '== los cuatro casos de la parte 4'
ve() { # caso, con|sin, destino, puerto, familia
    local reglas=-; if [[ $2 == con ]]; then reglas=casos/$1/reglas.nft; fi
    red probar "casos/$1/red.txt" "$reglas" visita "$3" tcp "$4" "$5" | sed 's/^visita ve: //'
}
caso() { # caso, familia, y lo que se ve: 9000 con, 9000 sin, 8080 con, 8080 sin
    local dio="$(ve "$1" con copias 9000 "$2")|$(ve "$1" sin copias 9000 "$2")|$(ve "$1" con cartelera 8080 "$2")|$(ve "$1" sin cartelera 8080 "$2")"
    [[ $dio == "$3" ]] || falla "caso $1: dio $dio"
}
caso a ipv4 'sin respuesta|contesta|contesta|contesta'
caso b ipv4 'sin respuesta|sin respuesta|contesta|contesta'
caso c ipv6 'sin respuesta|sin respuesta|sin respuesta|sin respuesta'
caso d ipv4 'rechazada|rechazada|contesta|contesta'
sale() { red mirar "casos/$1/red.txt" "casos/$1/reglas.nft" visita copias tcp 9000 "$2" | tail -1 | sed 's/.*: //'; }
[[ $(sale a ipv4) == nada && $(sale b ipv4) == 'el pedido' && $(sale c ipv6) == nada && $(sale d ipv4) == 'el pedido, un aviso de rechazo' ]] || falla 'cambió lo que se ve por donde sale'
# Con la red reparada: B y D estaban abiertos; C queda cerrado por la regla.
sed 's/ sin-router-ipv4//' casos/b/red.txt > casos/b/red-2 && mv casos/b/red-2 casos/b/red.txt
sed '/^router no-reenvia/d' casos/c/red.txt > casos/c/red-2 && mv casos/c/red-2 casos/c/red.txt
echo 'escucha copias tcp *:9000' >> casos/d/red.txt
caso b ipv4 'contesta|contesta|contesta|contesta'
caso c ipv6 'sin respuesta|contesta|contesta|contesta'
caso d ipv4 'contesta|contesta|contesta|contesta'
red decide casos/c/red.txt casos/c/reglas.nft visita copias tcp 9000 ipv6 | grep -q 'forward, política drop' || falla 'C no lo decide la política'

echo '== el planetario de la parte 5'
p() { red probar informe/red.txt "$1" "$2" "$3" tcp "$4" "$5" | sed 's/.* ve: //'; }
i=informe/reglas.nft
[[ "$(p $i tablet cupula 7000 ipv4)|$(p $i oficina cupula 7000 ipv4)|$(p $i tablet entradas 8443 ipv4)|$(p $i tablet entradas 8443 ipv6)" == 'sin respuesta|contesta|contesta|contesta' ]] || falla 'cambió el informe, IPv4'
[[ "$(p $i tablet cupula 7000 ipv6)|$(p $i oficina cupula 7000 ipv6)|$(p $i oficina router 22 ipv4)|$(p $i tablet router 22 ipv4)" == 'sin respuesta|sin respuesta|contesta|contesta' ]] || falla 'cambió el informe, IPv6 y router'
rechaza 'fila 8, IPv6' red revisar informe/red.txt informe/tabla.txt informe/reglas.nft
[[ $(sed 's/ sin-router-ipv6//' informe/red.txt > r2; red probar r2 $i tablet cupula tcp 7000 ipv6) == 'tablet ve: contesta' ]] || falla 'al dar un router a cupula se tenía que abrir'
sed 's/^\( *\)tcp dport 22/\1iifname "trabajo" tcp dport 22/; s/^\( *\)ip6 daddr 2001:db8:73:20::70/\1iifname "trabajo" ip6 daddr 2001:db8:73:20::70/' $i > arreglado.nft
red revisar informe/red.txt informe/tabla.txt arreglado.nft > salida || falla "el arreglo del informe: $(cat salida)"
sed '/10.73.20.70 drop/d' arreglado.nft > arreglado-2.nft
red revisar informe/red.txt informe/tabla.txt arreglado-2.nft > salida || falla 'la regla 2 de forward tenía que sobrar'

echo '== la tabla de quien estudia'
bash preparar.sh > /dev/null
if bash preparar.sh 2> /dev/null; then falla 'pisó trabajo/'; fi
rechaza 'está vacía' bash check.sh tabla
cat > tabla-1 << 'F'
1 | trabajo | socios | tcp | 8443 | ipv4 ipv6 | sí | las fichas se usan todo el día
2 | trabajo | cartelera | tcp | 8080 | ipv4 ipv6 | sí | actividades
3 | invitados | cartelera | tcp | 8080 | ipv4 ipv6 | sí | actividades
4 | trabajo | nombres | udp tcp | 53 | ipv4 ipv6 | sí | nombres
5 | invitados | nombres | udp tcp | 53 | ipv4 ipv6 | sí | nombres
6 | tesoreria | copias | tcp | 9000 | ipv4 ipv6 | sí | revisa las copias
7 | trabajo | router | tcp | 22 | ipv4 ipv6 | sí | se administra desde ahí
8 | trabajo | router | vecinos | - | ipv6 | sí | IPv6
9 | servicios | router | vecinos | - | ipv6 | sí | IPv6
10 | invitados | router | vecinos | - | ipv6 | sí | IPv6
11 | invitados | copias | tcp | 9000 | ipv4 ipv6 | no | copias
12 | invitados | socios | tcp | 8443 | ipv4 ipv6 | no | datos personales
13 | secretaria | copias | tcp | 9000 | ipv4 ipv6 | no | solo tesorería
14 | cartelera | secretaria | tcp | 22 | ipv4 ipv6 | no | nadie dijo para qué
15 | invitados | router | tcp | 22 | ipv4 ipv6 | no | no administra
F
tabla() { cp "$1" trabajo/tabla.txt; bash check.sh tabla > salida || falla "rechazó una tabla válida ($1): $(cat salida)"; }
tabla tabla-1
# Otra manera de decir lo mismo: equipo por equipo no alcanza, familia por familia sí. Y con ping.
awk '/^1 / {sub(/ipv4 ipv6/, "ipv4"); print; sub(/^1 /, "21 "); sub(/ipv4/, "ipv6"); print; next}
     /^4 / {sub(/udp tcp/, "udp"); print; sub(/^4 /, "24 "); sub(/udp/, "tcp"); print; next} 1' tabla-1 > tabla-2
echo '30 | trabajo | servicios | ping | - | ipv4 ipv6 | sí | diagnóstico' >> tabla-2
tabla tabla-2
mala() { sed "$1" tabla-1 > trabajo/tabla.txt; cmp -s tabla-1 trabajo/tabla.txt && falla "no cambió nada: $1"; rechaza "$2" bash check.sh tabla; }
mala '/^2 /d' 'nota 2: hay algo'
mala '/^4 /s/udp tcp/udp/' 'nota 3: hay algo'
mala '/^6 /s/ipv4 ipv6/ipv4/' 'nota 5: hay algo'
mala '/^9 /d' 'nota 7: hay algo'
mala '/^6 /s/tesoreria/trabajo/; /^13 /d' 'fila 6: permite algo'
mala '/^6 /s/tesoreria/trabajo/' 'filas 6 y 13: dicen lo contrario'
mala '/^3 /s/cartelera/servicios/' 'fila 3: permite algo'
mala '/^1[1-4] /d' 'van cuatro pedidos distintos o más'
# La nota 8 se niega, y eso también va en la tabla, por las dos familias.
mala '/^14 /d' 'nota 8: es un pedido que no se concede'
mala '/^14 /s/ipv4 ipv6/ipv4/' 'nota 8: es un pedido que no se concede'
mala '/^14 /s/| no |/| sí |/' 'nota 8: es un pedido que no se concede'
# Repetir un pedido, o elegir puertos donde nadie escucha, no suma filas del «no».
mala 's/^\(1[1235]\) .*/\1 | invitados | router | udp | 9 | ipv4 ipv6 | no | relleno/' 'a un puerto donde algo escucha'
mala 's/^\(1[1235]\) .*/\1 | invitados | router | tcp | 22 | ipv4 ipv6 | no | repetida/' 'van cuatro pedidos distintos o más'
sed '/^14 /s/cartelera | secretaria/servicios | trabajo/' tabla-1 > tabla-3
tabla tabla-3
mala '/^14 /s/secretaria/copias/' 'no cruza el router'
mala '/^1 /s/| las fichas.*/|/' 'fila 1: falta el porqué'
mala '/^1 /s/8443/todos/' 'línea 1'
mala '/^2 /s/^2 /1 /' 'línea 2'

echo '== reglas buenas y malas'
cat > base.nft << 'F'
table inet filtro {
    chain input {
        type filter hook input priority filter; policy drop;
        ct state established,related accept
        icmpv6 type { nd-neighbor-solicit, nd-neighbor-advert } accept
        iifname "trabajo" tcp dport 22 accept
    }
    chain forward {
        type filter hook forward priority filter; policy drop;
        ct state established,related accept
        iifname "trabajo" ip daddr 10.62.20.10 tcp dport 8443 accept
        iifname "trabajo" ip6 daddr 2001:db8:62:20::10 tcp dport 8443 accept
        iifname { "trabajo", "invitados" } ip daddr 10.62.20.20 tcp dport 8080 accept
        iifname { "trabajo", "invitados" } ip6 daddr 2001:db8:62:20::20 tcp dport 8080 accept
        iifname { "trabajo", "invitados" } ip daddr 10.62.20.53 udp dport 53 accept
        iifname { "trabajo", "invitados" } ip daddr 10.62.20.53 tcp dport 53 accept
        iifname { "trabajo", "invitados" } ip6 daddr 2001:db8:62:20::53 udp dport 53 accept
        iifname { "trabajo", "invitados" } ip6 daddr 2001:db8:62:20::53 tcp dport 53 accept
        iifname "trabajo" ip saddr 10.62.10.21 ip daddr 10.62.20.40 tcp dport 9000 accept
        iifname "trabajo" ip6 saddr 2001:db8:62:10::21 ip6 daddr 2001:db8:62:20::40 tcp dport 9000 accept
    }
}
F
buenas() { bash check.sh reglas > salida || falla "rechazó reglas válidas ($1): $(cat salida)"; }
cp plantillas/tabla.txt trabajo/tabla.txt
cp base.nft trabajo/reglas.nft
rechaza 'está vacía' bash check.sh reglas
cp tabla-1 trabajo/tabla.txt
buenas 'la de referencia'
cp plantillas/reglas.nft trabajo/reglas.nft
rechaza 'y pasa' bash check.sh reglas
# Otra manera: dos tablas, política accept con un drop al final, reject y puertos de origen en un rango.
cat > trabajo/reglas.nft << 'F'
table ip cuatro {
    chain entra { type filter hook input priority filter; policy accept;
        ct state { established, related } accept
        iifname "trabajo" tcp dport 22 counter accept comment "fila 7"
        reject
    }
    chain cruza { type filter hook forward priority 0; policy accept;
        ct state invalid drop
        ct state established,related accept
        iifname "servicios" drop
        ip daddr 10.62.20.20 tcp dport 8080 tcp sport 1024-65535 accept
        ip daddr 10.62.20.53 meta l4proto { tcp, udp } th dport 53 accept
        iifname "invitados" drop
        ip daddr 10.62.20.10 tcp dport 8443 accept
        ip saddr 10.62.10.21/32 ip daddr 10.62.20.40 tcp dport 9000 accept
        reject
    }
}
table ip6 seis {
    chain entra { type filter hook input priority filter; policy drop;
        icmpv6 type { nd-neighbor-solicit, nd-neighbor-advert, nd-router-solicit } accept
        ct state established accept; iifname "trabajo" tcp dport 22 accept
    }
    chain cruza { type filter hook forward priority filter; policy drop;
        ct state established,related accept
        iifname != "servicios" ip6 daddr 2001:db8:62:20::20 tcp dport 8080 accept
        iifname != "servicios" ip6 daddr 2001:db8:62:20::53 udp dport 53 accept
        iifname != "servicios" ip6 daddr 2001:db8:62:20::53 tcp dport 53 accept
        iifname "trabajo" ip6 daddr 2001:db8:62:20::10 tcp dport 8443 accept
        iifname "trabajo" ip6 saddr 2001:db8:62:10::21 ip6 daddr 2001:db8:62:20::40 tcp dport 9000 accept
    }
}
F
buenas 'dos tablas'
cambio() { sed "$1" base.nft > trabajo/reglas.nft; cmp -s base.nft trabajo/reglas.nft && falla "el cambio no cambió nada: $1"; rechaza "$2" bash check.sh reglas; }
cambio 's/^table inet/table ip/; /ip6/d; /icmpv6/d' 'fila 11, IPv6: no tiene que pasar y pasa'
cambio '/icmpv6 type/d' 'fila 1, IPv6: tiene que pasar y no pasa'
cambio 's/established,related accept/established accept/' 'fila 1, IPv4: tiene que pasar y no pasa'
cambio 's/icmpv6 type {[^}]*}/meta l4proto icmpv6/' 'a router, ping'
cambio 's/nd-neighbor-advert }/nd-neighbor-advert, echo-request }/' 'IPv6: de invitados a router, ping'
cambio 's/^\( *\)iifname "trabajo" tcp dport 22 accept/&\n\1meta l4proto udp accept/;' 'a router, udp'
cambio 's/udp dport 53 accept/meta l4proto udp accept/' 'a nombres, udp'
cambio 's/iifname "trabajo" ip saddr 10.62.10.21/ip saddr 10.62.10.21/' 'con una dirección de trabajo'
cambio 's/iifname "trabajo" ip daddr 10.62.20.10 tcp dport 8443/iifname "trabajo" oifname "servicios" tcp dport 8443/' 'otra dirección de servicios'
cambio 's/tcp dport 9000/tcp dport 9000-9001/' 'a copias, tcp'
cambio 's/tcp dport 22 accept/tcp dport 22 accept; tcp sport 443 accept/' 'a router, tcp'
cambio '/hook forward/s/policy drop/policy accept/' 'fila 11, IPv4: no tiene que pasar y pasa'
# Una link-local también llega al router: ni abre el SSH ni reemplaza a la regla de vecinos.
cambio 's/^\( *\)iifname "trabajo" tcp dport 22 accept/&\n\1ip6 saddr fe80::\/10 accept/' 'fila 15, IPv6: no tiene que pasar y pasa'
cambio 's/^\( *\)iifname "trabajo" tcp dport 22 accept/&\n\1ip6 daddr fe80::\/10 accept/' 'fila 15, IPv6: no tiene que pasar y pasa'
cambio 's/^\( *\)iifname "trabajo" tcp dport 22 accept/&\n\1ip6 saddr fe80::\/10 tcp dport 8080 accept/' 'con una dirección link-local, a router, tcp 8080'
cambio 's/^\( *\)iifname "trabajo" tcp dport 22 accept/&\n\1ip6 daddr fe80::\/10 tcp dport 8080 accept/' 'a router, por su dirección link-local, tcp 8080'
cambio 's/icmpv6 type {[^}]*} accept/ip6 saddr fe80::\/10 accept/' 'fila 15, IPv6: no tiene que pasar y pasa'
cambio 's/icmpv6 type {[^}]*} accept/ip6 saddr fe80::\/10 accept/' 'fila 8, IPv6: tiene que pasar y no pasa'
cambio 's/icmpv6 type {/ip6 saddr fe80::\/10 &/' 'fila 8, IPv6: tiene que pasar y no pasa'
cambio 's/icmpv6 type {/ip6 daddr fe80::\/10 &/' 'fila 8, IPv6: tiene que pasar y no pasa'
cambio 's/icmpv6 type {/ip6 saddr 2001:db8:62::\/48 &/' 'fila 8, IPv6: tiene que pasar y no pasa'
cambio 's/icmpv6 type { nd-neighbor-solicit, /icmpv6 type { /' 'fila 8, IPv6: tiene que pasar y no pasa'
sed 's/icmpv6 type {/ip6 saddr { fe80::\/10, 2001:db8:62::\/48 } &/' base.nft > trabajo/reglas.nft
buenas 'vecinos limitados a las direcciones que usan'
# Las dos copias del punto 5 de la parte 3: qué filas fallan y qué aparece de más.
sed '/hook forward/,$s/established,related/established/' base.nft > trabajo/reglas.nft
if bash check.sh reglas > salida; then falla 'aceptó reglas sin related'; fi
{ for n in 1 2 3 4 5 6; do for v in 4 6; do echo "fila $n, IPv$v: tiene que pasar y no pasa"; done; done; echo 'Las reglas no cumplen la tabla.'; } | cmp - salida || falla "sin related: $(cat salida)"
sed 's/ip daddr 10.62.20.10 tcp dport 8443/tcp dport 8443/' base.nft > trabajo/reglas.nft
if bash check.sh reglas > salida; then falla 'aceptó una regla sin destino'; fi
if grep -q '^fila' salida; then falla "sin destino no tenía que fallar ninguna fila: $(cat salida)"; fi
if grep '^de más' salida | grep -v 'tcp 8443$'; then falla "sin destino: $(cat salida)"; fi
for a in cartelera copias nombres visita; do grep -q "IPv4: de trabajo a $a, tcp 8443" salida || falla "sin destino, falta $a: $(cat salida)"; done
grep -q 'IPv6: de trabajo a' salida || falla "sin destino, falta IPv6: $(cat salida)"
grep -q 'una fila lo permita: 4$' salida || falla "sin destino no son doce renglones: $(cat salida)"
# Con ping permitido en la tabla para una red, aceptar todo ICMPv6 sigue siendo de más.
{ cat tabla-1; for r in trabajo servicios invitados; do echo "4${#r} | $r | router | ping | - | ipv6 | sí | diagnóstico"; done; } | sed 's/^49 | invitados/50 | invitados/' > trabajo/tabla.txt
sed 's/icmpv6 type {[^}]*}/meta l4proto icmpv6/' base.nft > trabajo/reglas.nft
rechaza 'otro mensaje de ICMP' bash check.sh reglas
sed 's/nd-neighbor-advert }/nd-neighbor-advert, echo-request }/' base.nft > trabajo/reglas.nft
buenas 'con ping al router'
cp tabla-1 trabajo/tabla.txt
# Un accept decide en su cadena; otra cadena del mismo lugar puede descartar después.
{ cat base.nft; echo 'table inet otra { chain c { type filter hook forward priority 10; policy accept; tcp dport 8080 drop; } }'; } > trabajo/reglas.nft
rechaza 'fila 2, IPv4: tiene que pasar y no pasa' bash check.sh reglas
echo 'table inet filtro { chain forward { tcp dport 443 accept } }' > trabajo/reglas.nft
rechaza 'no ve ningún paquete' bash check.sh reglas
sed 's/tcp dport 22 accept/tcp flags syn accept/' base.nft > trabajo/reglas.nft
rechaza 'línea 6' bash check.sh reglas
sed 's/dport 8443 accept/dport 8443/' base.nft > trabajo/reglas.nft
rechaza 'línea 11: la regla termina sin una orden' bash check.sh reglas

echo '== sacar una condición cualquiera, y el resultado por otro camino'
python3 -I - << 'P'
import importlib.util, ipaddress, os, pathlib, random, re
spec = importlib.util.spec_from_file_location("red", "red.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
r = m.leer_red("red.txt")
filas, problemas = m.leer_tabla("tabla-1", r)
assert not problemas
base = pathlib.Path("base.nft").read_text().splitlines()
patron = r'(iifname (?:\{[^}]*\}|\S+)|ip6? [sd]addr \S+|(?:tcp|udp) dport \d+|icmpv6 type \{[^}]*\}|ct state \S+)'
def rechaza(lineas, nombre):
    archivo = pathlib.Path(nombre)
    archivo.write_text("\n".join(lineas))
    return any(m.revisar(r, filas, m.leer_reglas(archivo)))
mutantes = []
for n, linea in enumerate(base):
    # El established de input no cumple ninguna fila: es para lo que pide el propio router.
    if not linea.strip().endswith("accept") or (n < 7 and "ct state" in linea):
        continue
    for cond in re.findall(patron, linea):
        if cond.startswith("iifname {"):
            continue    # da lo mismo sin ella: de servicios a servicios no se cruza el router
        otra = linea.replace(cond, "meta l4proto " + cond[:3] if "dport" in cond else "", 1)
        mutantes.append((base[:n] + [otra] + base[n + 1:], f"sin {cond!r}: {linea}"))
    mutantes.append((base[:n] + base[n + 1:], f"sin la regla: {linea}"))
# Cada mutante es independiente: se reparten entre cuatro procesos.
hijos = []
for k in range(4):
    pid = os.fork()
    if pid == 0:
        aceptados = [que for i, (lineas, que) in enumerate(mutantes) if i % 4 == k and not rechaza(lineas, f"mutante-{k}.nft")]
        print("".join(f"aceptó {q}\n" for q in aceptados), end="", flush=True)
        os._exit(1 if aceptados else 0)
    hijos.append(pid)
estados = [os.waitpid(pid, 0)[1] for pid in hijos]
assert not any(estados), "el comprobador aceptó reglas incompletas o que abren de más"
print(len(mutantes), "cambios de a uno, todos rechazados")

# Lo permitido, escrito a mano y sin usar la tabla ni las reglas.
def permitido(entra, o, d, proto, puerto):
    if r.es_router(d):
        return entra == "trabajo" and (proto, puerto) == ("tcp", 22)
    if r.red_de(d) != "servicios" or entra == "servicios":
        return False
    chica = ipaddress.ip_network(str(d) + ("/24" if d.version == 4 else "/64"), strict=False)
    host = int(d) - int(chica[0])
    dos = {(0x20 if d.version == 6 else 20, "tcp", 8080), (0x53 if d.version == 6 else 53, "tcp", 53), (0x53 if d.version == 6 else 53, "udp", 53)}
    solo = {(0x10 if d.version == 6 else 10, "tcp", 8443)}
    if (host, proto, puerto) in dos:
        return True
    return entra == "trabajo" and ((host, proto, puerto) in solo or (
        str(o) in ("10.62.10.21", "2001:db8:62:10::21") and (host, proto, puerto) == (0x40 if d.version == 6 else 40, "tcp", 9000)))
azar, reglas, pasan = random.Random(), m.leer_reglas("base.nft"), 0
ips = {v: [e.ip[v] for e in r.equipos.values()] + [i[v].ip for i in r.interfaces.values()] for v in (4, 6)}
for _ in range(40000):
    v, entra = azar.choice((4, 6)), azar.choice(list(r.interfaces))
    o, d = azar.choice(ips[v]), azar.choice(ips[v])
    sale = None if r.es_router(d) else r.red_de(d)
    if r.es_router(o) or sale == entra:
        continue
    proto, puerto = azar.choice(("tcp", "udp")), azar.choice((22, 53, 8080, 8443, 9000, azar.randint(1, 65535)))
    da = m.pasa(reglas, m.Paquete(entra, sale, proto, o, d, azar.randint(1, 65535), puerto, "", "new"))
    assert da == permitido(entra, o, d, proto, puerto), (entra, o, d, proto, puerto, da)
    pasan += da
assert pasan > 500
P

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
con_falso armar; con_falso armar; con_falso cargar base.nft; con_falso sin-reglas; con_falso ver
[[ $(wc -l < "$NETNS") -eq 5 ]] || falla 'armar dos veces no deja cuatro equipos y el ajeno'
# Las direcciones que pone son las de red.txt.
while read -r que nombre resto; do
    if [[ $que != equipo ]]; then continue; fi
    read -r red4 v4 v6 _ <<< "$resto"
    grep -qxF -- "-n rd15-$red4 addr add $v4/24 dev eth0" "$REGISTRO" || falla "falta $v4 ($nombre)"
    grep -qxF -- "-n rd15-$red4 addr add $v6/64 dev eth0 nodad" "$REGISTRO" || falla "falta $v6 ($nombre)"
done < red.txt
antes=$(wc -l < "$REGISTRO")
if FALLAR='nft -c' con_falso cargar base.nft; then falla 'cargó reglas con un error'; fi
if tail -n +"$((antes + 1))" "$REGISTRO" | grep -q flush; then falla 'vació las reglas antes de revisar las nuevas'; fi
if con_falso cargar no-existe.nft 2> /dev/null; then falla 'cargó un archivo que no existe'; fi
con_falso borrar; con_falso borrar
if con_falso sin-reglas 2> /dev/null; then falla 'vació reglas sin que esté armado'; fi
[[ $(cat "$NETNS") == otra-red ]] || falla 'borrar tocó algo ajeno'
ajenas=$(grep -vxF 'netns list' "$REGISTRO" | grep -vE '^(-n|netns (add|del|exec)) rd15-(trabajo|servicios|invitados|r1)( |$)' || true)
[[ -z "$ajenas" ]] || falla "hay una orden de ip fuera de los cuatro namespaces: $ajenas"
if FALLAR='addr add' con_falso armar 2> /dev/null; then falla 'armar no avisa si se corta'; fi
[[ $(cat "$NETNS") == otra-red ]] || falla 'armar cortado a medias dejó restos'
echo 'Todo bien.'
