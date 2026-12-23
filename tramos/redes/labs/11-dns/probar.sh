#!/usr/bin/env bash
# Prueba el programa y veinte rondas completas. No usa la red ni sudo.
# De laboratorio.sh solo mira qué órdenes daría, con programas de mentira:
# eso no reemplaza correrlo en una máquina virtual.
set -euo pipefail
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R "$lab"/redes "$lab"/zonas "$lab"/*.py "$lab"/*.sh "$tmp"
cd "$tmp"

falla() { echo "FALLA: $*" >&2; exit 1; }
nombres() { python3 -I nombres.py "$@"; }
dice() {
    local esperado=$1 salida
    shift
    salida=$(nombres "$@" 2>&1) || true
    grep -qF -- "$esperado" <<< "$salida" || falla "$*: faltó «$esperado» en: $salida"
}
ultima() { nombres resolver "$1" "$2" "$3" | tail -n 1; }

echo '== a quién deriva cada servidor'
B=redes/bicis.txt
dice 'preguntale a ns.test., que atiende test. (ns.test. está en 198.51.100.53)' preguntar $B ns-raiz turnos.bicis.test A
dice 'preguntale a ns.bicis.test., que atiende bicis.test. (ns.bicis.test. está en 203.0.113.53)' preguntar $B 198.51.100.53 turnos.bicis.test A
dice '203.0.113.20, TTL 300' preguntar $B ns-bicis TURNOS.bicis.test. a
dice 'rechaza la consulta' preguntar $B ns-bicis otro.test A
dice "no hay un servidor 'ns-otro'" preguntar $B ns-otro otro.test A
dice "el tipo 'MX' no está en este programa" preguntar $B ns-bicis bicis.test MX

echo '== los cuatro resultados'
[[ "$(ultima $B turnos.bicis.test A)" == '203.0.113.20 (lo puede guardar 300 s)' ]] || falla 'turnos A'
[[ "$(ultima $B turnos.bicis.test AAAA)" == 'NODATA (lo puede guardar 120 s)' ]] || falla 'turnos AAAA'
[[ "$(ultima $B fichas.bicis.test A)" == 'NXDOMAIN (lo puede guardar 120 s)' ]] || falla 'fichas A'
[[ "$(ultima $B otro.test A)" == 'NXDOMAIN (lo puede guardar 900 s)' ]] || falla 'otro A'
[[ "$(nombres resolver $B turnos.bicis.test A | grep -c '^   ns-')" == 3 ]] || falla 'no son tres consultas'
# Un nombre que solo tiene otros debajo existe, aunque no tenga registros propios.
sed 's/^  turnos.bicis.test. /  uno.sala.bicis.test. /' $B > redes/sala.txt
[[ "$(ultima redes/sala.txt sala.bicis.test A)" == NODATA* ]] || falla 'sala tenía que ser NODATA'

echo '== las tres fallas y sus reparaciones'
for f in a b; do [[ "$(ultima redes/falla-$f.txt turnos.bicis.test A)" == SERVFAIL* ]] || falla "falla $f"; done
[[ "$(ultima redes/falla-c.txt turnos.bicis.test A)" == NXDOMAIN* ]] || falla 'falla c'
dice 'la derivación no trajo su dirección' resolver redes/falla-a.txt turnos.bicis.test A
anda() { [[ "$(ultima "$1" turnos.bicis.test A)" == 203.0.113.20* ]] || falla "no anda la reparación $1"; }
sed '/^servidor ns-test/,/^$/s/^  bicis.test. .*/&\n  ns.bicis.test. 86400 A 203.0.113.53/' redes/falla-a.txt > a1; anda a1
# La otra: un nombre de servidor que no esté adentro de bicis.test.
sed '/^servidor ns-test/,/^$/s/^  bicis.test. .*/  bicis.test. 86400 NS dns-bicis.test.\n  dns-bicis.test. 86400 A 203.0.113.53/' redes/falla-a.txt > a2; anda a2
sed 's/^  ns.bicis.test. *86400 *A *198.51.100.53/  ns.bicis.test. 86400 A 203.0.113.53/' redes/falla-b.txt > b1; anda b1
sed 's/^  turno\.bicis/  turnos.bicis/' redes/falla-c.txt > c1; anda c1
# Dos dominios que se mandan uno al otro: termina, y termina en falla.
cat > circulo <<'F'
raíz 192.0.2.53
servidor r 192.0.2.53
 zona . soa 60 minimum 60
 uno.test. 60 NS ns.dos.test.
 dos.test. 60 NS ns.uno.test.
