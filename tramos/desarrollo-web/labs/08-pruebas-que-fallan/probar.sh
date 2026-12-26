#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica de punta a punta, desde el entorno
# virtual. Baja de PyPI lo que dice requirements.txt; el resto pasa en una carpeta
# temporal, que se borra al salir.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
export TRABAJO=$tmp/trabajo PYTHONDONTWRITEBYTECODE=1

python3 --version
echo '== preparar'
bash preparar.sh
cmp <(sed 's/#.*//; s/""".*"""//' inicial/test_arreglos.py) <(sed 's/#.*//; s/""".*"""//' inicial/test_arreglos.en.py) \
    || falla 'test_arreglos.py y test_arreglos.en.py no son el mismo programa'
if bash preparar.sh; then falla 'pisó una carpeta empezada'; fi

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
"$python" mantenimiento.py lecturas
"$python" mantenimiento.py notas
"$python" mantenimiento.py taller
"$python" mantenimiento.py preguntas
echo '== la práctica, con las pruebas publicadas'
"$python" mantenimiento.py resolver solucion-practica.en.md
bash check.sh
"$python" mantenimiento.py practica
echo '== versiones válidas e inválidas'
"$python" mantenimiento.py variantes

echo '== en inglés'
export TRABAJO=$tmp/en
bash preparar.sh en
if "$python" laboratorio.py revisar > "$tmp/salida"; then falla 'la versión inicial en inglés pasó'; fi
cat "$tmp/salida"
grep -q 'Not yet.' "$tmp/salida" || falla 'el aviso no salió en inglés'
echo '== todo bien'
