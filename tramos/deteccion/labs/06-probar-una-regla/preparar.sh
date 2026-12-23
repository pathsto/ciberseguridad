#!/usr/bin/env bash
# Arma trabajo/ con los archivos para completar. Uso: bash preparar.sh
set -euo pipefail
cd "$(dirname "$0")"
if [[ -e trabajo ]]; then
    echo "Ya hay una carpeta trabajo/. Para empezar de nuevo, cambiale el nombre." >&2
    exit 1
fi
cp -R inicial trabajo
echo "Listo: tus archivos están en trabajo/"