F
[[ "$(ultima circulo www.uno.test A)" == SERVFAIL* ]] || falla 'el círculo no termina en SERVFAIL'

cat > otro.py <<'P'
"""Resuelve un guion por otro camino, sin usar nombres.py: solo datos de la zona y vencimientos."""
import re
import sys
def seg(h): a, b, c = map(int, h.split(":")); return a * 3600 + b * 60 + c
red, guion = open(sys.argv[1]).read(), open(sys.argv[2]).read()
soa = re.findall(r"soa (\d+) minimum (\d+)", red)[-1]
no = min(map(int, soa))
zona = {n + "|" + t: (int(ttl), v) for n, ttl, t, v in re.findall(r"^  (\S+)\.\s+(\d+)\s+(A|AAAA)\s+(\S+)", red.split("servidor ")[-1], re.M)}
memo, vivo = {}, True
for linea in guion.splitlines():
    p, marca = linea.split("#")[0].split(), linea.partition("#")[2].strip()
    if not p: continue
    t = seg(p[0])
    if p[1] == "calla": vivo = False
    elif p[1] == "contesta": vivo = True
    elif p[1] == "cambia": zona[p[3] + "|" + p[5]] = (int(p[4]), p[6])
    else:
        quien, n, tipo = p[1], p[3], p[4]
        vale = [v for k in ((quien, n, tipo), (quien, n, "*")) for v, fin in [memo.get(k, ("", -1))] if t < fin]
        if vale: dicho = vale[0]
        elif not vivo: dicho = "SERVFAIL"
        elif n + "|" + tipo in zona:
            ttl, dicho = zona[n + "|" + tipo]; memo[quien, n, tipo] = (dicho, t + ttl)
        elif any(k.startswith(n + "|") for k in zona):
            dicho = "NODATA"; memo[quien, n, tipo] = (dicho, t + no)
        else:
            dicho = "NXDOMAIN"; memo[quien, n, "*"] = (dicho, t + no)
        if len(sys.argv) > 3 or marca: print((marca + " = " if marca and len(sys.argv) < 4 else "") + dicho)
P

echo '== un día, comparado con otro cálculo'
nombres reloj $B redes/bicis-dia.txt | sed -n 's/^   => \([^ :]*\).*/\1/p' > uno
python3 -I otro.py $B redes/bicis-dia.txt todo > dos
diff uno dos || falla 'el día no coincide'
[[ $(wc -l < uno) -eq 14 ]] || falla 'el día no tiene catorce consultas'

# Un NXDOMAIN guardado vale para todos los tipos de ese nombre; un NODATA, para uno solo.
cat > tipos.txt <<'F'
10:00:00 casa pregunta fichas.bicis.test A
10:00:10 casa pregunta turnos.bicis.test AAAA
10:00:20 cambia ns-bicis fichas.bicis.test 300 AAAA 2001:db8::9
10:00:30 casa pregunta fichas.bicis.test AAAA
10:00:40 casa pregunta turnos.bicis.test A
F
nombres reloj $B tipos.txt | sed -n 's/^   => \([^ ]*\).*/\1/p' > uno
[[ "$(tr '\n' ' ' < uno)" == 'NXDOMAIN NODATA NXDOMAIN 203.0.113.20 ' ]] || falla "tipos: $(cat uno)"

