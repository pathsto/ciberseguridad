#!/usr/bin/env bash
# Prueba el programa y rondas completas. No crea interfaces ni usa sudo.
# De laboratorio.sh solo mira qué órdenes daría, con programas de mentira:
# eso no reemplaza correrlo en una máquina virtual.
set -euo pipefail
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R "$lab"/redes "$lab"/*.py "$lab"/*.sh "$tmp"
cd "$tmp"

falla() { echo "FALLA: $*" >&2; exit 1; }
red() { python3 -I red.py "$@"; }
igual() { [[ "$2" == "$3" ]] || falla "$1: esperaba «$3» y dio «$2»"; }
salen() { red seguir "$1" | sed -n 's/^     sale por \([0-9 ]*\):.*/\1/p' | paste -sd, -; }

echo '== las diez tramas de la parte 2'
igual 'parte 2' "$(salen redes/tramas.txt)" '2 3 4 5,1,2,1 2 4 5,3,3,4,5,1 2 3 5,4'
grep -A3 '^  6\.' <<< "$(red seguir redes/tramas.txt)" | grep -q 'llega a: nadie' || falla 'la entrada vieja tenía que perder la trama 6'
awk '/^trama impresora edicion/ {next} {print}' redes/tramas.txt > redes/sin-2.txt
igual 'sin la trama 2' "$(salen redes/sin-2.txt)" '2 3 4 5,2 3 4 5,1 2 4 5,3,3,4,5,1 2 3 5,4'
awk '{print} /^mover notebook 5/ {print "vaciar switch"}' redes/tramas.txt > redes/vaciado.txt
igual 'vaciado antes de la 6' "$(salen redes/vaciado.txt)" '2 3 4 5,1,2,1 2 4 5,3,2 3 4 5,1 2 3 4,5,1 2 3 5,4'

echo '== el destino está del lado por el que entró'
printf 'puertos 3\nequipo a puerto 1\nequipo b puerto 2\ntrama a todos\nmover a 3\nmover b 1\ntrama b a\n' > redes/mismo.txt
red seguir redes/mismo.txt > salida
grep -qxF '     sale por ningún puerto: a está del lado por el que entró' salida || falla "mismo puerto: $(cat salida)"
# Lo que dice la solución de la parte 1: si aprendiera del destino, no sale ninguna.
sed 's/self.tabla\[origen.nombre\] = /self.tabla[destino] = /' red.py > al-reves.py
if cmp -s red.py al-reves.py; then falla 'no se encontró la línea que aprende'; fi
printf 'puertos 4\nequipo edicion puerto 1\nequipo impresora puerto 2\nequipo notebook puerto 3\ntrama edicion impresora\ntrama notebook impresora\n' > redes/destino.txt
igual 'aprender del destino' "$(python3 -I al-reves.py seguir redes/destino.txt | grep -c 'sale por ningún puerto')" 2

echo '== ARP'
arp=$(red seguir redes/arp.txt)
igual 'tramas de la parte 3' "$(grep -c ' -> ' <<< "$arp")" 13
grep -qF 'edicion -> router  IP: de 192.168.30.20 a 198.51.100.7' <<< "$arp" || falla 'hacia otra red, la trama va al router y el paquete no'
if grep -qF '¿quién tiene 198.51.100.7?' <<< "$arp"; then falla 'preguntó por el destino de otra red'; fi
grep -qxF 'Vecinos de notebook: 192.168.30.20 es edicion' <<< "$arp" || falla 'vecinos de notebook'
grep -qxF 'Vecinos de impresora: 192.168.30.20 es edicion' <<< "$arp" || falla 'quien no era el buscado guardó una entrada nueva'

echo '== las dos tablas vencen por separado'
{ cat redes/tablas.txt; printf 'esperar 200\npedir edicion 192.168.30.30\n'; } > redes/a.txt
igual 'vence el switch' "$(salen redes/a.txt)" '2 3 4,1,2,1,2 3 4,1'
{ cat redes/tablas.txt; printf 'vaciar edicion\npedir edicion 192.168.30.30\n'; } > redes/b.txt
igual 'vence el vecino' "$(salen redes/b.txt)" '2 3 4,1,2,1,2 3 4,1,2,1'
{ cat redes/tablas.txt; printf 'esperar 1000\napagar impresora\npedir edicion 192.168.30.30\n'; } > redes/c.txt
igual 'nadie contesta' "$(salen redes/c.txt)" '2 3 4,1,2,1,2 3 4'

echo '== la óptica'
igual 'captura' "$(red capturar redes/optica.txt respaldo | wc -l | tr -d ' ')" 7
red capturar redes/optica.txt respaldo | grep -qF 'mostrador -> todos  ARP: ¿quién tiene 10.80.1.7?' || falla 'la óptica no muestra la pregunta directa'
clase=$lab/../../clases/03-switch-y-arp
for texto in practica.md practica.en.md; do
    grep -F ' s  ' "$clase/$texto" | diff - <(red capturar redes/optica.txt respaldo) || falla "la captura de $texto no es la que da red.py"
done
sed 's#10.60.5.20/8#10.60.5.20/24#' redes/optica.txt > redes/optica-24.txt
red seguir redes/optica-24.txt | grep -qF 'mostrador -> router  IP: de 10.60.5.20 a 10.80.1.7' || falla 'con /24 tenía que ir al router'

