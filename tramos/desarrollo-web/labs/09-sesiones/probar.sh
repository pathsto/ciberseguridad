#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica de punta a punta, desde el entorno
# virtual. Baja de PyPI lo que dice requirements.txt; el resto pasa en 127.0.0.1 y en
# una carpeta temporal, que se borra al salir.
set -euo pipefail
cd "$(dirname "$0")"
puerto=${PUERTO:-8091}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
export TRABAJO=$tmp/trabajo PYTHONDONTWRITEBYTECODE=1

python3 --version
echo '== preparar'
bash preparar.sh
# Los archivos en inglés son el mismo programa: cambian los comentarios y los avisos.
sin_textos() {
    python3 - "$1" <<'PY'
import ast, sys
arbol = ast.parse(open(sys.argv[1], encoding="utf-8").read())
for nodo in ast.walk(arbol):
    if isinstance(nodo, (ast.Module, ast.FunctionDef, ast.ClassDef)) and ast.get_docstring(nodo):
        nodo.body[0].value.value = ""
    if isinstance(nodo, ast.Call) and getattr(nodo.func, "id", getattr(nodo.func, "attr", "")) in ("NotImplementedError", "fail"):
        nodo.args = []
print(ast.dump(arbol))
PY
}
for archivo in inicial/en/*.py; do
    cmp <(sin_textos "$archivo") <(sin_textos "inicial/${archivo##*/}") || falla "$archivo no es el mismo programa"
done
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
for idioma in en es; do
    mv "$TRABAJO/.venv" "$tmp/venv"
    rm -rf "$TRABAJO"
    bash preparar.sh "$idioma"
    mv "$tmp/venv" "$TRABAJO/.venv"
    "$python" mantenimiento.py resolver "solucion-practica$([[ $idioma == es ]] || echo .en).md"
    bash check.sh
done

echo '== versiones válidas e inválidas'
"$python" mantenimiento.py variantes
echo '== los textos'
"$python" mantenimiento.py lecturas
"$python" mantenimiento.py caso
"$python" mantenimiento.py preguntas
echo '== con navegador'
"$python" mantenimiento.py navegador "$puerto"
echo '== las salidas publicadas'
"$python" mantenimiento.py salidas "$puerto"

echo '== en inglés'
export TRABAJO=$tmp/en
bash preparar.sh en
if "$python" laboratorio.py revisar > "$tmp/salida"; then falla 'la versión inicial en inglés pasó'; fi
cat "$tmp/salida"
grep -q 'Not yet.' "$tmp/salida" || falla 'el aviso no salió en inglés'
echo '== todo bien'
