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

# Estas partes no dependen entre sí: corren a la vez y se informan todas, también si una falla.
partes=(lecturas afirmaciones caso preguntas variantes)
for parte in "${partes[@]}"; do
    { "$python" -u mantenimiento.py "$parte" > "$tmp/$parte.txt" 2>&1; echo $? > "$tmp/$parte.sale"; } &
done
wait
mal=()
for parte in "${partes[@]}"; do
    echo "== $parte"
    cat "$tmp/$parte.txt"
    [[ $(cat "$tmp/$parte.sale") == 0 ]] || mal+=("$parte")
done
# Estas dos usan el mismo puerto: van de a una.
for parte in navegador salidas; do
    echo "== $parte"
    "$python" -u mantenimiento.py "$parte" "$puerto" || mal+=("$parte")
done
[[ ${#mal[@]} == 0 ]] || falla "partes con fallas: ${mal[*]}"

echo '== en inglés'
export TRABAJO=$tmp/en
bash preparar.sh en
if "$tmp/trabajo/.venv/bin/python" laboratorio.py revisar > "$tmp/salida"; then falla 'la versión inicial en inglés pasó'; fi
cat "$tmp/salida"
grep -q 'Not yet.' "$tmp/salida" || falla 'el aviso no salió en inglés'
echo '== todo bien'
