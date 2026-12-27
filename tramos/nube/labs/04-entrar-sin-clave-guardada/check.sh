#!/bin/sh
# Revisa tu carpeta. Uso: sh check.sh CARPETA [tabla|mia]
exec python3 -B "$(dirname -- "$0")/comprobar.py" "$@"
