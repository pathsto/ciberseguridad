#!/usr/bin/env bash
# Compara trabajo/linea.txt con los registros que hay en trabajo/. Solo lee.
set -euo pipefail
cd "$(dirname "$0")"
[[ -f trabajo/linea.txt ]] || { echo 'Falta trabajo/linea.txt. Empezá con: bash preparar.sh' >&2; exit 2; }
for archivo in journal.jsonl audit.log planilla.txt; do
    [[ -s trabajo/$archivo ]] || { echo "Falta trabajo/$archivo. En tu máquina virtual: sudo bash recolectar.sh" >&2; exit 2; }
done
exec python3 -B revisar.py trabajo
