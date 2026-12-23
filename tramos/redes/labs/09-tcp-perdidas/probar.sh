#!/usr/bin/env bash
# Prueba el simulador, rondas completas y una transferencia en 127.0.0.1.
# No crea interfaces ni usa sudo. De laboratorio.sh solo mira qué órdenes daría,
# con «ip» y «tc» de mentira: eso no reemplaza correrlo en una máquina virtual.
set -euo pipefail
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
receptor=
trap '[[ -z "$receptor" ]] || kill "$receptor" 2> /dev/null || true; rm -rf "$tmp"' EXIT
cp "$lab"/*.py "$lab"/*.sh "$tmp"
cd "$tmp"

falla() { echo "FALLA: $*" >&2; exit 1; }
ritmo() { python3 -I ritmo.py "$@"; }
da() { # da «texto que tiene que aparecer» orden...
    local texto=$1 salida
    shift
    salida=$(ritmo "$@")
    grep -qF -- "$texto" <<< "$salida" || falla "$*: faltó «${texto}» en: $salida"
}

echo '== las cuentas del RFC 6298'
da '     180.0    110.00     57.50          340.00       1000.00         340.00' rto 100 180 110
da '     110.0    110.00     43.12          282.50       1000.00         310.00' rto 100 180 110
da '     760.0    620.00    265.00         1680.00       1680.00        1680.00' rto 600 760

echo '== transferencias que se pueden seguir a mano'
da '40 ms hasta' medir 4
da '440 ms hasta' medir 4 rtt=220
da '120 ms hasta' medir 6 rtt=40 pierde=3
da '1120 ms hasta' medir 6 rtt=40 pierde=6
da '360 ms hasta' medir 6 rtt=40 pierde=6 minimo=linux
da '3120 ms hasta' medir 6 rtt=40 pierde=6,7
da '80 ms hasta' medir 12 ventana=4
da '960 ms hasta' medir 2000
da '10560 ms hasta' medir 2000 rtt=220
da '1980 ms hasta' medir 2000 rtt=220 ventana=1000
da 'congestión 9; repetida' seguir 30 pierde=12
da '5820 ms hasta' medir 2000 perdida=2 semilla=1
da '4240 ms hasta' medir 2000 perdida=2 semilla=15
[[ $(ritmo seguir 40 perdida=5 semilla=3) == "$(ritmo seguir 40 perdida=5 semilla=3)" ]] || falla 'la misma semilla dio otra cosa'

echo '== los números que citan la clase y su solución'
da '180 ms hasta' medir 2000 ventana=1000
da 'el menor 40; el del medio 40; el mayor 1060' medir 4 perdida=2 semillas=100
da 'el menor 40; el del medio 40; el mayor 280' medir 4 perdida=2 semillas=100 minimo=linux
da 'el menor 3480; el del medio 4810; el mayor 8780' medir 2000 perdida=2 semillas=100
da 'el menor 3480; el del medio 4440; el mayor 5740' medir 2000 perdida=2 semillas=100 minimo=linux
da 'el menor 780; el del medio 4430; el mayor 8120' medir 2000 ventana=1000 perdida=2 semillas=100
da 'el menor 38280; el del medio 48320; el mayor 60740' medir 2000 rtt=220 perdida=2 semillas=100
da 'Sin ninguna pérdida: 486. Con algún timeout vencido: 14.' medir 3 rtt=90 perdida=1 semillas=500
da '1270 ms hasta' medir 3 rtt=90 pierde=3
da '9180 ms hasta' medir 3000 rtt=90 ventana=30
da '1350 ms hasta' medir 3000 rtt=90 ventana=300
da '1200 ms hasta' medir 8 rtt=40 pierde=3 ventana=3
da 'venció el timeout de 2000 ms' seguir 8 pierde=8,9
da '1120 ms hasta' medir 8 rtt=40 pierde=6
da '120 ms hasta' medir 8 rtt=40 pierde=5
da '1150 ms hasta' medir 3 rtt=50 pierde=3
da '5200 ms hasta' medir 1000 rtt=100 ventana=20
da '2800 ms hasta' medir 1000 rtt=100 ventana=40
da '     150.0    150.00     31.64          276.56       1000.00         350.00' rto 150 150 150 150

echo '== opciones mal escritas'
for mala in 'medir' 'medir cero' 'medir 0' 'medir 4 rtt=x' 'medir 4 nada=1' 'medir 4 pierde=a' 'medir 4 pierde=1 perdida=2' \
    'seguir 61' 'seguir 4 semillas=3' 'medir 4 minimo=otro' 'rto' 'rto -3' 'cualquiera'; do
    read -ra partes <<< "$mala"
    if ritmo "${partes[@]}" > /dev/null 2>&1; then falla "aceptó «${mala}»"; fi
done

echo '== el simulador no rompe sus propias reglas, y la ronda se lee bien'
python3 -I - << 'P'
import random, sys
sys.path.insert(0, ".")
import ritmo

for caso in range(1500):
    azar = random.Random(caso)
    total, ventana, p = azar.randint(1, 120), azar.randint(1, 60), azar.choice([0, 1, 5, 20])
    rtt, minimo = azar.choice([20, 90, 400]), azar.choice(["rfc", "linux"])
    t = ritmo.Transferencia(total, rtt, ventana, lambda n: azar.random() * 100 < p, minimo).correr()
    ultimo_envio, confirmado, llegaron = {}, 1, set()
    for cuando, sentido, que, motivo, perdido, _ in t.lineas:
        if not isinstance(que, int):
            continue
        if sentido == "<":
            assert que >= confirmado, "una confirmación retrocedió"
            assert all(s in llegaron for s in range(1, que)), "confirmó algo que no llegó"
            confirmado = que
        else:
            assert confirmado <= que < confirmado + ventana, "se pasó de la ventana del receptor"
            if "timeout" in motivo:
                assert cuando - ultimo_envio[que] >= (1000 if minimo == "rfc" else rtt + 200) - 1e-6, "repitió antes de tiempo"
            ultimo_envio[que] = cuando
            if not perdido:
                llegaron.add(que)
    assert confirmado == total + 1, "no terminó"
    assert t.por_espera + t.por_iguales <= t.envios - total, "contó repetidos de más"

# La ronda se corrige leyendo el texto; acá se compara con lo que pasó en la simulación.
for caso in range(1500):
    azar = random.Random(caso)
    clase = azar.choice(["espera", "iguales", "receptor", "nada"])
    t = ritmo.caso_al_azar(azar, clase).correr()
    texto = f"Transferencia A: {t.total} segmentos\n" + "\n".join(ritmo.texto_linea(l, t.ventana, False) for l in t.lineas)
    leida = ritmo.releer(texto)["A"]
    assert leida[0] == clase, (caso, clase, leida)
    assert (clase == "receptor") == t.freno_receptor
    if t.perdidos:
        tiempos = [l[0] for l in t.lineas if l[1] == ">" and l[2] == t.perdidos[0]]
        assert leida[1] == t.perdidos[0] and abs(leida[2] - (tiempos[1] - tiempos[0])) < 0.2, (caso, leida)
        assert (clase == "espera") == (t.por_espera == 1) and t.por_espera + t.por_iguales == 1
P

echo '== veinticinco rondas, en cinco grupos a la vez'
rondas() {
    mkdir "$1"
    cp ./*.py ./*.sh "$1"
    cd "$1"
    for _ in $(seq 5); do
        rm -rf trabajo
        bash preparar.sh > /dev/null
        if bash check.sh > /dev/null; then falla 'aceptó una ronda sin contestar'; fi
        if bash preparar.sh 2> /dev/null; then falla 'pisó una ronda'; fi
        # Resuelve por otro camino, sin usar ritmo.py: mira solo la forma del listado.
        python3 -I - << 'P'
import re
sal = open("trabajo/respuestas.txt").read().split("\nR1 =\n")[0] + "\n"
for bloque in open("trabajo/ronda.txt").read().split("\n\n")[1:]:
    for nombre, a, b in re.findall(r"^(R\d): mediciones (\d+) (\d+)$", bloque, re.M):
        a, b = int(a), int(b)
        promedio, variacion = a + (b - a) / 8, a * 3 / 8 + abs(a - b) / 4
        sal += f"{nombre} = {max(1000, promedio + 4 * variacion)} {promedio + max(200, 4 * variacion)}\n"
    if not bloque.startswith("Transferencia"):
        continue
    nombre, total = re.match(r"Transferencia (\w): (\d+)", bloque).groups()
    envios = [(float(t), int(s)) for t, s in re.findall(r"([\d.]+)  > seg (\d+)", bloque)]
    acks = re.findall(r"< ack (\d+)", bloque)
    repetido = [s for _, s in envios if sum(s == x for _, x in envios) == 2]
    if repetido:
        t1, t2 = [t for t, s in envios if s == repetido[0]]
        clase = "iguales" if acks.count(str(repetido[0])) >= 3 + (repetido[0] > 1) else "espera"
        sal += f"{nombre} = {clase} {repetido[0]} {t2 - t1:g}\n"
    else:
        ventana = int(re.search(r"ventana (\d+)", bloque).group(1))
        primera = sum(t == envios[0][0] for t, _ in envios)
        sal += f"{nombre} = {'receptor' if primera == ventana < int(total) else 'nada'}\n"
open("trabajo/respuestas.txt", "w").write(sal)
P
        bash check.sh > /dev/null || falla "la ronda resuelta no pasa: $(bash check.sh; cat trabajo/*)"
        cp trabajo/respuestas.txt buenas
        # Otra forma de escribir lo mismo también vale.
        sed -E '/^#/d; s/espera/Timeout,/; s/iguales/repetidas:/; s/receptor/Receiver/; s/nada/Nothing/; s/\.([0-9])/,\1/g; s/([0-9])$/\1 ms/' buenas |
            tr -d ':' > trabajo/respuestas.txt
        bash check.sh > /dev/null || falla "rechazó otra forma válida: $(bash check.sh; cat trabajo/respuestas.txt)"
        # Un solo dato cambiado, o una línea de menos, no pasa.
        for cambio in 's/espera/iguales/' 's/iguales/espera/' 's/receptor/nada/' 's/^\([A-E]\) = nada/\1 = receptor/' \
            's/^R1 = [0-9.]*/R1 = 7/' '/^R2/d' 's/\(espera [0-9]*\) /\19 /' 's/^\([A-E]\) = .*/\1 =/'; do
            sed -e '/^#/b' -e "$cambio" buenas > trabajo/respuestas.txt
            if cmp -s buenas trabajo/respuestas.txt; then continue; fi
            if bash check.sh > /dev/null; then falla "aceptó la ronda con $cambio: $(cat trabajo/respuestas.txt)"; fi
        done
        # El segmento de al lado no pasa: la tolerancia es solo para los milisegundos.
        for paso in -1 1; do
            awk -v paso="$paso" '/= (espera|iguales) / {$4 += paso} {print}' buenas > trabajo/respuestas.txt
            if bash check.sh > /dev/null; then falla "aceptó otro segmento: $(cat trabajo/respuestas.txt)"; fi
        done
        sed 's/^\(R1 = [0-9.]*\) /\1,/' buenas > trabajo/respuestas.txt
        grep -q '^R1: escribí dos números' <<< "$(bash check.sh)" || falla 'no explica cómo se escribe R1'
        awk '/= (espera|iguales) / {$5 += 1} {print}' buenas > trabajo/respuestas.txt
        bash check.sh > /dev/null || falla 'rechazó 1 ms de diferencia'
    done
}
pids=()
for grupo in 1 2 3 4 5; do
    (rondas "grupo$grupo") &
    pids+=("$!")
