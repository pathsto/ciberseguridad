#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta en una carpeta temporal.
set -euo pipefail
cd "$(dirname "$0")"
lab=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
tiene() { grep -qF -- "$2" "$1" || { cat "$1" >&2; falla "falta «$2»"; }; }
# acepta QUE CASO | rechaza QUE CASO TEXTO: corre check.sh y mira cómo sale.
acepta() { bash check.sh "$1" > caso 2>&1 || { cat caso; falla "no aceptó: $2"; }; }
rechaza() { if bash check.sh "$1" > caso 2>&1; then falla "aceptó: $2"; fi; tiene caso "$3"; }
export PYTHONDONTWRITEBYTECODE=1

uname -sm
python3 --version

echo '== las capturas salen de capturas.py'
mkdir "$tmp/datos"
cp datos/cifrado.json "$tmp/datos"
python3 capturas.py "$tmp/datos"
for n in 1 2 3 4 5 6 7 8; do cmp "$tmp/datos/captura-$n.pcap" "datos/captura-$n.pcap"; done
cp -R datos/eve "$tmp/datos"
cp -R reglas ./*.py preparar.sh check.sh correr.sh "$tmp"
cd "$tmp"
for n in 1 2 3 4 5 6 7 8; do python3 leer.py captura "datos/captura-$n.pcap"; done | tee capturas.txt
if grep -aq respaldo datos/captura-3.pcap; then falla 'en la captura cifrada se lee la ruta'; fi

echo '== los avisos guardados'
for r in A B C; do echo "-- $r"; python3 leer.py avisos "datos/eve/$r" | tee "avisos-$r"; done
python3 - <<'PY'
from leer import avisos, eventos
esperado = {"A": "1245678", "B": "267", "C": "257"}
for regla, capturas in esperado.items():
    dio = avisos(f"datos/eve/{regla}")
    assert len(dio) == 8 and "".join(n[-1] for n, a in dio.items() if a) == capturas, regla
    assert all(e["alert"]["action"] == "allowed" for a in dio.values() for e in a)
assert avisos("datos/eve/A")["captura-1"][0]["src_ip"] == "10.12.2.20"
tipos = {n: {e["event_type"] for e in eventos(f"datos/eve/C/captura-{n}/eve.jsonl")} for n in (3, 8)}
assert "tls" in tipos[3] and "http" not in tipos[3] and tipos[8] == {"flow"}, tipos
PY

echo '== lo que check.sh acepta y rechaza'
bash preparar.sh 3
# poner NOMBRE VALOR: cambia un renglón de respuestas.txt.
poner() { sed "s/^$1\([ :].*\)*$/$1 $2/" trabajo/respuestas.txt > otras && mv otras trabajo/respuestas.txt; }
rechaza candidatas 'sin responder' 'Regla A: falta.'
rechaza nuevas 'sin responder' 'Capturas nuevas: falta.'
rechaza ronda 'sin responder' 'Ronda: falta.'
poner A '1 2 4 5 6'; poner B '2 6'; poner C '2 5'
acepta candidatas 'las tres candidatas'
poner A '6, 5, 4, 2 y 1'; poner B '2,6'; poner C '5 and 2'
acepta candidatas 'otro orden, comas y palabras'
poner B '2 5'
rechaza candidatas 'B con los avisos de C' 'Regla B: revisá la captura 5, la captura 6.'
poner B 'ninguna'
rechaza candidatas 'B sin avisos' 'la captura 2'
poner B '2 6 7'
rechaza candidatas 'una captura de otra parte' 'no entiendo «7»'
poner B '2 6'
poner nuevas 7; acepta nuevas 'la 7'
poner nuevas '7 8'; rechaza nuevas 'las dos' 'la captura 8'
poner nuevas ninguna; rechaza nuevas 'ninguna' 'la captura 7'
poner nuevas 7

echo '== check.sh regla, con un Suricata de mentira'
# Devuelve los avisos guardados de la candidata que nombre el msg de la regla. No reemplaza a Suricata.
mkdir falso
cat > falso/suricata <<'SH'
#!/usr/bin/env bash
while [[ $# -gt 0 ]]; do case $1 in -T) prueba=1 ;; -S) regla=$2; shift ;; -l) salida=$2; shift ;; -r) captura=$2; shift ;; esac; shift; done
if [[ -n ${prueba:-} ]]; then grep -q 'sid:' "$regla" || { echo 'E: detect-parse: Signature missing required value "sid".'; exit 1; }; exit 0; fi
letra=$(grep -v '^#' "$regla" | grep -o 'msg:"[ABC]' | head -1)
cp "datos/eve/${letra: -1}/$(basename "$captura" .pcap)/eve.jsonl" "$salida/eve.json"
SH
chmod +x falso/suricata
if ! command -v suricata > /dev/null; then
    cp reglas/C.rules trabajo/mia.rules
    rechaza regla 'sin Suricata' 'sin probar'
fi
con() { PATH="$PWD/falso:$PATH" "$@"; }
: > trabajo/mia.rules
con rechaza regla 'una regla vacía' 'está vacío'
cp reglas/C.rules trabajo/mia.rules
con acepta regla 'la C'
sed 's/(/( \\\n  /' reglas/C.rules > trabajo/mia.rules
con acepta regla 'la C en dos renglones'
{ echo '# una excepción'; cat reglas/C.rules; sed 's/^alert/pass/' reglas/C.rules; } > trabajo/mia.rules
con acepta regla 'la C con una regla pass'
poner mia '2 5'; cp reglas/B.rules trabajo/mia.rules
con rechaza regla 'la B' 'Captura 6: avisó y no tenía que avisar.'
tiene caso 'Captura 5: no avisó y tenía que avisar.'
tiene caso 'Tu predicción no coincide en: 5 6.'
cp reglas/A.rules trabajo/mia.rules
con rechaza regla 'la A' 'Captura 1: avisó y no tenía que avisar.'
sed 's/^alert/drop/' reglas/C.rules > trabajo/mia.rules
con rechaza regla 'una regla que bloquea' 'la acción es alert'
sed 's/sid:[0-9]*;//' reglas/C.rules > trabajo/mia.rules
con rechaza regla 'una regla sin sid' 'Signature missing'
cp reglas/C.rules trabajo/mia.rules
mv trabajo ronda-3

echo '== las rondas'
# Resuelve cada ronda leyendo las capturas, sin mirar cómo se armaron, y prueba que lo cambiado no pase.
for ronda in 3 $(seq 100 139); do
    export TRABAJO=ronda-$ronda
    [[ -d $TRABAJO ]] || bash preparar.sh "$ronda" > /dev/null
    python3 - "$TRABAJO" <<'PY'
import re
import sys
from pathlib import Path
from leer import paquetes
carpeta, avisan = Path(sys.argv[1]), ""
for letra in "abcdef":
    for origen, destino, _, datos in paquetes(carpeta / f"ronda-{letra}.pcap"):
        if origen.startswith("10.12.1.") and destino.startswith("10.12.2.") and datos.startswith(b"POST /precios"):
            avisan += letra
texto = (carpeta / "respuestas.txt").read_text(encoding="utf-8")
def escribir(nombre, letras):
    (carpeta / nombre).write_text(re.sub("(?m)^ronda.*$", "ronda " + (" ".join(letras) or "ninguna"), texto), encoding="utf-8")
escribir("mal.txt", set("abcdef") - set(avisan))
escribir("de-menos.txt", avisan[1:])
escribir("respuestas.txt", avisan)
if carpeta.name == "ronda-3":
    print("ronda 3:", avisan)
    assert avisan == "d"
PY
    acepta ronda "la ronda $ronda"
    cp "$TRABAJO/respuestas.txt" bien
    for otra in mal de-menos; do
        cp "$TRABAJO/$otra.txt" "$TRABAJO/respuestas.txt"
        rechaza ronda "$otra en la ronda $ronda" 'Ronda: revisá'
    done
    cp bien "$TRABAJO/respuestas.txt"
done
echo '41 rondas resueltas; con una respuesta cambiada, ninguna pasa.'
export TRABAJO=ronda-3
con bash check.sh
if bash preparar.sh 3 2> /dev/null; then falla 'pisó una ronda que ya estaba'; fi

echo '== lo que publica la clase es lo que sale'
clase=$lab/../../clases/12-regla-ids
if [[ -f $clase/practica.md ]]; then
    python3 - "$clase" <<'PY'
import re
import sys
from pathlib import Path
clase = Path(sys.argv[1])
capturas = Path("capturas.txt").read_text(encoding="utf-8").split("== datos/")[1:]
for lengua in ("", ".en"):
    archivo = clase / f"practica{lengua}.md"
    if lengua and not archivo.exists():
        continue
    practica = archivo.read_text(encoding="utf-8")
    solucion = (clase / f"solucion-practica{lengua}.md").read_text(encoding="utf-8")
    assert "== datos/" + capturas[0].strip() in practica
    for regla in "ABC":
        assert Path(f"avisos-{regla}").read_text(encoding="utf-8").strip() in practica, regla
        assert Path(f"reglas/{regla}.rules").read_text(encoding="utf-8").strip() in practica, regla
    assert Path("reglas/ronda.rules").read_text(encoding="utf-8").strip() in practica
    for n, texto in enumerate(capturas[1:], 2):  # los renglones resumidos de las salidas A
        fila = re.search(rf"(?m)^\| {n} \| .*`10\.12.*$", practica)[0]
        cliente, servidor = re.search(r"(?m)^(\S+) -> (\S+)$", texto).groups()
        assert f"`{cliente}`" in fila and f"`{servidor}`" in fila, fila
        pedido = re.search(r"(?m)^    (GET \S+) HTTP", texto)
        if pedido:
            assert f"`{pedido[1]}`" in fila and texto.strip().splitlines()[-1].strip() in fila, fila
    assert "startswith; sid:1000100;" in solucion
print("Las salidas y las reglas de la práctica coinciden con el laboratorio.")
PY
fi
echo 'Todo bien.'
