#!/usr/bin/env bash
# Prueba el programa y una ronda completa. No crea interfaces ni usa sudo.
# De laboratorio.sh solo mira qué órdenes daría, con un «ip» de mentira:
# eso no reemplaza correrlo en una máquina virtual.
set -euo pipefail
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R "$lab"/redes "$lab"/*.py "$lab"/*.sh "$tmp"
cd "$tmp"

falla() { echo "FALLA: $*" >&2; exit 1; }
red6() { python3 -I red6.py "$@"; }
# dice TEXTO ORDEN...: la salida tiene que traer ese texto.
dice() {
    local texto=$1 salida
    shift
    salida=$(red6 "$@" 2>&1 || true)
    grep -qF -- "$texto" <<< "$salida" || falla "«$*» no dijo «$texto»: $salida"
}

echo '== la forma fija, con los ejemplos del RFC 5952'
fija() { dice "forma fija: $2" escribir "$1"; [[ $(red6 escribir "$1" | sed -n 's/.*forma fija: //p') == "$2" ]] || falla "$1"; }
fija 2001:0db8::0001 2001:db8::1
fija 2001:db8:0:0:0:0:2:1 2001:db8::2:1
fija 2001:db8::1:1:1:1:1 2001:db8:0:1:1:1:1:1
fija 2001:0:0:1:0:0:0:1 2001:0:0:1::1
fija 2001:db8:0:0:1:0:0:1 2001:db8::1:0:0:1
fija 2001:DB8::A 2001:db8::a

echo '== la parte final'
dice fe80::200:5eff:fe00:5310 formar fe80::/64 mac 00:00:5e:00:53:10
a=$(red6 formar 2001:db8:10::/64 estable eth0 clave)
[[ "$a" == "$(red6 formar 2001:db8:10::/64 estable eth0 clave)" ]] || falla 'la estable cambió sola'
b=$(red6 formar 2001:db8:20::/64 estable eth0 clave)
[[ "${a#*:*:*:0:}" != "${b#*:*:*:0:}" ]] || falla 'la estable no cambió con el prefijo'
[[ "$(red6 formar 2001:db8:10::/64 temporal)" != "$(red6 formar 2001:db8:10::/64 temporal)" ]] || falla 'la temporal se repitió'

echo '== la imprenta, con IPv4 y sin IPv4'
R=redes/imprenta.txt
van() { [[ $(red6 "$@" | grep -cx '   LLEGA') == 2 ]] || falla "«$*» no va y vuelve"; }
no_va() { dice '   NO LLEGA' "$@"; }
for ip in 'fe80::200:5eff:fe00:5301%eth0' 2001:db8:20::30; do
    van probar $R caja "$ip"
    van --sin-ipv4 probar $R caja "$ip"
done
van probar $R caja 192.168.20.30
no_va --sin-ipv4 probar $R caja 192.168.20.30
no_va probar $R caja 'fe80::200:5eff:fe00:5330%eth0'
dice 'falta decir por qué interfaz' probar $R caja fe80::200:5eff:fe00:5301
dice 'ANDA, por 192.168.20.30' pedir $R caja 192.168.20.30 8080
dice 'NO ANDA' --sin-ipv4 pedir $R caja 192.168.20.30 8080
dice 'plotter rechaza' pedir $R caja 2001:db8:20::30 9100
dice 'ANDA, por 2001:db8:20::30' pedir $R caja plotter.imprenta.test 8080
dice '192.168.10.53 no contesta' --sin-ipv4 pedir $R caja plotter.imprenta.test 8080
dice 'ANDA, por 192.168.20.30' pedir $R caja trabajos.imprenta.test 9100
# Las reparaciones de la parte 4, en orden: cada una muestra la falla siguiente.
sed 's/^  dns 192.168.10.53$/&\
  dns 2001:db8:10::53/' $R > uno.txt
dice 'ANDA, por 2001:db8:20::30' --sin-ipv4 pedir uno.txt caja plotter.imprenta.test 8080
dice 'no tiene ruta de IPv4' --sin-ipv4 pedir uno.txt caja trabajos.imprenta.test 9100
{ cat uno.txt; echo 'nombre trabajos.imprenta.test 2001:db8:20::30'; } > dos.txt
dice 'plotter rechaza' --sin-ipv4 pedir dos.txt caja trabajos.imprenta.test 9100
sed 's/^  escucha 0.0.0.0 9100$/&\
  escucha :: 9100/' dos.txt > tres.txt
dice 'ANDA, por 2001:db8:20::30' --sin-ipv4 pedir tres.txt caja trabajos.imprenta.test 9100

# De dónde sale cada parte final, con las palabras de la lectura 3.
dice 'fe80::200:5eff:fe00:5330/64: la arma el equipo solo, parte final hecha con la MAC' direcciones $R plotter
dice '2001:db8:20:0:200:5eff:fe00:5330/64: prefijo que anuncia r1, parte final hecha con la MAC' direcciones $R plotter
dice '2001:db8:10:0:9b07:ed38:c357:f48f/64: prefijo que anuncia r1, parte final estable y opaca' direcciones $R caja
dice '2001:db8:10:0:6c1e:93d7:a5b:e248/64: prefijo que anuncia r1, parte final temporal' direcciones $R caja
# El error plantado: el % nombra la interfaz propia.
no_va probar $R r1 'fe80::200:5eff:fe00:5330%eth0'
van probar $R r1 'fe80::200:5eff:fe00:5330%eth1'

echo '== archivos mal escritos'
mala() { printf '%s\n' "$2" > mala.txt; dice "$1" direcciones mala.txt a; }
mala 'falta el prefijo' $'equipo a\ninterfaz eth0 c 00:00:5e:00:53:10\nip 2001:db8::1'
mala 'le falta la interfaz' $'equipo a\ninterfaz eth0 c 00:00:5e:00:53:10\nruta ::/0 via fe80::1'
mala 'está repetida' $'equipo a\ninterfaz eth0 c 00:00:5e:00:53:10\nequipo b\ninterfaz eth0 c 00:00:5e:00:53:10'
mala 'le falta una línea' 'equipo a'
mala 'no es un prefijo /64' $'router a\ninterfaz eth0 c 00:00:5e:00:53:10\nanuncia 2001:db8::/48'
if red6 formar 2001:db8::/64 mac 00:00 2> /dev/null; then falla 'aceptó una MAC cortada'; fi

echo '== veinte rondas'
for _ in $(seq 20); do
    rm -rf trabajo
    bash preparar.sh > /dev/null
    if bash check.sh ronda > /dev/null; then falla 'aceptó una ronda sin contestar'; fi
    if bash preparar.sh 2> /dev/null; then falla 'pisó una ronda'; fi
    # Resuelve por otro camino: con texto, sin red6.py ni ipaddress.
    python3 -I - << 'P'
import re
def grupos(t):
    izq, _, der = t.partition("::")
    i, d = [g for g in izq.split(":") if g], [g for g in der.split(":") if g]
    return [g.zfill(4) for g in i + ["0"] * (8 - len(i) - len(d)) + d]
def fija(t):
    cortos = [g.lstrip("0") or "0" for g in grupos(t)]
    texto = ":".join(cortos)
    for largo in range(8, 1, -1):
        corridas = [k for k in range(9 - largo) if cortos[k:k + largo] == ["0"] * largo]
        if corridas:
            k = corridas[0]
            return ":".join(cortos[:k]) + "::" + ":".join(cortos[k + largo:])
    return texto
def final(mac):
    b = mac.split(":")
    b[0] = f"{int(b[0], 16) ^ 2:02x}"
    x = b[:3] + ["ff", "fe"] + b[3:]
    return ["".join(x[k:k + 2]) for k in range(0, 8, 2)]
sal = []
for linea in open("trabajo/ronda.txt"):
    if linea.startswith("#"): continue
    letra, tarea, *d = linea.split()
    r = {"abreviar": lambda: fija(d[0]), "completar": lambda: ":".join(grupos(d[0])).upper(),
         "link-local": lambda: "FE80:0:0:0:" + ":".join(final(d[0])) + "%eth0",
         "sale-de-la-mac": lambda: "sí" if grupos(d[0])[4:] == final(d[1]) else "no"}[tarea]()
    sal.append(f"{letra} = {r}\n")
assert sum(x.endswith("sí\n") for x in sal) == 1
open("trabajo/respuestas.txt", "w").writelines(sal)
P
    bash check.sh ronda > /dev/null || falla "la ronda resuelta no pasa: $(cat trabajo/r*.txt; bash check.sh ronda)"
    # La misma dirección en otra forma no es la forma fija, y otra dirección tampoco.
    cp trabajo/respuestas.txt buenas
    sed 's/^a = 2001:db8/a = 2001:DB8/' buenas > trabajo/respuestas.txt
    bash check.sh ronda > salida && falla 'aceptó una forma que no es la fija'
    grep -qF 'a: es la misma dirección, pero no es la forma fija' salida || falla "forma: $(cat salida)"
    sed 's/^d = .*/d = 2001:db8::1/' buenas > trabajo/respuestas.txt
    bash check.sh ronda > salida && falla 'aceptó otra dirección'
    sed -e 's/sí$/no/' buenas > trabajo/respuestas.txt
    bash check.sh ronda > salida && falla 'aceptó una MAC mal leída'
