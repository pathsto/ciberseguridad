#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica de punta a punta, desde el entorno
# virtual. Baja de PyPI lo que dice requirements.txt; el resto pasa en 127.0.0.1 y en
# una carpeta temporal, que se borra al salir.
set -euo pipefail
cd "$(dirname "$0")"
puerto=${PUERTO:-8066}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
export TRABAJO=$tmp/trabajo PYTHONDONTWRITEBYTECODE=1

python3 --version
git --version
echo '== preparar'
bash preparar.sh
if bash preparar.sh; then falla 'pisó una carpeta empezada'; fi
[[ -z $(git -C "$TRABAJO" status --porcelain) ]] || falla 'la copia no quedó limpia'

echo '== el entorno virtual'
python3 -m venv "$TRABAJO/.venv"
python=$TRABAJO/.venv/bin/python
if bash check.sh > "$tmp/salida"; then falla 'pasó sin Flask'; fi
cat "$tmp/salida"
"$python" -m pip install --disable-pip-version-check -r "$TRABAJO/requirements.txt"
"$python" -m pip check

echo '== la versión inicial, sin resolver'
if bash check.sh > "$tmp/salida"; then falla 'la versión inicial pasó'; fi
cat "$tmp/salida"

echo '== los textos'
for parte in lecturas horno huerta preguntas; do
    "$python" mantenimiento.py "$parte"
done

mal=()
echo '== la práctica, con lo que publica la solución'
"$python" mantenimiento.py practica || mal+=(practica)
echo '== en la carpeta limpia, con el servidor'
"$python" mantenimiento.py servidor "$puerto" || mal+=(servidor)
echo '== versiones válidas e inválidas'
"$python" mantenimiento.py variantes || mal+=(variantes)
[[ ${#mal[@]} == 0 ]] || falla "partes con fallas: ${mal[*]}"

echo '== en inglés'
export TRABAJO=$tmp/en
bash preparar.sh en
if "$python" laboratorio.py revisar > "$tmp/salida"; then falla 'la versión inicial en inglés pasó'; fi
cat "$tmp/salida"
grep -q 'Not yet.' "$tmp/salida" || falla 'el aviso no salió en inglés'
"$python" mantenimiento.py resolver .en.md
"$python" laboratorio.py revisar
echo '== todo bien'
