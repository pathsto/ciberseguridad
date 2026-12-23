#!/usr/bin/env bash
# Revisa tu archivo de servicio. Sin argumentos lee /etc/pam.d/practica-pam. No cambia nada.
set -euo pipefail
python3 -B "$(dirname "$0")/check.py" "$@"