done

echo '== la inmobiliaria: varias reparaciones valen'
V=redes/inmobiliaria.txt
prueba_red() {
    cp "$1" trabajo/inmobiliaria.txt
    if bash check.sh red > salida; then [[ "$2" == bien ]]; else [[ "$2" == mal ]]; fi || falla "$1 tenía que dar $2: $(cat salida)"
}
dice 'contratos: no tiene ruta de IPv6' --sin-ipv4 pedir $V recepcion contratos.inmo.test 8080
sed 's/^    ip 2001:db8:100::1\/64$/&\
    anuncia 2001:db8:100::\/64/' $V > anuncio.txt
dice 'contratos rechaza' --sin-ipv4 pedir anuncio.txt recepcion contratos.inmo.test 8080
escuchar() { sed 's/^  escucha 0.0.0.0 8080$/&\
  escucha '"$2"' 8080/' "$1"; }
escuchar $V :: > solo-escucha.txt
escuchar anuncio.txt :: > las-dos.txt
escuchar anuncio.txt 2001:db8:100::30 > una-direccion.txt
con_ruta() { sed 's/^  ruta 0.0.0.0\/0 via 192.168.100.1$/&\
  ruta '"${1//\//\\/}"' via '"$2"'/' solo-escucha.txt; }
con_ruta ::/0 fe80::200:5eff:fe00:53a2%eth0 > ruta-link-local.txt
con_ruta 2001:db8:90::/64 2001:db8:100::1 > ruta-chica.txt
sed 's/^  escucha 0.0.0.0 8080$/  escucha :: 8080/' anuncio.txt > sin-lo-viejo.txt
sed 's/53:c0/53:c1/' las-dos.txt > otra-mac.txt
sed 's/^  escucha 0.0.0.0 8080$//' las-dos.txt | sed 's/^equipo recepcion$/&\
  escucha :: 8080/; s/^nombre contratos.inmo.test 2001.*/nombre contratos.inmo.test 2001:db8:90::1/' > trampa.txt
