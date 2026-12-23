#!/usr/bin/env bash
# Prueba el laboratorio de punta a punta en una carpeta temporal.
set -euo pipefail
lab=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }

cp "$lab"/*.sh "$lab"/tramas.py "$tmp"/
cd "$tmp"

echo '1. Medidas, checksums y rechazos'
python3 -I tramas.py probar

echo '2. La captura guardada es la que arma el programa'
python3 -I tramas.py clase clase
cmp clase/tramas.txt "$lab/clase/tramas.txt"
cmp clase/captura.pcap "$lab/clase/captura.pcap"

echo '3. Una ronda como la de quien estudia'
if bash check.sh >/dev/null 2>&1; then falla 'check.sh aceptó una ronda que no existe'; fi
bash preparar.sh 1 >/dev/null
if bash check.sh >/dev/null; then falla 'check.sh aceptó la plantilla sin completar'; fi
if bash preparar.sh 2 >/dev/null 2>&1; then falla 'preparar.sh pisó una ronda empezada'; fi
# Medidas de la ronda 1, sacadas a mano de trabajo/tramas.txt.
cat > trabajo/respuestas.txt <<'FIN'
1 14 24 8 21 0 46
2 14 20 8 2 16 42
3 14 20 20 0 6 -
4 14 20 20 43 0 54
FIN
bash check.sh
sed 's/^\([0-9]\) 14 20 20 0 6 -$/\1 14 20 20 6 0 54/' trabajo/respuestas.txt > trampa
if cmp -s trampa trabajo/respuestas.txt; then falla 'la ronda 1 no tiene la trama sin datos'; fi
mv trampa trabajo/respuestas.txt
if bash check.sh; then falla 'check.sh aceptó el relleno como datos'; fi

echo '4. Contraste con tcpdump'
if command -v tcpdump >/dev/null; then
    tcpdump --version 2>&1 | head -n 1
    tcpdump -nn -t -xx -r "$lab/clase/captura.pcap" 2>/dev/null | grep '0x' | tr -d ' \t' > bytes-tcpdump
    grep '0x' "$lab/clase/tramas.txt" | tr -d ' \t' > bytes-programa
    cmp bytes-tcpdump bytes-programa
    tcpdump -nn -t -v -r "$lab/clase/captura.pcap" 2>/dev/null > lectura
    if grep -Ei 'bad|incorrect|truncated|\[\|' lectura; then falla 'tcpdump encontró un problema'; fi
    echo 'Los bytes son los mismos y tcpdump no señala errores.'
else
    echo 'No hay tcpdump: este contraste no se hizo.'
fi
echo 'Laboratorio probado.'
