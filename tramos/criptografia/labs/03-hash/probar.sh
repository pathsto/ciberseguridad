#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta en una carpeta temporal.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
# tiene ARCHIVO TEXTO: el archivo contiene ese texto, tal cual.
tiene() { grep -qF -- "$2" "$1" || { cat "$1" >&2; falla "falta «$2»"; }; }
if ! command -v sha256sum > /dev/null; then
    sha256sum() { shasum -a 256 "$@"; }
fi
# control LISTA SALIDA_ESPERADA: corre sha256sum -c y mira cómo sale.
control() {
    local dio=0
    echo "\$ sha256sum -c $1"
    sha256sum -c "$1" > "$tmp/caso" 2>&1 || dio=$?
    cat "$tmp/caso"
    [[ $dio == "$2" ]] || falla "salió con $dio y se esperaba $2"
}

uname -sm
python3 --version
cp huella.py intentos.py resuelto.py preparar.sh check.sh situaciones.py "$tmp"
cd "$tmp"

echo '== parte 1: preparar y mirar una huella'
bash preparar.sh 3
[[ $(printf abc > trabajo/abc.txt; python3 huella.py trabajo/abc.txt) == \
    'ba7816 ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad trabajo/abc.txt' ]] \
    || falla 'la huella de abc no es la conocida'
rm trabajo/abc.txt
python3 huella.py trabajo/publicado/*.csv
python3 huella.py trabajo/publicado/roseton.csv | cut -d' ' -f2 > entera
tiene trabajo/publicado/HUELLAS.txt "$(cat entera)  roseton.csv"

echo '== parte 3: contar'
python3 intentos.py pares | tee pares
tiene pares 'ronda  1:   5991 intentos'
tiene pares 'promedio: 5074'
python3 huella.py trabajo/par-a.txt trabajo/par-b.txt | tee dos
[[ $(cut -d' ' -f1 dos | sort -u | wc -l) -eq 1 ]] || falla 'la huella recortada no coincide'
[[ $(cut -d' ' -f2 dos | sort -u | wc -l) -eq 2 ]] || falla 'la huella entera coincide'
echo '-- sin completar'
if python3 intentos.py dado > dado; then falla 'pasó sin completar'; fi
cat dado
tiene dado 'Falta completar'
echo '-- con la función completa'
# La solución de referencia de la práctica: completa buscar_dado en el propio archivo.
python3 - <<'PY'
with open("intentos.py", encoding="utf-8") as archivo:
    programa = archivo.read()
completo = """    buscada = recortada(DADO)
    intentos = 0
    while True:
        intentos = intentos + 1
        texto = f"Plantilla de prueba {ronda}-{intentos}"
        if recortada(texto) == buscada:
            return intentos, texto
"""
assert programa.count("    return None\n") == 1
with open("intentos.py", "w", encoding="utf-8") as archivo:
    archivo.write(programa.replace("    return None\n", completo))
PY
python3 intentos.py dado | tee -a dado
tiene dado 'ronda 2: 11134070 intentos'
python3 intentos.py dado 1 resuelto | tee -a dado
tiene dado 'ronda 1: 857804 intentos'
python3 intentos.py dado 2 resuelto | tee -a dado
python3 huella.py trabajo/dado.txt trabajo/otro.txt | tee dos
[[ $(cut -d' ' -f1 dos | sort -u | wc -l) -eq 1 ]] || falla 'la huella recortada no coincide'
[[ $(cut -d' ' -f2 dos | sort -u | wc -l) -eq 2 ]] || falla 'la huella entera coincide'

echo '== parte 4: cambiar el archivo y la lista'
cd trabajo/publicado
cat HUELLAS.txt
control HUELLAS.txt 0
cp HUELLAS.txt ../cuaderno/lunes.txt
printf '4,rojo,41,81\n' >> roseton.csv
control HUELLAS.txt 1
tiene "$tmp/caso" 'roseton.csv: FAILED'
sha256sum borde.csv escalera.csv roseton.csv > HUELLAS.txt
control HUELLAS.txt 0
control ../cuaderno/lunes.txt 1
tiene "$tmp/caso" 'roseton.csv: FAILED'
cp HUELLAS.txt ../cuaderno/miercoles.txt
control ../cuaderno/miercoles.txt 0
cd ../..

echo '== parte 5: seis situaciones'
cat trabajo/situaciones.txt
if bash check.sh; then falla 'aceptó una ronda sin responder'; fi
export PYTHONDONTWRITEBYTECODE=1
# Resuelve cada ronda con la simulación, y comprueba que una respuesta cambiada no pase.
for ronda in 3 $(seq 100 140); do
    export TRABAJO=ronda-$ronda
    bash preparar.sh "$ronda" > /dev/null
    python3 - "$ronda" "$TRABAJO" <<'PY'
import sys
from situaciones import SITUACIONES, armar, simular
ronda, carpeta = int(sys.argv[1]), sys.argv[2]
assert [simular(una[0]) for una in SITUACIONES] == ["alcance"] * 3 + ["tarde"] * 2 + ["avisa"] * 4
situaciones = armar(ronda)
dadas = [simular(una[0]) for una in situaciones.values()]
assert len({una[1] for una in situaciones.values()}) == 6 and set(dadas) == {"avisa", "alcance", "tarde"}
if ronda == 3:
    print("ronda 3:", dict(zip(situaciones, dadas)))
with open(f"{carpeta}/respuestas.txt", "a", encoding="utf-8") as archivo:
    archivo.writelines(f"{letra} {dada}\n" for letra, dada in zip(situaciones, dadas))
PY
    bash check.sh > caso || { cat caso; falla "no aceptó la ronda $ronda"; }
    sed -e 's/^A avisa/A tarde/;t' -e 's/^A .*/A avisa/' "$TRABAJO/respuestas.txt" > cambiada
    mv cambiada "$TRABAJO/respuestas.txt"
    if bash check.sh > caso; then falla "aceptó una respuesta equivocada en la ronda $ronda"; fi
    tiene caso 'Situación A: revisala'
done
# En la ronda 3, «tarde» no vale donde quien hizo el cambio escribió la lista, y la raya entre letra y palabra sí.
export TRABAJO=ronda-3
printf 'A - tarde\nB - tarde\nC - tarde\nD - avisa\nE - tarde\nF - avisa\n' > "$TRABAJO/respuestas.txt"
if bash check.sh > caso; then falla 'aceptó «tarde» en lugar de «alcance»'; fi
cat caso
[[ $(grep -c 'revisala' caso) == 2 && $(grep -c '^Situación [BC]: revisala' caso) == 2 ]] || falla 'tenía que marcar solo B y C'
printf 'A - late\nB - reach\nC - reach\nD - warns\nE - late\nF - warns\n' > "$TRABAJO/respuestas.txt"
bash check.sh || falla 'no aceptó la ronda 3 bien resuelta, en inglés y con raya'
echo '42 rondas resueltas; con una respuesta cambiada, ninguna pasa.'
if bash preparar.sh 3 2> /dev/null; then falla 'pisó una ronda que ya estaba'; fi
echo 'Todo bien.'