for bien in las-dos una-direccion ruta-link-local ruta-chica; do prueba_red $bien.txt bien; done
for mal in $V anuncio.txt solo-escucha.txt sin-lo-viejo.txt otra-mac.txt trampa.txt; do prueba_red $mal mal; done
cp buenas trabajo/respuestas.txt; cp las-dos.txt trabajo/inmobiliaria.txt
bash check.sh > /dev/null || falla 'check.sh no acepta todo resuelto'
cp $V trabajo/inmobiliaria.txt
if bash check.sh > /dev/null; then falla 'check.sh aceptó la red sin reparar'; fi

echo '== laboratorio.sh, sin correrlo de verdad'
bash -n laboratorio.sh
# La carpeta de radvd va a la temporal: acá no se escribe en /run.
sed "s|^CARPETA=.*|CARPETA=$tmp/run|" laboratorio.sh > simulado.sh
grep -qF "CARPETA=$tmp/run" simulado.sh || falla 'no se pudo cambiar la carpeta'
mkdir falso
cat > falso/ip << 'F'
#!/usr/bin/env bash
echo "$*" >> "$REGISTRO"
if [[ "$*" == 'netns list' ]]; then cat "$NETNS"; fi
if [[ -n "${FALLAR:-}" && "$*" == *'addr add'* ]]; then exit 1; fi
if [[ "$*" == *'scope global' && "$*" == *show* ]]; then echo inet6; fi
if [[ "$1 $2" == 'netns add' ]]; then echo "$3" >> "$NETNS"; fi
if [[ "$1 $2" == 'netns del' ]]; then grep -vxF "$3" "$NETNS" > "$NETNS.n"; mv "$NETNS.n" "$NETNS"; fi
exit 0
F
printf '#!/bin/sh\necho 0\n' > falso/id
printf '#!/bin/sh\necho Linux\n' > falso/uname
printf '#!/bin/sh\nexit 0\n' | tee falso/radvd > falso/sleep
chmod +x falso/*
export REGISTRO=$tmp/registro NETNS=$tmp/netns
echo otra-red > "$NETNS"
con_falso() { PATH="$tmp/falso:$PATH" bash simulado.sh "$@" > /dev/null; }
con_falso armar
if grep -q addrgenmode "$REGISTRO"; then falla 'armar cambió cómo se forman las direcciones'; fi
con_falso armar opaca; con_falso ver; con_falso sin-ipv4
grep -qxF -- '-n rd6-caja link set dev eth0 addrgenmode random' "$REGISTRO" || falla 'armar opaca no lo pidió'
if con_falso armar cualquiera 2> /dev/null; then falla 'aceptó un modo que no existe'; fi
[[ $(wc -l < "$NETNS") -eq 4 ]] || falla 'armar dos veces no deja tres equipos y el ajeno'
[[ $(grep -c 'AdvSourceLLAddress off;' run/radvd.conf) == 2 ]] || falla 'los anuncios llevarían la dirección física de r1'
con_falso borrar; con_falso borrar
[[ $(cat "$NETNS") == otra-red && ! -e run ]] || falla 'borrar tocó algo ajeno o dejó restos'
ajenas=$(grep -vxF 'netns list' "$REGISTRO" | grep -vE '^(-n|netns (add|del|exec|pids)) rd6-(caja|r1|plotter)( |$)' || true)
[[ -z "$ajenas" ]] || falla "hay una orden de ip fuera de los tres namespaces: $ajenas"
if FALLAR=1 con_falso armar 2> /dev/null; then falla 'armar no avisa si se corta'; fi
[[ $(cat "$NETNS") == otra-red ]] || falla 'armar cortado a medias dejó restos'
echo 'Todo bien.'