done
for pid in "${pids[@]}"; do wait "$pid" || falla 'un grupo de rondas'; done

echo '== una transferencia de verdad, en 127.0.0.1'
python3 -I transferir.py recibir 127.0.0.1 0 > recibido &
receptor=$!
puerto=
for _ in $(seq 50); do
    puerto=$(awk '/^espero/ {print $NF}' recibido)
    [[ -z "$puerto" ]] || break
    sleep 0.1
done
[[ -n "$puerto" ]] || falla 'el receptor no arrancó'
for segmentos in 4 2000; do
    salida=$(python3 -I transferir.py enviar 127.0.0.1 "$puerto" "$segmentos")
    echo "$salida"
    grep -qE "^$segmentos segmentos, $((segmentos * 1448)) bytes: [0-9]+ ms$" <<< "$salida" || falla "enviar $segmentos: $salida"
    if [[ "$(uname -s)" == Linux ]]; then
        # Dentro de la máquina la ida y vuelta es mínima: el RTO queda en el piso de Linux.
        rto=$(sed -n 's/^RTO \([0-9]*\) ms.*/\1/p' <<< "$salida")
        [[ -n "$rto" && "$rto" -ge 200 && "$rto" -lt 1000 ]] || falla "RTO inesperado: $salida"
    fi
