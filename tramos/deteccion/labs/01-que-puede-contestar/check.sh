#!/usr/bin/env bash
# Compara lo que anotaste con lo que hay en las bases. Uso: bash check.sh [semana|otra]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
que=${1:-todo}
if [[ $que != semana && $que != otra && $que != todo ]]; then
    echo "Uso: bash check.sh, bash check.sh semana o bash check.sh otra" >&2
    exit 1
fi
if [[ ! -f $destino/semana.db ]]; then
    echo "No encuentro $destino/semana.db. Empezá con: bash preparar.sh" >&2
    exit 1
fi
python3 -B revisar.py "$que" "$destino"
