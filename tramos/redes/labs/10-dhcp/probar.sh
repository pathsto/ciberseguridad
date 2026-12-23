#!/usr/bin/env bash
# Prueba el programa, las rondas y la reparación. No crea interfaces ni usa sudo.
# De laboratorio.sh solo mira qué órdenes daría, con programas de mentira:
# eso no reemplaza correrlo en una máquina virtual.
set -euo pipefail
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R "$lab"/redes "$lab"/clase "$lab"/*.py "$lab"/*.sh "$tmp"
cd "$tmp"

falla() { echo "FALLA: $*" >&2; exit 1; }
dhcp() { python3 -I dhcp.py "$@"; }
tiene() { grep -qF -- "$2" <<< "$1" || falla "faltó «$2» en: $1"; }

echo '== los mensajes de la clase, leídos por otro camino'
mkdir otra
dhcp guardar redes/variante-a.txt recepcion otra
cmp otra/mensajes.txt clase/mensajes.txt
cmp otra/mensajes.pcap clase/mensajes.pcap
cat > lector.py << 'P'
# Lee los bytes sin usar dhcp.py.
import struct


def tramas(ruta):
    juntos = []
    for linea in open(ruta, encoding="utf-8"):
        if linea.startswith("Mensaje"):
            juntos.append("")
        elif "0x" in linea[:3]:
            juntos[-1] += "".join(linea.split()[1:])
    return [bytes.fromhex(t) for t in juntos]


def opciones(trama):
    i, salida = 14 + 20 + 8 + 236 + 4, []
    while trama[i] != 255:
        salida.append((trama[i], trama[i + 2:i + 2 + trama[i + 1]]))
        i += 2 + trama[i + 1]
    return salida


def con_puntos(datos):
    return ".".join(map(str, datos))


def cuenta(datos):
    total = sum(struct.unpack(f"!{len(datos) // 2}H", datos))
    while total > 0xFFFF:
        total = (total & 0xFFFF) + (total >> 16)
    return total
P
cat > mirar.py << 'P'
import struct
import sys
sys.path.insert(0, ".")
from lector import con_puntos, cuenta, opciones, tramas
todas = tramas("clase/mensajes.txt")
assert len(todas) == 4 and all(len(t) == 342 for t in todas)
for trama, tipo, de, para in zip(todas, (1, 2, 3, 5), ("0.0.0.0", "10.40.0.2") * 2, ("255.255.255.255", "10.40.0.114") * 2):
    assert dict(opciones(trama))[53] == bytes([tipo])
    assert (con_puntos(trama[26:30]), con_puntos(trama[30:34])) == (de, para)
    assert trama[:6] == (b"\xff" * 6 if tipo in (1, 3) else bytes.fromhex("00005e005321"))
    assert cuenta(trama[14:34]) == 0xFFFF
    assert cuenta(trama[26:34] + struct.pack("!HH", 17, len(trama) - 34) + trama[34:]) == 0xFFFF
    assert trama[46:50] == todas[0][46:50]
ack = dict(opciones(todas[3]))
assert con_puntos(todas[3][58:62]) == "10.40.0.114"
assert [con_puntos(ack[c]) for c in (1, 3, 6, 54)] == ["255.255.255.0", "10.40.0.2", "10.40.0.2", "10.40.0.2"]
assert [int.from_bytes(ack[c], "big") for c in (51, 58, 59)] == [28800, 14400, 25200]
codigos = [c for c, _ in opciones(todas[3])]
assert codigos.index(1) < codigos.index(3)
P
python3 mirar.py
if command -v tcpdump > /dev/null; then
    salida=$(tcpdump -nn -v -r clase/mensajes.pcap 2> /dev/null)
    tiene "$salida" 'Lease-Time (51), length 4: 28800'
    if grep -q 'bad.*cksum' <<< "$salida"; then falla "un checksum está mal: $salida"; fi
    echo 'tcpdump también los lee.'
fi

echo '== un dato por vez'
resultado() { dhcp probar "$1" "$2" | sed -n 's/^   \(NO \)\{0,1\}LLEGA.*/\1x/p' | sed 's/^NO x$/n/;s/^x$/s/' | tr -d '\n'; }
espera() { [[ $(resultado "$1" "$2") == "$3" ]] || falla "$1 $2: $(dhcp probar "$1" "$2")"; }
# router, servidor, impresora, turnos, sitio y el nombre de turnos
espera redes/veterinaria.txt recepcion ssssss
espera redes/variante-a.txt recepcion sssnnn
espera redes/variante-b.txt recepcion sssnnn
espera redes/variante-c.txt recepcion sssnsn
espera redes/variante-d.txt recepcion sssssn
espera redes/variante-e.txt recepcion ''
tiene "$(dhcp intercambio redes/variante-e.txt recepcion)" 'Nadie contesta: no hay ningún servidor DHCP'
espera redes/centro.txt mesa sssnnn
espera redes/centro.txt aula1 sssssn
espera redes/centro.txt aula2 ''
tiene "$(dhcp intercambio redes/centro.txt aula2)" 'el rango no tiene direcciones libres'
sed 's/router 10.40.0.1$/router 10.41.0.1/' redes/veterinaria.txt > lejos.txt
tiene "$(dhcp probar lejos.txt recepcion)" 'depende del cliente'

