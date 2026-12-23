#!/usr/bin/env bash
# Prueba el laboratorio de punta a punta en una carpeta temporal.
set -euo pipefail
lab=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
clase="$lab/../../clases/01-elegir-por-lo-que-hay-que-proteger"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1
falla() { echo "FALLA: $*" >&2; exit 1; }
igual() { diff -u "$1" "$2" || falla "$3"; }

python3 --version

echo '1. Los programas que muestra la práctica son los de esta carpeta'
for idioma in practica.md practica.en.md; do
    for programa in codificar huella marca; do
        python3 -I - "$clase/$idioma" "$lab/$programa.py" <<'FIN' || falla "$idioma no trae $programa.py igual"
import re, sys, textwrap
texto = open(sys.argv[1], encoding="utf-8").read()
bloques = re.findall(r"^( *)```python\n(.*?)^\1```$", texto, re.S | re.M)
sys.exit(open(sys.argv[2], encoding="utf-8").read() not in [textwrap.dedent(b) for _, b in bloques])
FIN
    done
done

echo '2. Sin completar, se rechazan'
cp "$lab"/*.py "$tmp"/
cd "$tmp"
if python3 revisar.py; then falla 'aceptó los programas sin completar'; fi

echo '3. Base64 se revierte sin ninguna clave'
python3 codificar.py | tee salida
grep -qx 'recuperado: Bajamar 06:40. Sale la lancha 2.' salida || falla 'codificar.py no recuperó el texto'
printf 'import base64\n\ntexto = "U29jaWEgMTQsIGRvY3VtZW50byAwMC4wMDAuMDE0"\nprint(base64.b64decode(texto).decode())\n' > leer.py
[[ "$(python3 leer.py)" == 'Socia 14, documento 00.000.014' ]] || falla 'el texto de la contadora no es el esperado'

echo '4. Quien cambia el dato puede recalcular el hash'
sed 's/^referencia = None .*/referencia = huella(cambiado)/' "$lab/huella.py" > huella.py
python3 huella.py | tee salida
grep -qx 'con la referencia vieja: False' salida || falla 'el cambio no se notó con la referencia vieja'
grep -qx 'con la referencia nueva: True' salida || falla 'el cambio se notó con la referencia nueva'

echo '5. Sin la clave, el MAC no sale; con la clave, sí'
hmac_bueno='hmac.new(con_clave, texto.encode(), hashlib.sha256).hexdigest()'
completar() { sed "s/return None .*/return $1/" "$lab/marca.py"; }
completar "$hmac_bueno" > marca.py
echo 'print("falso, desde una pantalla:", acepta(falso, marca(falso, clave)))' >> marca.py
python3 marca.py | tee salida
cat > esperada <<'FIN'
bueno, con su marca: True
falso, con la marca del bueno: False
falso, con un hash: False
falso, con otra clave: False
falso, desde una pantalla: True
FIN
igual esperada salida 'marca.py no dio lo que dice la solución'
python3 revisar.py
bash "$lab/check.sh" "$tmp" >/dev/null || falla 'check.sh rechazó la solución'

echo '6. Errores comunes: se rechazan y dicen por qué'
rechaza() {
    if python3 revisar.py > salida; then falla "aceptó: $1"; fi
    grep -q "$1" salida || { cat salida; falla "no explicó: $1"; }
    echo "bien   $1"
}
completar 'hashlib.sha256(texto.encode()).hexdigest()' > marca.py; rechaza 'no usaste la clave'
completar 'hmac.new(clave, texto.encode(), hashlib.sha256).hexdigest()' > marca.py; rechaza 'Da lo mismo con cualquier clave'
completar "$hmac_bueno" > marca.py
sed 's/^referencia = None .*/referencia = huella(guardado)/' "$lab/huella.py" > huella.py; rechaza 'no el de guardado'
rm huella.py; rechaza 'no encuentro huella.py'
echo 'print("hola")' > hmac.py; if python3 revisar.py > salida 2>&1; then falla 'aceptó un hmac.py propio'; fi
grep -q 'tapa al módulo' salida || falla 'no avisó del archivo hmac.py'
echo 'Laboratorio probado.'
