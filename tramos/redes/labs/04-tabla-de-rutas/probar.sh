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
rutas() { python3 -I rutas.py "$@"; }
usa() {
    local salida
    salida=$(rutas elegir redes/central.txt central "$1")
    grep -qF "usa        $2 " <<< "$salida" || falla "$1 tenía que usar $2: $salida"
}

echo '== prefijo más largo'
usa 172.16.0.77 172.16.0.0/24
usa 172.16.41.5 172.16.40.0/22
usa 172.16.42.10 172.16.42.0/24
usa 172.16.42.100 172.16.42.64/26
usa 172.16.42.130 172.16.42.0/24
usa 172.16.44.1 172.16.0.0/16
usa 172.17.0.1 0.0.0.0/0
usa 10.20.0.6 10.20.0.4/30

echo '== ida y vuelta'
corta() {
    local salida
    salida=$(rutas recorrer "redes/$1.txt" "$2" "$3")
    grep -qF -- "$4" <<< "$salida" || falla "$1: faltó «$4» en: $salida"
}
corta imprenta-a caja plotter 'r2: ninguna fila incluye a 192.168.10.20'
corta imprenta-b caja plotter 'r1: ninguna fila incluye a 192.168.20.30'
corta imprenta-c caja plotter 'nadie tiene la dirección 192.168.20.254'
{ cat redes/imprenta-a.txt; echo; } | sed '/^equipo caja/a\
  ruta 192.168.20.0/24 via 10.0.0.2
' > redes/no-vecino.txt
corta no-vecino caja plotter '10.0.0.2 no está en una red conectada a caja'
corta no-vecino caja plotter 'VUELTA: el pedido no llegó, así que plotter no contesta.'
llega() {
    local salida
    salida=$(rutas recorrer "redes/$1.txt" "$2" "$3")
    [[ $(grep -cx '   LLEGA' <<< "$salida") == 2 ]] || falla "$1: de $2 a $3 no van y vuelven: $salida"
}
# El pedido de un router sale con la dirección de la interfaz que usa.
llega imprenta-c r2 plotter
llega taller r1 plotter
llega vivero mostrador riego
corta taller caja plotter 'plotter: ninguna fila incluye a 192.168.10.20'
corta vivero mostrador camara 'nadie tiene la dirección 172.20.1.9'
echo 'equipo solo' > redes/sin-interfaz.txt
if rutas recorrer redes/sin-interfaz.txt solo solo 2> aviso; then falla 'aceptó un equipo sin interfaz'; fi
grep -qF 'le falta una línea «interfaz»' aviso || falla "sin interfaz: $(cat aviso)"

echo '== veinte rondas'
for _ in $(seq 20); do
    rm -rf trabajo
    bash preparar.sh > /dev/null
    if bash check.sh > /dev/null; then falla 'aceptó una ronda sin contestar'; fi
    if bash preparar.sh 2> /dev/null; then falla 'pisó una ronda'; fi
    # Resuelve por otro camino, sin usar rutas.py: compara los bits a mano.
    python3 -I - << 'P'
import re
def bits(t): return "".join(f"{int(n):08b}" for n in t.split("."))
tabla = open("trabajo/ronda.txt").read()
filas = [m for m in re.findall(r"ruta (\S+)/(\d+)", tabla)]
filas += [(".".join(ip.split(".")[:3] + [str(int(ip.split(".")[3]) - 1)]), l) for ip, l in re.findall(r"interfaz (\S+)/(\d+)", tabla)]
sal = []
for linea in open("trabajo/respuestas.txt"):
    if "=" in linea and not linea.startswith("#"):
        d = linea.split(" =")[0]
        si = [(int(l), r) for r, l in filas if bits(d).startswith(bits(r)[:int(l)])]
        l, r = max(si) if si else (None, None)
        linea = f"{d} = {r}/{l}\n" if si else f"{d} = ninguna\n"
    sal.append(linea)
open("trabajo/respuestas.txt", "w").writelines(sal)
P
    bash check.sh > /dev/null || falla "la ronda resuelta no pasa: $(cat trabajo/*)"
    sed '$s/=.*/= 192.0.2.0\/24/' trabajo/respuestas.txt > otra && mv otra trabajo/respuestas.txt
    if bash check.sh > /dev/null; then falla 'aceptó una respuesta mala'; fi
done

echo '== formatos de respuesta'
rm -rf trabajo; mkdir trabajo
printf 'router ronda\n interfaz 10.9.0.1/30\n ruta 0.0.0.0/0 via 10.9.0.2\n ruta 172.16.0.0/16 via 10.9.0.2\n' > trabajo/ronda.txt
printf '203.0.113.1 = default\n203.0.113.2 = 0.0.0.0/0\n172.16.0.1 = /16\n172.16.0.2 = 172.16.0.0\n172.16.0.3 = ninguna\n172.16.0.4 = 172.16.0.0/16\n' > trabajo/respuestas.txt
if bash check.sh > formatos; then falla 'dio por completa una ronda con errores'; fi
[[ $(grep -c ': bien$' formatos) == 3 && $(grep -c 'prefijo completo' formatos) == 2 && $(grep -c 'revisala' formatos) == 1 ]] || falla "formatos: $(cat formatos)"

echo '== laboratorio.sh, sin correrlo de verdad'
bash -n laboratorio.sh
mkdir falso
cat > falso/ip << 'F'
#!/usr/bin/env bash
echo "$*" >> "$REGISTRO"
if [[ "$*" == 'netns list' ]]; then cat "$NETNS"; fi
if [[ -n "${FALLAR:-}" && "$*" == *'addr add'* ]]; then exit 1; fi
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
con_falso armar; con_falso armar; con_falso ver
[[ $(wc -l < "$NETNS") -eq 4 ]] || falla 'armar dos veces no deja tres equipos y el ajeno'
con_falso borrar; con_falso borrar
[[ $(cat "$NETNS") == otra-red ]] || falla 'borrar tocó algo ajeno'
ajenas=$(grep -vxF 'netns list' "$REGISTRO" | grep -vE '^(-n|netns (add|del|exec)) rd4-(caja|r1|plotter)( |$)' || true)
[[ -z "$ajenas" ]] || falla "hay una orden de ip fuera de los tres namespaces: $ajenas"
if FALLAR=1 con_falso armar 2> /dev/null; then falla 'armar no avisa si se corta'; fi
[[ $(cat "$NETNS") == otra-red ]] || falla 'armar cortado a medias dejó restos'
echo 'Todo bien.'