echo '== el plan de la mudanza'
plan() { printf '%s\n' "$@" > p.txt; nombres plan p.txt > salida; }
c() { echo "$1 cambia ns-bicis turnos.bicis.test $2 A 203.0.113.$3"; }
plan "$(c 12:00:00 600 20)" "$(c 17:00:00 600 80)" "$(c 18:00:00 14400 80)" || falla "plan de referencia: $(cat salida)"
plan "$(c 14:00:00 3600 20)" "$(c 17:00:00 14400 80)" || falla "plan justo: $(cat salida)"
plan "$(c 09:30:00 3600 20)" "$(c 13:00:00 60 20)" "$(c 17:40:00 60 80)" "$(c 17:50:00 14400 80)" || falla "plan en pasos: $(cat salida)"
malo() { local frase=$1; shift; if plan "$@"; then falla "aceptó un plan malo: $*"; fi; grep -qF "$frase" salida || falla "faltó «$frase»: $(cat salida)"; }
malo 'justo antes de las 17:00:00 guarda 203.0.113.20 hasta las 21:00:00' "$(c 17:00:00 60 80)" "$(c 18:00:00 14400 80)"
malo 'justo antes de las 14:00:01' "$(c 14:00:01 60 20)" "$(c 17:00:00 14400 80)"
malo 'justo antes de las 17:00:00 guarda 203.0.113.20 hasta las 18:00:01' "$(c 10:00:00 3601 20)" "$(c 17:00:00 14400 80)"
malo 'todavía no atiende' "$(c 12:00:00 60 20)" "$(c 16:30:00 14400 80)"
malo 'tiene que volver a 14400' "$(c 12:00:00 60 20)" "$(c 17:00:00 60 80)"
malo 'sin pasar a la dirección nueva' "$(c 12:00:00 60 20)"
malo 'el trabajo empieza' "$(c 08:00:00 60 20)" "$(c 17:00:00 14400 80)"
malo 'está vacío' '# nada'

echo '== veinte rondas'
for _ in $(seq 20); do
    rm -rf trabajo
    bash preparar.sh > /dev/null
    if bash check.sh > /dev/null; then falla 'aceptó una ronda sin contestar'; fi
    if bash preparar.sh 2> /dev/null; then falla 'pisó una ronda'; fi
    python3 -I otro.py trabajo/red.txt trabajo/guion.txt > trabajo/respuestas.txt
    if bash check.sh > /dev/null; then falla 'aceptó la ronda sin el plan'; fi
    { c 13:15:00 900 20; c 17:20:00 900 80; c 18:30:00 14400 80; } > trabajo/plan.txt
    bash check.sh > salida || falla "la ronda resuelta no pasa: $(cat salida trabajo/*)"
    # La misma respuesta escrita de otra manera también vale.
    tr 'A-Z' 'a-z' < trabajo/respuestas.txt | sed 's/=/ =  /; s/nodata/no data/' > otra && cp otra trabajo/respuestas.txt
    bash check.sh > /dev/null || falla 'rechazó minúsculas o espacios'
    n=$((RANDOM % 8 + 1))
    sed "s/^p$n .*/p$n = 203.0.113.250/" otra > trabajo/respuestas.txt
    if bash check.sh > salida; then falla "aceptó mal p$n"; fi
    grep -qF 'ronda: 7 de 8' salida || falla "tenían que ser 7 de 8: $(cat salida)"
    sed "s/^p$n .*/p$n = no sé/" otra > trabajo/respuestas.txt
    if bash check.sh > salida; then falla 'aceptó una respuesta sin sentido'; fi
    grep -qF "p$n: no se entiende" salida || falla "no avisó que no se entiende: $(cat salida)"
done

