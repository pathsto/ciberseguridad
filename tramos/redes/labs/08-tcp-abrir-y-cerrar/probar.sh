#!/usr/bin/env bash
# Mantenimiento: comprueba el programa que calcula, las cuentas de la clase, los
# dos comprobadores y, en 127.0.0.1, las salidas que publica la solución.
set -euo pipefail
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
cp -R "$lab" "$tmp/lab"
cd "$tmp/lab"
rm -rf trabajo

echo '== cuentas y recorridos'
python3 -I probar.py cuentas "$lab"

echo '== veinte rondas'
for _ in $(seq 20); do
    rm -rf trabajo
    bash preparar.sh > /dev/null
    if bash check.sh > /dev/null 2>&1; then falla 'aceptó una ronda sin contestar'; fi
    if bash preparar.sh 2> /dev/null; then falla 'pisó una ronda'; fi
    python3 -I probar.py resolver "$lab"
    bash check.sh > /dev/null || falla "la ronda resuelta no pasa: $(cat trabajo/*)"
    cp trabajo/respuestas.txt buenas
    # Un número corrido en uno: el error de olvidarse del SYN o del FIN.
    awk -F' = ' '/^2\.ack/ {print $1 " = " $2 - 1; next} {print}' buenas > trabajo/respuestas.txt
    if bash check.sh > /dev/null 2>&1; then falla 'aceptó un acuse sin contar el SYN'; fi
    sed 's/^time-wait = .*/time-wait = los dos/' buenas > trabajo/respuestas.txt
    if bash check.sh > /dev/null 2>&1; then falla 'aceptó un TIME-WAIT equivocado'; fi
done
# Mayúsculas y separadores de miles valen.
awk -F' = ' '/^time-wait/ {print $1 " = " toupper($2); next}
    /^[0-9]/ {n = $2; print $1 "=" int(n / 1000) "." substr(n, length(n) - 2); next} {print}' buenas > trabajo/respuestas.txt
bash check.sh > /dev/null || falla "no aceptó otra forma de escribir lo mismo: $(cat trabajo/respuestas.txt)"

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
con_falso() { PATH="$tmp/lab/falso:$PATH" bash laboratorio.sh "$@" > /dev/null; }
con_falso armar; con_falso armar; con_falso ver
[[ $(wc -l < "$NETNS") -eq 4 ]] || falla 'armar dos veces no deja tres equipos y el ajeno'
con_falso borrar; con_falso borrar
[[ $(cat "$NETNS") == otra-red ]] || falla 'borrar tocó algo ajeno'
ajenas=$(grep -vxF 'netns list' "$REGISTRO" | grep -vE '^(-n|netns (add|del|exec)) rd8-(estudio|r1|fonoteca)( |$)' || true)
[[ -z "$ajenas" ]] || falla "hay una orden de ip fuera de los tres namespaces: $ajenas"
if FALLAR=1 con_falso armar 2> /dev/null; then falla 'armar no avisa si se corta'; fi
[[ $(cat "$NETNS") == otra-red ]] || falla 'armar cortado a medias dejó restos'

echo '== conexiones reales en 127.0.0.1'
python3 -I probar.py observar "$lab"
echo 'Todo bien.'
