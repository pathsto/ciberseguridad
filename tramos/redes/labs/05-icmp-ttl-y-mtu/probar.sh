#!/usr/bin/env bash
# Prueba el programa y rondas completas. No crea interfaces ni usa sudo.
# De laboratorio.sh solo mira qué órdenes daría, con un «ip» de mentira:
# eso no reemplaza correrlo en una máquina virtual.
set -euo pipefail
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R "$lab"/redes "$lab"/*.py "$lab"/*.sh "$tmp"
cd "$tmp"

falla() { echo "FALLA: $*" >&2; exit 1; }
avisos() { python3 -I avisos.py "$@"; }
# ve RED ORIGEN DESTINO [opciones] -- lo que tiene que decir la última línea
ve() {
    local red=$1 args=() salida
    shift
    while [[ $1 != -- ]]; do args+=("$1"); shift; done
    salida=$(avisos mandar "redes/$red.txt" "${args[@]}" | tail -1)
    [[ $salida == "${args[0]} VE: $2"* ]] || falla "$red ${args[*]}: esperaba «${2}» y dio «${salida}»"
}

echo '== las cuatro fallas'
ve clinica recepcion placas -- 'la respuesta'
ve clinica recepcion 192.168.70.9 -- 'un aviso de 192.168.50.1 (r1): no hay ruta'
ve clinica recepcion 192.168.60.99 -- 'un aviso de 10.5.0.2 (r2): nadie contesta'
ve clinica recepcion 192.168.50.99 -- 'un error de su propio sistema: nadie contesta'
ve clinica recepcion placas ttl=1 -- 'un aviso de 192.168.50.1 (r1): se agotó el TTL'
ve clinica recepcion placas ttl=2 -- 'un aviso de 10.5.0.2 (r2): se agotó el TTL'
ve clinica recepcion placas ttl=3 -- 'la respuesta'
ve clinica-bucle recepcion 192.168.70.9 -- 'un aviso de 10.5.0.2 (r2): se agotó el TTL'

echo '== lo que entra y lo que no'
ve clinica recepcion placas datos=1372 -- 'la respuesta'
ve clinica recepcion placas datos=1373 -- 'un aviso de 192.168.50.1 (r1): el paquete no entra en el enlace que sigue (tipo 3, código 4), MTU 1400'
ve clinica recepcion placas datos=1373 df=no -- 'la respuesta'
ve clinica recepcion placas datos=1473 -- 'un error de su propio sistema: el paquete no entra'
ve clinica6 recepcion placas datos=1352 -- 'la respuesta'
ve clinica6 recepcion placas datos=1353 df=no -- 'un aviso de 2001:db8:50::1 (r1): el paquete no entra en el enlace que sigue (tipo 2, código 0), MTU 1400'

echo '== avisos que no llegan'
ve clinica-muda recepcion placas -- 'la respuesta'
ve clinica-muda recepcion placas datos=1373 -- 'nada'
ve clinica-muda recepcion 192.168.60.99 -- 'nada'
ve observatorio sala cupula datos=1400 -- 'un aviso de 172.22.1.1 (r1)'
ve observatorio cupula sala datos=1400 -- 'nada'
ve observatorio cupula sala datos=1392 -- 'la respuesta'
# Las reparaciones que acepta la solución.
grep -v '^  calla' redes/observatorio.txt > redes/obs-avisa.txt
ve obs-avisa cupula sala datos=1400 -- 'un aviso de 10.40.0.5 (r2): el paquete no entra'
sed 's/ mtu 1420//' redes/observatorio.txt > redes/obs-ancho.txt
ve obs-ancho cupula sala datos=1472 -- 'la respuesta'
sed 's,interfaz 172.22.2.40/24,& mtu 1420,' redes/observatorio.txt > redes/obs-equipo.txt
ve obs-equipo cupula sala datos=1393 -- 'un error de su propio sistema: el paquete no entra en el enlace que sigue, MTU 1420'
ve obs-equipo cupula sala datos=1392 -- 'la respuesta'
# Sin ruta de vuelta, el aviso de r2 tampoco sale.
grep -v 'ruta 192.168.50.0/24' redes/clinica.txt > redes/sin-vuelta.txt
ve sin-vuelta recepcion 192.168.60.99 -- 'nada'
ve sin-vuelta recepcion placas -- 'nada'

echo '== traceroute'
traza() {
    local salida
    salida=$(avisos trazar "redes/$1.txt" "$2" "$3" | tail -n +2)
    [[ "$salida" == "$4" ]] || falla "trazar $1: $salida"
}
traza clinica recepcion placas $' 1  192.168.50.1\n 2  10.5.0.2\n 3  192.168.60.30'
traza clinica recepcion 192.168.60.99 $' 1  192.168.50.1\n 2  10.5.0.2\n 3  10.5.0.2 !H'
traza clinica recepcion 192.168.70.9 ' 1  192.168.50.1 !N'
traza observatorio sala cupula $' 1  172.22.1.1\n 2  * * *\n 3  10.40.0.6\n 4  172.22.2.40'
[[ $(avisos trazar redes/clinica-muda.txt recepcion placas | grep -c '\* \* \*$') == 8 ]] || falla 'la red muda mostró un salto'

echo '== archivos mal escritos'
for linea in 'interfaz 10.0.0.1/30 mtu mil' 'ruta 10.0.0.1/30 via 10.0.0.2' 'cualquier cosa'; do
    printf 'equipo a\n %s\n' "$linea" > redes/mala.txt
    if avisos mandar redes/mala.txt a 192.0.2.1 2> aviso; then falla "aceptó «${linea}»"; fi
    grep -qF 'línea 2' aviso || falla "no dijo la línea: $(cat aviso)"
done
if avisos mandar redes/clinica.txt recepcion placas ttl=0 2> /dev/null; then falla 'aceptó ttl=0'; fi

echo '== treinta rondas, en cinco grupos a la vez'
rondas() {
    mkdir "$1"
    cp ./*.py ./*.sh "$1"
    cd "$1"
    for _ in $(seq 6); do
        rm -rf trabajo
        bash preparar.sh > /dev/null
        if bash check.sh > /dev/null; then falla 'aceptó una ronda sin contestar'; fi
        if bash preparar.sh 2> /dev/null; then falla 'pisó una ronda'; fi
        # Resuelve por otro camino, sin usar avisos.py: la red es siempre una fila
        # de tres routers, así que alcanza con mirar qué dice el texto de cada uno.
        python3 -I - << 'P'
import re
bloques = {b.split()[1]: b for b in open("trabajo/ronda.txt").read().split("\n\n")}
routers = ["r1", "r2", "r3"]
callado = next(r for r in routers if "calla" in bloques[r])
cerca = re.search(r"interfaz (\S+)\.20/", bloques["origen"]).group(1)
lejos = re.search(r"interfaz (\S+)\.30/", bloques["destino"]).group(1)
angosto = next(r for r in routers if "mtu" in bloques[r])
mtu = int(re.search(r"mtu (\d+)", bloques[angosto]).group(1))
sal = []
for linea in open("trabajo/envios.txt"):
    letra, destino, datos, df, ttl = linea.split()
    datos, ttl = int(datos[6:]), int(ttl[4:])
    red, ultimo = destino.rsplit(".", 1)
    if red == cerca:
        quien, que = "origen", "ausente"
    elif red == lejos and ultimo != "30":
        quien, que = "r3", "ausente"
    elif red != lejos:
        quien, que = next(r for r in routers if ".".join(destino.split(".")[:2]) + ".0.0/16" not in bloques[r]), "sin-ruta"
    elif ttl <= 3:
        quien, que = routers[ttl - 1], "ttl"
    elif datos + 28 > mtu and df == "df=si":
        quien, que = angosto, "mtu"
    else:
        sal.append(f"{letra} = llega\n")
        continue
    sal.append(f"{letra} = {quien} {que} {'no' if quien == callado else 'si'}\n")
open("trabajo/respuestas.txt", "w").writelines(sal)
P
        bash check.sh > /dev/null || falla "la ronda resuelta no pasa: $(bash check.sh; cat trabajo/*)"
        cp trabajo/respuestas.txt buenas
        # Otra forma de escribir lo mismo también vale.
        sed -e 's/ttl/11\/0/; s/ausente/3\/1/; s/ si$/, SÍ/; s/llega/Llega/' buenas > trabajo/respuestas.txt
        bash check.sh > /dev/null || falla "rechazó otra forma válida: $(bash check.sh)"
        # Un solo dato cambiado, o una línea de menos, no pasa.
        for cambio in 's/ si$/ no/' 's/r3/r9/' 's/ttl/mtu/' 's/llega/r1 mtu si/' '1d' '1s/=.*/=/'; do
            sed "$cambio" buenas > trabajo/respuestas.txt
            if cmp -s buenas trabajo/respuestas.txt; then continue; fi
            if bash check.sh > /dev/null; then falla "aceptó la ronda con $cambio"; fi
        done
    done
}
pids=()
for grupo in 1 2 3 4 5; do
    (rondas "grupo$grupo") &
    pids+=("$!")
done
for pid in "${pids[@]}"; do wait "$pid" || falla 'un grupo de rondas'; done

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
con_falso armar; con_falso armar; con_falso ver; con_falso callar; con_falso hablar
[[ $(wc -l < "$NETNS") -eq 5 ]] || falla 'armar dos veces no deja cuatro equipos y el ajeno'
con_falso borrar; con_falso borrar
[[ $(cat "$NETNS") == otra-red ]] || falla 'borrar tocó algo ajeno'
ajenas=$(grep -vxF 'netns list' "$REGISTRO" | grep -vE '^(-n|netns (add|del|exec)) rd5-(recepcion|r1|r2|placas)( |$)' || true)
[[ -z "$ajenas" ]] || falla "hay una orden de ip fuera de los cuatro namespaces: $ajenas"
if FALLAR=1 con_falso armar 2> /dev/null; then falla 'armar no avisa si se corta'; fi
[[ $(cat "$NETNS") == otra-red ]] || falla 'armar cortado a medias dejó restos'
echo 'Todo bien.'
