#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica de punta a punta, desde el entorno
# virtual. Baja de PyPI lo que dice requirements.txt; el resto pasa en tu máquina y en
# carpetas temporales, que se borran al salir. Usa los puertos 8141, 8142 y 8149.
# Una de las pruebas saca «host» a propósito: durante un momento, el servidor contesta
# también por la dirección de la red.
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
if bash check.sh; then falla 'pasó sin Flask'; fi

echo '== el entorno virtual'
python3 -m venv "$TRABAJO/cooperativa/.venv"
python=$TRABAJO/cooperativa/.venv/bin/python
"$python" -m pip install --disable-pip-version-check -r "$TRABAJO/cooperativa/requirements.txt"
"$python" -m pip check

echo '== la versión inicial, sin resolver'
if bash check.sh > "$tmp/salida"; then falla 'la versión inicial pasó'; fi
cat "$tmp/salida"
[[ $(grep -c '^falta' "$tmp/salida") -eq 7 ]] || falla 'la versión inicial tiene que fallar en las siete partes'

echo '== la solución publicada, en los dos idiomas'
export TRABAJO=$tmp/en
bash preparar.sh en
if "$python" laboratorio.py revisar > "$tmp/salida"; then falla 'la versión inicial en inglés pasó'; fi
cat "$tmp/salida"
grep -q 'Not yet.' "$tmp/salida" || falla 'el aviso no salió en inglés'
"$python" mantenimiento.py resolver en
"$python" laboratorio.py revisar
export TRABAJO=$tmp/trabajo
"$python" mantenimiento.py resolver es
bash check.sh

# Las que levantan servidores comparten puertos y van de a una. Las demás corren a la vez.
# Todas informan, aunque falle alguna.
partes=(lecturas huerta error variantes 'salidas es' 'salidas en' 'readme es' 'readme en' navegador)
correr() {
    # shellcheck disable=SC2086
    if "$python" mantenimiento.py $1 > "$tmp/parte-$1" 2>&1; then touch "$tmp/bien-$1"; fi
}
for parte in "${partes[@]:0:4}"; do correr "$parte" & done
for parte in "${partes[@]:4}"; do correr "$parte"; done
wait
mal=()
for parte in "${partes[@]}"; do
    echo "== $parte"
    cat "$tmp/parte-$parte"
    [[ -f "$tmp/bien-$parte" ]] || mal+=("$parte")
done
[[ ${#mal[@]} -eq 0 ]] || falla "${mal[*]}"
echo '== todo bien'
