#!/usr/bin/env bash
# Arma trabajo/, con los registros y tus archivos. Uso: bash preparar.sh [NUMERO]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
numero=${1:-$(od -An -N2 -tu2 /dev/urandom | tr -d ' ')}
if [[ ! $numero =~ ^[0-9]{1,9}$ ]]; then
    echo "El número de ronda va con cifras, por ejemplo: bash preparar.sh 3" >&2
    exit 1
fi
if [[ -e $destino ]]; then
    echo "Ya existe $destino. Para empezar de nuevo, cambiale el nombre a esa carpeta." >&2
    exit 1
fi
mkdir "$destino"
python3 -B armar.py "$destino" "$((10#$numero))"
for n in 1 2 3; do
    mkdir "$destino/alerta-$n"
    cp "plantillas/consultas-$n.sql" "$destino/alerta-$n/consultas.sql"
    cp plantillas/tabla.csv plantillas/cierre.txt "$destino/alerta-$n/"
done
echo "$((10#$numero))" > "$destino/numero.txt"
echo "Listo: $destino/ tiene los registros y una carpeta por alerta. La tercera es la ronda $((10#$numero))."