done
kill "$receptor"
wait "$receptor" 2> /dev/null || true
receptor=
[[ $(grep -c '^recibí' recibido) == 2 ]] || falla "el receptor vio otra cosa: $(cat recibido)"
if python3 -I transferir.py enviar 127.0.0.1 "$puerto" 4 2> aviso; then falla 'mandó sin nadie del otro lado'; fi
grep -q '^transferir.py: ' aviso || falla "sin receptor: $(cat aviso)"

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
printf '#!/bin/sh\necho "$*" >> "$REGISTRO"\n[ -z "${FALLAR_TC:-}" ]\n' > falso/tc
printf '#!/bin/sh\necho 0\n' > falso/id
printf '#!/bin/sh\necho Linux\n' > falso/uname
chmod +x falso/*
export REGISTRO=$tmp/registro NETNS=$tmp/netns
echo otra-red > "$NETNS"
con_falso() { PATH="$tmp/falso:$PATH" bash laboratorio.sh "$@" > /dev/null; }
con_falso armar; con_falso armar; con_falso ver; con_falso demora; con_falso perdida; con_falso normal
[[ $(wc -l < "$NETNS") -eq 4 ]] || falla 'armar dos veces no deja tres equipos y el ajeno'
grep -qF 'dev eth1 root netem limit 10000 delay 10ms loss 2% seed 9' "$REGISTRO" || falla 'perdida no pone la pérdida'
con_falso borrar; con_falso borrar
[[ $(cat "$NETNS") == otra-red ]] || falla 'borrar tocó algo ajeno'
ajenas=$(grep -vxF 'netns list' "$REGISTRO" | grep -vE '^(-n|netns (add|del|exec)) rd9-(cabina|r1|videoteca)( |$)' || true)
[[ -z "$ajenas" ]] || falla "hay una orden fuera de los tres namespaces: $ajenas"
if FALLAR=1 con_falso armar 2> /dev/null; then falla 'armar no avisa si se corta'; fi
[[ $(cat "$NETNS") == otra-red ]] || falla 'armar cortado a medias dejó restos'
# tc se llama dentro de una función: la trampa tiene que verlo igual.
if FALLAR_TC=1 con_falso armar 2> aviso; then falla 'armar no avisa si falla tc'; fi
grep -q '^No se pudo armar' aviso || falla "falla tc: $(cat aviso)"
[[ $(cat "$NETNS") == otra-red ]] || falla 'armar dejó restos al fallar tc'
echo 'Todo bien.'