echo '== tiempos'
tiene "$(dhcp tiempos 8h)" '7 h: T2'
tiene "$(dhcp tiempos 8h 3h 5h)" '5 h 30 min: REQUEST a su servidor: contesta. Renueva hasta 13 h 30 min'
tiene "$(dhcp tiempos 24h 11h 13h)" '16 h 30 min: REQUEST a su servidor: contesta.'
largo=$(dhcp tiempos 8h 3h 9h)
tiene "$largo" '7 h 30 min: REQUEST a todos: sin respuesta'
tiene "$largo" '8 h: vence.'
if grep -q 'REQUEST a todos: contesta' <<< "$largo"; then falla 'renovó con el servidor callado'; fi

echo '== archivos mal escritos'
rechaza() { if dhcp "$@" > /dev/null 2> aviso; then falla "aceptó: $*"; fi; grep -q '^dhcp.py: ' aviso || falla "sin aviso claro: $(cat aviso)"; }
sed 's/255.255.255.0/255.0.255.0/' redes/veterinaria.txt > mal.txt; rechaza probar mal.txt recepcion
sed '/duracion/d' redes/veterinaria.txt > mal.txt; rechaza probar mal.txt recepcion
sed 's/^dhcp .*/dhcp 10.40.0.9/' redes/veterinaria.txt > mal.txt; rechaza probar mal.txt recepcion
sed 's/  router .*/  router uno/' redes/veterinaria.txt > mal.txt; rechaza probar mal.txt recepcion
sed 's/6382 5363/0000 0000/' clase/mensajes.txt > mal.txt; rechaza leer mal.txt
rechaza leer clase/mensajes.txt 9
rechaza probar redes/veterinaria.txt nadie
rechaza tiempos 8h 3h
rechaza tiempos ocho

echo '== cuarenta rondas'
cat > resolver.py << 'P'
# Contesta una ronda sin usar dhcp.py. Con «otra», escribe lo mismo de otra forma.
import sys
sys.path.insert(0, ".")
from lector import con_puntos, opciones, tramas
trama = tramas("trabajo/ack.txt")[0]
datos = dict(opciones(trama))
plano = dict(l.split() for l in open("trabajo/plano.txt") if not l.startswith("#"))
unos = sum(bin(b).count("1") for b in datos[1])
router = con_puntos(datos[3]) if 3 in datos else "ninguno"
dns, dura = con_puntos(datos[6]), int.from_bytes(datos[51], "big")
falla = "ninguna"
if unos != int(plano["red"].split("/")[1]): falla = "prefijo"
elif router != plano["router"]: falla = "router"
elif dns != plano["dns"]: falla = "dns"
otra = sys.argv[1:] == ["otra"]
va = {"direccion": con_puntos(trama[58:62]), "prefijo": con_puntos(datos[1]) if otra else f"/{unos}",
      "router": router, "dns": dns, "duracion": f"{dura // 60} min" if otra else dura, "servidor": con_puntos(datos[54]),
      "falla": falla}