echo '== archivos mal escritos'
mal() { printf '%b' "$1" > redes/mal.txt; if red seguir redes/mal.txt > /dev/null 2> aviso; then falla "aceptó: $1"; fi; grep -q "$2" aviso || falla "aviso: $(cat aviso)"; }
mal 'puertos 2\nequipo a puerto 1\nequipo b puerto 1\n' 'línea 3.*ocupado'
mal 'puertos 2\nequipo a puerto 3\n' 'del 1 al 2'
mal 'puertos 2\nequipo a puerto 1\ntrama a b\n' "no hay un equipo 'b'"
mal 'puertos 2\nequipo a puerto 1 ip 10.0.0.300/24\n' 'línea 2'
mal 'puertos 2\ncualquiera\n' 'no se entiende'

echo '== treinta rondas'
for vuelta in $(seq 30); do
    rm -rf trabajo
    bash preparar.sh > /dev/null
    if bash check.sh > /dev/null; then falla 'aceptó una ronda sin contestar'; fi
    if bash preparar.sh 2> /dev/null; then falla 'pisó una ronda'; fi
    # Resuelve por otro camino, sin tabla: busca hacia atrás la última trama
    # que mandó el destino, dónde estaba y hace cuánto.
    python3 -I - "$vuelta" << 'P'
import random, sys
donde = {"edicion": 1, "impresora": 2, "notebook": 3, "router": 4}
reloj, historia, salidas = 0, [], []
for linea in open("trabajo/ronda.txt"):
    p = linea.split()
    if p[:1] == ["esperar"]: reloj += int(p[1])
    elif p[:1] == ["mover"]: donde[p[1]] = int(p[2])
    elif p[:1] == ["vaciar"]: historia = []
    elif p[:1] == ["trama"]:
        historia.append((p[1], donde[p[1]], reloj))
        ultima = next((h for h in reversed(historia) if h[0] == p[2]), None)
        sirve = ultima and reloj - ultima[2] < 120
        salidas.append([ultima[1]] if sirve else [n for n in range(1, 6) if n != donde[p[1]]])
lineas, n = [], 0
for linea in open("trabajo/respuestas.txt"):
    if not linea.startswith("#"):
        orden = random.sample(salidas[n], len(salidas[n]))
        texto = [" ".join(map(str, orden)), ", ".join(map(str, orden)), " y ".join(map(str, orden))][int(sys.argv[1]) % 3]
        linea = linea.rstrip() + f" {texto}\n"
        n += 1
    lineas.append(linea)
open("trabajo/respuestas.txt", "w").writelines(lineas)
P
    bash check.sh > /dev/null || falla "la ronda resuelta no pasa: $(cat trabajo/*)"
    cp trabajo/respuestas.txt buenas
    sed '$s/=.*/= 1 2 3 4 5/' buenas > trabajo/respuestas.txt
    if bash check.sh > /dev/null; then falla 'aceptó que una trama salga por donde entró'; fi
    sed '$d' buenas > trabajo/respuestas.txt
    if bash check.sh > /dev/null; then falla 'aceptó una ronda con una respuesta de menos'; fi
    sed '$s/=.*/= 1-5/' buenas > trabajo/respuestas.txt
    if bash check.sh > salida; then falla 'aceptó 1-5'; fi
    grep -q 'no se entiende' salida || falla "1-5: $(cat salida)"
done

echo '== laboratorio.sh, sin correrlo de verdad'
bash -n laboratorio.sh
mkdir falso
cat > falso/ip << 'F'
#!/usr/bin/env bash
echo "$*" >> "$REGISTRO"
if [[ "$*" == 'netns list' ]]; then cat "$NETNS"; fi
if [[ -n "${FALLAR:-}" && "$*" == *'addr add'* ]]; then exit 1; fi
if [[ -n "${CORTAR:-}" && "$*" == *'addr add'* ]]; then kill -TERM "$PPID"; fi
if [[ "$1 $2" == 'netns add' ]]; then echo "$3" >> "$NETNS"; fi
if [[ "$1 $2" == 'netns del' ]]; then grep -vxF "$3" "$NETNS" > "$NETNS.n"; mv "$NETNS.n" "$NETNS"; fi
exit 0
F
printf '#!/usr/bin/env bash\n[[ "$1 $2" == "-n rd3-switch" ]] || exit 1\n' > falso/bridge
printf '#!/bin/sh\necho 0\n' > falso/id
printf '#!/bin/sh\necho Linux\n' > falso/uname
chmod +x falso/*
export REGISTRO=$tmp/registro NETNS=$tmp/netns
echo otra-red > "$NETNS"
con_falso() { PATH="$tmp/falso:$PATH" bash laboratorio.sh "$@" > /dev/null; }
con_falso armar; con_falso armar; con_falso ver
igual 'armar dos veces' "$(wc -l < "$NETNS" | tr -d ' ')" 6
con_falso borrar; con_falso borrar
igual 'borrar tocó algo ajeno' "$(cat "$NETNS")" otra-red
ajenas=$(grep -vxF 'netns list' "$REGISTRO" | grep -vE '^(-n|netns (add|del|exec)) rd3-(switch|edicion|impresora|notebook|router)( |$)' || true)
[[ -z "$ajenas" ]] || falla "hay una orden de ip fuera de los cinco namespaces: $ajenas"
if FALLAR=1 con_falso armar 2> /dev/null; then falla 'armar no avisa si se corta'; fi
igual 'armar cortado a medias' "$(cat "$NETNS")" otra-red
codigo=0; CORTAR=1 con_falso armar 2> aviso || codigo=$?
igual 'código al interrumpir' "$codigo" 130
grep -q 'Interrumpido' aviso || falla "al interrumpir: $(cat aviso)"
igual 'armar interrumpido' "$(cat "$NETNS")" otra-red
echo 'Todo bien.'
