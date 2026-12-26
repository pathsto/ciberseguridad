#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica de punta a punta. Baja paquetes de PyPI;
# el resto pasa en una carpeta temporal, que se borra al salir. No levanta servidores.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
export TRABAJO=$tmp/trabajo PYTHONDONTWRITEBYTECODE=1

python3 --version
git --version
echo '== preparar'
bash preparar.sh
if bash preparar.sh; then falla 'pisó una carpeta empezada'; fi
if bash check.sh; then falla 'pasó sin entorno'; fi

echo '== la práctica, los textos y el revisor'
python3 -u mantenimiento.py "$tmp"

echo '== en inglés'
export TRABAJO=$tmp/en
bash preparar.sh en
if "$tmp/trabajo/venv-3/bin/python" laboratorio.py revisar > "$tmp/salida"; then falla 'la versión inicial en inglés pasó'; fi
cat "$tmp/salida"
grep -q 'Not yet.' "$tmp/salida" || falla 'el aviso no salió en inglés'
echo '== todo bien'
