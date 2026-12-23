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

# Las partes no dependen una de otra: corren a la vez, cada una con su puerto, y todas
# informan aunque falle alguna. «variantes» ya reparte su trabajo, así que va sola al final.
partes=(etapas caso lecturas error "salidas $puerto" "navegador $((puerto + 1))")
procesos=() mal=()
for i in "${!partes[@]}"; do
    # shellcheck disable=SC2086
    "$python" mantenimiento.py ${partes[i]} > "$tmp/parte-$i" 2>&1 & procesos+=($!)
done
for i in "${!partes[@]}"; do
    wait "${procesos[i]}" || mal+=("${partes[i]}")
    echo "== ${partes[i]}"
    cat "$tmp/parte-$i"
done
echo '== variantes'
"$python" mantenimiento.py variantes || mal+=(variantes)
[[ ${#mal[@]} -eq 0 ]] || falla "${mal[*]}"
echo '== todo bien'
