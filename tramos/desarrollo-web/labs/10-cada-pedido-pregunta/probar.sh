#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica de punta a punta, desde el entorno
# virtual. Baja de PyPI lo que dice requirements.txt; el resto pasa en 127.0.0.1 y en
# carpetas temporales, que se borran al salir.
set -euo pipefail
cd "$(dirname "$0")"
puerto=${PUERTO:-8101}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
export TRABAJO=$tmp/trabajo PYTHONDONTWRITEBYTECODE=1

python3 --version
echo '== preparar'
bash preparar.sh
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
export TRABAJO=$tmp/en
bash preparar.sh en
if "$python" laboratorio.py revisar > "$tmp/salida"; then falla 'la versión inicial en inglés pasó'; fi
cat "$tmp/salida"
grep -q 'Not yet.' "$tmp/salida" || falla 'el aviso no salió en inglés'
"$python" mantenimiento.py resolver solucion-practica.en.md
"$python" laboratorio.py revisar
export TRABAJO=$tmp/trabajo
"$python" mantenimiento.py resolver solucion-practica.md
bash check.sh

# Cada parte corre aunque falle otra: así una corrida muestra todo lo que hay que corregir.
mal=()
for parte in etapas caso variantes "salidas $puerto" "navegador $puerto"; do
    echo "== $parte"
    # shellcheck disable=SC2086
    "$python" mantenimiento.py $parte || mal+=("$parte")
done
[[ ${#mal[@]} -eq 0 ]] || falla "${mal[*]}"
echo '== todo bien'