open("trabajo/respuestas.txt", "w").write("".join(f"{k} = {v}\n" for k, v in va.items()))
print(falla)
P
vistas=
for n in $(seq 40); do
    rm -rf trabajo
    bash preparar.sh > /dev/null
    if bash check.sh ronda > /dev/null; then falla 'aceptó una ronda sin contestar'; fi
    if bash preparar.sh 2> /dev/null; then falla 'pisó una ronda'; fi
    vistas+=" $(python3 resolver.py)"
    bash check.sh ronda > /dev/null || falla "la ronda resuelta no pasa: $(cat trabajo/plano.txt trabajo/respuestas.txt; dhcp leer trabajo/ack.txt)"
    python3 resolver.py otra > /dev/null
    bash check.sh ronda > /dev/null || falla "no aceptó la otra forma: $(cat trabajo/respuestas.txt)"
    campo=$(sed -n "$((n % 7 + 1))s/ =.*//p" trabajo/respuestas.txt)
    case "$campo" in prefijo) malo=/9 ;; duracion) malo=77 ;; falla) malo=otra ;; *) malo=192.0.2.9 ;; esac
    sed "s|^$campo = .*|$campo = $malo|" trabajo/respuestas.txt > otra.txt && mv otra.txt trabajo/respuestas.txt
    if salida=$(bash check.sh ronda); then falla "aceptó $campo = $malo"; fi
    [[ $(grep -c ': bien$' <<< "$salida") == 6 ]] || falla "un solo error y no quedan seis bien: $salida"
done
echo "fallas que salieron:$(tr ' ' '\n' <<< "$vistas" | sort | uniq -c | tr -s ' \n' ' ')"

echo '== la red del centro'
red_queda() {
    # Aplica unas ediciones de sed a la red original y mira si la reparación se acepta.
    # Lo que dijo el comprobador queda en «salida».
    local esperado=$1 estado=0; shift
    sed "$@" redes/centro.txt > trabajo/centro.txt
    salida=$(bash check.sh red) || estado=1
    [[ "$estado" == "$esperado" ]] || falla "se esperaba $esperado con: $* → $salida"
}
rango='s/172.22.8.120 172.22.8.121/172.22.8.120 172.22.8.220/'
dns='s/^  dns .*/  dns 172.22.8.5/'
renovar='/^tiene/d'
red_queda 0 -e "$rango" -e "$dns" -e "$renovar"
if grep -q '^Ojo' <<< "$salida"; then falla "avisa de algo que no sobra: $salida"; fi
red_queda 0 -e 's/^  rango .*/  rango 172.22.8.100 172.22.8.240/' -e "$dns" -e "$renovar"
red_queda 0 -e "$rango" -e 's/^  dns .*/  dns 172.22.8.254 172.22.8.5/' -e 's/24h/2h/' -e "$renovar"
tiene "$salida" 'Ojo: en «dns» también se entrega 172.22.8.254,'
red_queda 0 -e "$rango" -e "$dns" -e "$renovar" -e 's/^  router .*/  router 172.22.8.1 172.22.8.254/'
tiene "$salida" 'Ojo: en «router» también se entrega 172.22.8.254,'
red_queda 1 -e "$rango" -e "$dns" -e "$renovar" -e 's/^  router .*/  router 172.22.8.254 172.22.8.1/'
# Corregir el servidor no alcanza: hay que hacer pedir a los dos que ya tenían dirección.
red_queda 1 -e "$rango" -e "$dns" -e '/^tiene mesa/d'
tiene "$salida" 'aula1 no llega a 1 de los destinos con lo que recibió antes'
red_queda 1 -e "$rango" -e "$dns" -e '/^tiene aula1/d'
tiene "$salida" 'mesa no llega a 3 de los destinos con lo que recibió antes'
# Afuera de lo que la consigna da por libre no se sabe qué hay.
for otro in '172.22.9.100 172.22.9.110' '172.22.8.6 172.22.9.39' '172.22.8.122 172.22.8.254' '172.22.8.99 172.22.8.200'; do
    red_queda 1 -e "s/^  rango .*/  rango $otro/" -e "$dns" -e "$renovar"
    tiene "$salida" 'no se sabe si están libres; se sabe de 172.22.8.100 a 172.22.8.240'
done
red_queda 1 -e "$rango" -e "$dns" -e "$renovar" -e 's/^libres .*/libres 172.22.8.1 172.22.9.250/'
red_queda 1 -e "$dns" -e "$renovar"
red_queda 1 -e "$rango" -e "$renovar"
red_queda 1 -e "$rango" -e "$dns"
red_queda 1 -e "$rango" -e "$dns" -e 's/^tiene mesa.*/tiene mesa 172.22.8.120\/23 router 172.22.8.1 dns 172.22.8.5/'
red_queda 1 -e 's/^  rango .*/  rango 172.22.9.1 172.22.9.60/' -e "$dns" -e "$renovar"
red_queda 1 -e 's/^  rango .*/  rango 172.22.8.200 172.22.10.20/' -e "$dns" -e "$renovar"
red_queda 1 -e "$rango" -e "$dns" -e "$renovar" -e 's/255.255.254.0/255.255.255.0/'
red_queda 1 -e "$rango" -e "$dns" -e "$renovar" -e '/^  router/d'
red_queda 1 -e "$rango" -e "$renovar" -e 's/^resuelve .*/resuelve 172.22.8.254/'
red_queda 1 -e "$rango" -e "$dns" -e "$renovar" -e '/^cliente aula2/d'

