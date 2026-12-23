#!/usr/bin/env bash
# Para quien mantiene la clase: prueba todo en una carpeta temporal, sin sudo, sin red y sin Suricata.
set -euo pipefail
cd "$(dirname "$0")"
tramo=$(cd ../.. && pwd) # lee clases/15-monitoreo-que-avisa
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1
uname -sm
python3 --version
echo '== los archivos de calesitas/ salen de capturas.py'
python3 capturas.py "$tmp/calesitas"
(cd "$tmp/calesitas" && find . -type f) | while read -r archivo; do cmp "$tmp/calesitas/$archivo" "calesitas/$archivo"; done
rm -rf "$tmp/calesitas"
cp -R ./*.py ./*.sh calesitas propia plantillas "$tmp"
cd "$tmp"
echo '== preparar.sh'
bash preparar.sh 5
if bash preparar.sh 5 2> /dev/null; then echo 'FALLA: pisó un trabajo que ya estaba' >&2; exit 1; fi
echo '== red.sh no hace nada sin permiso ni con una orden mal escrita'
for orden in '' 'romper' 'ronda x serv0'; do
    # shellcheck disable=SC2086
    if bash red.sh $orden > /dev/null 2>&1; then echo "FALLA: aceptó «$orden»" >&2; exit 1; fi
done
if [[ $(id -u) != 0 ]] && bash red.sh armar > /dev/null 2>&1; then echo 'FALLA: armó la red sin sudo' >&2; exit 1; fi
python3 probar.py "$tramo"
echo 'Todo bien.'
