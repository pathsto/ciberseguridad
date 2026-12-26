#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica de punta a punta. Baja de PyPI lo que
# dice requirements.txt, para la parte 4; el resto pasa en una carpeta temporal, que se
# borra al salir. No levanta ningún servidor.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
export PYTHONDONTWRITEBYTECODE=1

python3 --version
echo '== preparar'
TRABAJO=$tmp/es bash preparar.sh
TRABAJO=$tmp/en bash preparar.sh en
if TRABAJO=$tmp/es bash preparar.sh 2>/dev/null; then falla 'pisó una carpeta empezada'; fi
sin_textos() { sed -e 's/#.*//' -e '/^"""/,/^"""/d' -e 's/""".*"""//' -e 's/Error(.*/Error/' -e 's/exit(.*/exit/' "$1"; }
cmp <(sin_textos inicial/migrar.py) <(sin_textos inicial/en/migrar.py) || falla 'los dos migrar.py no son el mismo programa'

echo '== la versión inicial, sin resolver'
for idioma in es en; do
    if TRABAJO=$tmp/$idioma bash check.sh > "$tmp/salida" 2>&1; then falla "la versión inicial en $idioma pasó"; fi
    cat "$tmp/salida"
done
grep -q 'Not yet.' "$tmp/salida" || falla 'el aviso no salió en inglés'

echo '== la solución publicada, en los dos idiomas'
TRABAJO=$tmp/es python3 mantenimiento.py resolver solucion-practica.md
TRABAJO=$tmp/en python3 mantenimiento.py resolver solucion-practica.en.md
TRABAJO=$tmp/es bash check.sh
TRABAJO=$tmp/en bash check.sh

echo '== el entorno virtual'
python3 -m venv "$tmp/es/.venv"
python=$tmp/es/.venv/bin/python
if TRABAJO=$tmp/es "$python" mantenimiento.py salidas .md > /dev/null 2>&1; then falla 'la parte 4 pasó sin Flask'; fi
"$python" -m pip install --disable-pip-version-check -r "$tmp/es/requirements.txt"
"$python" -m pip check

# Estas partes no dependen entre sí: corren a la vez y se informan todas, también si una falla.
partes=('es lecturas' 'es caso' 'es preguntas' 'es variantes' 'es salidas .md' 'en salidas .en.md')
for i in "${!partes[@]}"; do
    read -r idioma orden <<< "${partes[i]}"
    # shellcheck disable=SC2086 # la orden lleva su argumento
    { TRABAJO=$tmp/$idioma "$python" -u mantenimiento.py $orden > "$tmp/parte-$i.txt" 2>&1; echo $? > "$tmp/parte-$i.sale"; } &
done
wait
mal=()
for i in "${!partes[@]}"; do
    echo "== ${partes[i]}"
    cat "$tmp/parte-$i.txt"
    [[ $(cat "$tmp/parte-$i.sale") == 0 ]] || mal+=("${partes[i]}")
done
[[ ${#mal[@]} == 0 ]] || falla "partes con fallas: ${mal[*]}"
echo '== todo bien'