echo '== las zonas de BIND dicen lo mismo que redes/bicis.txt'
registros() { awk '$2 ~ /^[0-9]+$/ && $(NF-1) ~ /^(A|NS)$/ { print $1, $2, $(NF-1), $NF }' "$@" | sort -u; }
diff <(registros zonas/*.zone | grep -v '^ns-raiz') <(registros $B) || falla 'las zonas y la red no coinciden'
grep -qxF '$TTL 600' zonas/bicis.zone && grep -q ' SOA .* 120 )$' zonas/bicis.zone || falla 'el SOA de bicis no coincide'

echo '== laboratorio.sh, sin correrlo de verdad'
bash -n laboratorio.sh
mkdir falso
cat > falso/ip <<'F'
#!/usr/bin/env bash
echo "ip $*" >> "$REGISTRO"
case "$1 $2" in
    'netns list') cat "$NETNS" ;;
    'netns add') echo "$3" >> "$NETNS" ;;
    'netns del') grep -vxF "$3" "$NETNS" > "$NETNS.n"; mv "$NETNS.n" "$NETNS" ;;
    'netns exec')
        if [[ -n "${FALLAR:-}" && "$4" == "$FALLAR" ]]; then exit 1; fi
        if [[ "$4" == named ]]; then echo "$PID_FALSO" > "$(dirname "${@: -1}")/pid"; fi
        if [[ "$4" == dig && "$7" != "${MUDO:-}" ]]; then
            # Cada consulta baja el TTL, salvo que se pida lo contrario.
            if [[ -z "${TTL_FIJO:-}" ]]; then echo x >> "$REGISTRO.dig"; fi
            echo ";; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 1"
            echo "$8 $((86400 - $(wc -l < "$REGISTRO.dig"))) IN $9 203.0.113.53"
        fi ;;
esac
exit 0
F
printf '#!/bin/sh\necho 0\n' > falso/id
printf '#!/bin/sh\necho Linux\n' > falso/uname
printf '#!/bin/sh\nexit 0\n' | tee falso/chown > falso/sleep
chmod +x falso/*
export REGISTRO=$tmp/registro NETNS=$tmp/netns DIR_LAB=$tmp/bind/rd11
mkdir bind
: > "$REGISTRO.dig"
sleep 60 > /dev/null 2>&1 &
export PID_FALSO=$!
echo otra-red > "$NETNS"
con_falso() { PATH="$tmp/falso:$PATH" bash laboratorio.sh "$@" > /dev/null; }
con_falso armar; con_falso armar
[[ "$(cat "$NETNS")" == $'otra-red\nrd11' ]] || falla 'armar dos veces no deja un solo rd11'
grep -qF -- '--server=/bicis.test/203.0.113.53@10.11.0.53' "$REGISTRO" || falla 'dnsmasq no pregunta desde su dirección'
grep -qF 'recursion yes; allow-recursion { 10.11.0.53; };' "$DIR_LAB/bicis/named.conf" || falla 'bicis no le ofrece recursión a dnsmasq'
for z in raiz test; do grep -qxF '    recursion no;' "$DIR_LAB/$z/named.conf" || falla "$z ofrece recursión"; done
if grep ' dig ' "$REGISTRO" | grep -qF turnos; then falla 'armar deja una copia de turnos'; fi
# Avisa si el TTL no baja, y deja los tres servidores armados.
armado() { PATH="$tmp/falso:$PATH" bash laboratorio.sh armar 2>&1; }
[[ "$(armado)" == *'guarda copias: el TTL de ns.bicis.test bajó de '*Armado.* ]] || falla "armar no comprobó el TTL: $(armado)"
[[ "$(TTL_FIJO=1 armado)" == *'no está guardando copias'*Armado.* ]] || falla 'armar no avisa si el TTL no baja'
con_falso callar; con_falso contestar; con_falso cambiar 203.0.113.80
# El que hace de servidor es un sleep: la señal de releer la zona lo termina.
salio=0; wait "$PID_FALSO" 2> /dev/null || salio=$?
[[ $salio -eq 129 ]] || falla "cambiar tenía que mandar HUP y sleep salió con $salio"
grep -qE '^turnos.bicis.test. 300 IN A 203.0.113.80$' "$DIR_LAB/bicis/zona" || falla 'cambiar no cambió la zona'
grep -qF '( 2 3600' "$DIR_LAB/bicis/zona" || falla 'cambiar no subió el número de serie'
for mala in 8.8 203.0.113.0 203.0.113.255 203.0.113.999 203.0.113.08; do
    if con_falso cambiar "$mala" 2> /dev/null; then falla "cambiar aceptó $mala"; fi
done
con_falso borrar; con_falso borrar
[[ "$(cat "$NETNS")" == otra-red && ! -e "$DIR_LAB" ]] || falla 'borrar dejó algo o tocó algo ajeno'
if con_falso callar 2> /dev/null; then falla 'callar sin armar no avisa'; fi
ajenas=$(grep -vE '^ip (netns list|(-n|netns (add|del|exec|pids)) rd11( |$))' "$REGISTRO" || true)
[[ -z "$ajenas" ]] || falla "hay una orden de ip fuera de rd11: $ajenas"
for f in named dnsmasq; do
    if FALLAR=$f con_falso armar 2> /dev/null; then falla "armar no avisa si falla $f"; fi
    [[ "$(cat "$NETNS")" == otra-red && ! -e "$DIR_LAB" ]] || falla "armar cortado en $f dejó restos"
done
for s in 192.0.2.53 198.51.100.53 203.0.113.53 10.11.0.53; do
    if MUDO=@$s con_falso armar 2> salida; then falla "armar no avisa si $s no contesta"; fi
    grep -qF "$s no contesta" salida || falla "armar no dice que $s no contesta: $(cat salida)"
    [[ "$(cat "$NETNS")" == otra-red && ! -e "$DIR_LAB" ]] || falla "armar con $s mudo dejó restos"
done
echo 'Todo bien.'
