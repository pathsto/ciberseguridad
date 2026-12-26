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

# Lo que no depende entre sí corre a la vez, con la salida en su archivo, y se muestra en orden.
partes=() numeros=() mal=()
lanzar() { local nombre=$1; shift; partes+=("$nombre"); "$@" > "$tmp/$nombre.txt" 2>&1 & numeros+=($!); }
juntar() {
    local i
    for i in "${!partes[@]}"; do
        wait "${numeros[i]}" || mal+=("${partes[i]}")
        echo "== ${partes[i]}"
        cat "$tmp/${partes[i]}.txt"
    done
    partes=() numeros=()
}
en_ingles() {
    set -e
    export TRABAJO=$tmp/en
    bash preparar.sh en
    if "$python" laboratorio.py revisar > "$tmp/inicial-en"; then falla 'la versión inicial en inglés pasó'; fi
    cat "$tmp/inicial-en"
    grep -q 'Not yet.' "$tmp/inicial-en" || falla 'el aviso no salió en inglés'
    "$python" mantenimiento.py resolver .en.md
    "$python" laboratorio.py revisar
}

for parte in lecturas horno huerta preguntas; do
    lanzar "$parte" "$python" mantenimiento.py "$parte"
done
lanzar practica "$python" mantenimiento.py practica
lanzar en-ingles en_ingles
juntar

# Estas dos parten de la práctica resuelta, y trabajan en copias.
lanzar servidor "$python" mantenimiento.py servidor "$puerto"
lanzar variantes "$python" mantenimiento.py variantes
juntar
[[ ${#mal[@]} == 0 ]] || falla "partes con fallas: ${mal[*]}"
echo '== todo bien'
