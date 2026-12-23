#!/usr/bin/env bash
# Pasa una regla por las capturas con Suricata, que lee archivos y no escucha la red.
# Uso: bash correr.sh REGLA.rules CARPETA_NUEVA [CAPTURA.pcap...]
set -euo pipefail
[[ $# -ge 2 ]] || { echo 'Uso: bash correr.sh REGLA.rules CARPETA_NUEVA [CAPTURA.pcap...]' >&2; exit 1; }
regla=$1
salida=$2
shift 2
lab=$(cd "$(dirname "$0")" && pwd)
[[ $# -gt 0 ]] || set -- "$lab"/datos/captura-*.pcap
[[ -f $regla ]] || { echo "No encuentro la regla $regla." >&2; exit 1; }
command -v suricata > /dev/null || { echo 'Suricata no está en esta máquina. Seguí la vía sin máquina virtual.' >&2; exit 3; }
[[ ! -e $salida ]] || { echo "Ya existe $salida. Cambiale el nombre o elegí otra carpeta." >&2; exit 1; }
mkdir -p "$salida"
if ! suricata -T -S "$regla" -l "$salida" > "$salida/prueba.txt" 2>&1; then
    cat "$salida/prueba.txt" >&2
    echo "Suricata no pudo leer $regla. El motivo está arriba." >&2
    exit 1
fi
for captura in "$@"; do
    nombre=$(basename "$captura" .pcap)
    mkdir "$salida/$nombre"
    suricata -r "$captura" -S "$regla" -l "$salida/$nombre" > "$salida/$nombre/pantalla.txt" 2>&1 \
        || { cat "$salida/$nombre/pantalla.txt" >&2; exit 1; }
done
python3 -B "$lab/leer.py" avisos "$salida"