echo '== laboratorio.sh, sin correrlo de verdad'
bash -n laboratorio.sh
mkdir falso
cat > falso/ip << 'F'
#!/usr/bin/env bash
echo "ip $*" >> "$REGISTRO"
if [[ "$*" == 'netns list' ]]; then cat "$NETNS"; fi
if [[ -n "${FALLAR:-}" && "$*" == *'addr add'* ]]; then exit 1; fi
if [[ "$1 $2" == 'netns add' ]]; then echo "$3" >> "$NETNS"; fi
if [[ "$1 $2" == 'netns del' ]]; then grep -vxF "$3" "$NETNS" > "$NETNS.n" || true; mv "$NETNS.n" "$NETNS"; fi
exit 0
F
printf '#!/bin/sh\necho 0\n' > falso/id
printf '#!/bin/sh\necho Linux\n' > falso/uname
# Lo que tocaría la máquina se anota y no se hace.
for programa in rm mkdir dnsmasq dhcpcd; do
    printf '#!/bin/sh\necho "%s $*" >> "$REGISTRO"\n' "$programa" > "falso/$programa"
done
chmod +x falso/*
export REGISTRO=$tmp/registro NETNS=$tmp/netns
echo otra-red > "$NETNS"
con_falso() { PATH="$tmp/falso:$PATH" bash laboratorio.sh "$@" > /dev/null; }
con_falso armar; con_falso armar; con_falso pedir; con_falso ver
for modo in mal bien apagado; do con_falso servidor "$modo"; done
[[ $(wc -l < "$NETNS") -eq 5 ]] || falla 'armar dos veces no deja cuatro namespaces y el ajeno'
if con_falso servidor regular 2> /dev/null; then falla 'aceptó un modo que no existe'; fi
con_falso borrar; con_falso borrar
[[ $(cat "$NETNS") == otra-red ]] || falla 'borrar tocó algo ajeno'
if con_falso pedir 2> /dev/null; then falla 'pidió sin haber armado'; fi
[[ $(grep -c 'dnsmasq.*option:router' "$REGISTRO") == 1 ]] || falla 'la opción router va solo en «bien»'
grep -q 'dhcpcd .*--script /bin/true' "$REGISTRO" || falla 'el cliente correría los scripts que tocan la máquina'
ajenas=$(grep -vxF 'ip netns list' "$REGISTRO" \
    | grep -vE '^ip (-n|netns (add|del|exec|pids)) rd10-(switch|recepcion|servidor|router)( |$)' \
    | grep -vE '^(rm -rf|mkdir -m 755) /run/rd10-lab$|^rm -f /var/lib/dhcpcd/rd10c\.lease$' || true)
[[ -z "$ajenas" ]] || falla "hay una orden fuera de lo suyo: $ajenas"
# Con el dhcpcd general de la máquina andando, se niega antes de tocar nada.
sed "s|/run/dhcpcd/sock|general.sock|" laboratorio.sh > con-general.sh
python3 -c 'import socket; socket.socket(socket.AF_UNIX).bind("general.sock")'
: > "$REGISTRO"
for orden in armar pedir; do
    if PATH="$tmp/falso:$PATH" bash con-general.sh "$orden" > /dev/null 2> aviso; then falla "$orden corrió con el dhcpcd de la máquina andando"; fi
    grep -q 'ya usa dhcpcd' aviso || falla "$orden se cortó por otra cosa: $(cat aviso)"
done
[[ ! -s "$REGISTRO" ]] || falla "tocó algo antes de negarse: $(cat "$REGISTRO")"
if FALLAR=1 con_falso armar 2> /dev/null; then falla 'armar no avisa si se corta'; fi
[[ $(cat "$NETNS") == otra-red ]] || falla 'armar cortado a medias dejó restos'
echo 'Todo bien.'
