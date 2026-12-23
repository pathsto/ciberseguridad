#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica de punta a punta, desde el entorno
# virtual. Baja de PyPI lo que dice requirements.txt; el resto pasa en 127.0.0.1 y en
# una carpeta temporal, que se borra al salir.
set -euo pipefail
cd "$(dirname "$0")"
puerto=${PUERTO:-8061}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
export TRABAJO=$tmp/trabajo PYTHONDONTWRITEBYTECODE=1

python3 --version
echo '== preparar'
bash preparar.sh
sin_textos() { sed -e 's/#.*//' -e 's/""".*"""//' -e 's/NotImplementedError(.*/NotImplementedError/' "$1"; }
cmp <(sin_textos inicial/base.py) <(sin_textos inicial/base.en.py) || falla 'base.py y base.en.py no son el mismo programa'
if bash preparar.sh 2>/dev/null; then falla 'pisó una carpeta empezada'; fi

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

echo '== la solución publicada, en los dos idiomas'
"$python" mantenimiento.py resolver solucion-practica.en.md
bash check.sh
"$python" mantenimiento.py resolver solucion-practica.md
bash check.sh

echo '== los textos'
"$python" mantenimiento.py lecturas
"$python" mantenimiento.py afirmaciones
"$python" mantenimiento.py caso
"$python" mantenimiento.py preguntas
echo '== versiones válidas e inválidas'
"$python" mantenimiento.py variantes
echo '== con navegador'
"$python" mantenimiento.py navegador "$puerto"
echo '== las salidas publicadas'
"$python" mantenimiento.py salidas "$puerto"

echo '== en inglés'
export TRABAJO=$tmp/en
bash preparar.sh en
if "$tmp/trabajo/.venv/bin/python" laboratorio.py revisar > "$tmp/salida"; then falla 'la versión inicial en inglés pasó'; fi
cat "$tmp/salida"
grep -q 'Not yet.' "$tmp/salida" || falla 'el aviso no salió en inglés'
echo '== todo bien'
