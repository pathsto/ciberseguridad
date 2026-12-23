#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica de punta a punta.
# Todo pasa en 127.0.0.1 y en carpetas temporales, que se borran al salir.
set -euo pipefail
cd "$(dirname "$0")"
puerto=${PUERTO:-8021}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
export TRABAJO=$tmp/trabajo

python3 --version
echo '== respuestas guardadas'
python3 -B mantenimiento.py contrastar

echo '== preparar'
bash preparar.sh 29
if bash preparar.sh 29 2>/dev/null; then falla 'pisó una carpeta empezada'; fi
cat "$TRABAJO/metodos.txt"
if bash check.sh > /dev/null; then falla 'las tablas vacías pasaron'; fi

echo '== el servidor, sin navegador'
python3 -B mantenimiento.py servidor "$puerto"
echo '== con navegadores'
python3 -B mantenimiento.py navegador "$puerto"

echo '== las tablas'
cat "$TRABAJO/registro.txt"
python3 -B mantenimiento.py resolver pedidos
python3 -B mantenimiento.py resolver metodos
bash check.sh

# probar_cambio acepta|rechaza TABLA CAMBIO MOTIVO: prueba un cambio de sed y vuelve atrás.
probar_cambio() {
    cp "$TRABAJO/$2.txt" "$tmp/buena"
    sed -E "$3" "$tmp/buena" > "$TRABAJO/$2.txt"
    if cmp -s "$tmp/buena" "$TRABAJO/$2.txt"; then falla "el cambio no cambió nada: $4"; fi
    local dio=acepta
    bash check.sh "$2" > "$tmp/salida" || dio=rechaza
    cp "$tmp/buena" "$TRABAJO/$2.txt"
    [[ $dio == "$1" ]] || { cat "$tmp/salida"; falla "$4: $dio"; }
    echo "$dio: $4"
}
echo '== respuestas válidas escritas de otra manera'
probar_cambio acepta pedidos 's/\| si \|/| Sí |/' 'sí con acento'
probar_cambio acepta pedidos 's/ \| /|/g' 'sin espacios'
probar_cambio acepta pedidos 's/^\/estilos/estilos/' 'sin la barra del comienzo'
probar_cambio acepta pedidos '/nuevo/d' 'sin una dirección que nadie pidió'
probar_cambio acepta pedidos 's/^(\/rayas.svg \|) no/\1 si/' 'previó las rayas'
probar_cambio acepta metodos 's/GET/get/; s/igual/IGUAL/' 'mayúsculas y minúsculas'
probar_cambio acepta metodos 's/igual/same/; s/suma/adds/; s/ \|[^|]*$//' 'en inglés y sin el texto'
echo '== respuestas equivocadas'
probar_cambio rechaza pedidos '/rayas/d' 'falta una dirección'
probar_cambio rechaza pedidos 's/^(\/rayas.svg .*) estilos.css/\1 index.html/' 'las rayas, en index.html'
probar_cambio rechaza pedidos 's/^(\/avisos.js .*) 200/\1 404/' 'un código que no llegó'
probar_cambio rechaza pedidos 's/^(\/nuevo.html .*) -/\1 200/' 'un enlace que nadie pidió'
probar_cambio rechaza pedidos 's/^(\/nuevo.html .*) si/\1 no/' 'una línea que sobra'
probar_cambio rechaza pedidos 's/(.*) \| .*/\1/' 'tres columnas'
probar_cambio rechaza metodos '1,3s/POST/GET/' 'un método equivocado'
probar_cambio rechaza metodos '1,3s/suma/igual/' 'qué pasa al repetir, equivocado'
probar_cambio rechaza metodos '1d' 'una acción de menos'
probar_cambio rechaza metodos '1{p;}' 'una acción repetida'

# probar_visita acepta|rechaza CAMBIO_REGISTRO CAMBIO_PEDIDOS MOTIVO: cambia el registro y la tabla a la vez.
probar_visita() {
    cp "$TRABAJO/registro.txt" "$tmp/registro_bueno"
    sed -E "$2" "$tmp/registro_bueno" > "$TRABAJO/registro.txt"
    if cmp -s "$tmp/registro_bueno" "$TRABAJO/registro.txt"; then falla "el registro no cambió: $4"; fi
    probar_cambio "$1" pedidos "$3" "$4"
    cp "$tmp/registro_bueno" "$TRABAJO/registro.txt"
}
echo '== qué registro vale como primera visita'
probar_visita acepta '/favicon/d' '/favicon/d' 'sin favicon'
probar_visita acepta '/ 200 -$/{p;s/ 200 -$/ 304 -/;}' 's/\| 200 \|/| 200, 304 |/' 'la primera visita y la segunda, juntas'
probar_visita rechaza 's/ 200 -$/ 304 -/' 's/\| 200 \|/| 304 |/' 'todo en 304'
probar_visita rechaza 's/ 200 -$/ 404 -/' 's/\| 200 \|/| 404 |/' 'todo en 404'
probar_visita rechaza '/estilos/s/ 200 -$/ 304 -/' '/^\/estilos/s/\| 200 \|/| 304 |/' 'un solo archivo en 304'

echo '== un archivo que no está en UTF-8'
for tabla in pedidos registro; do
    cp "$TRABAJO/$tabla.txt" "$tmp/buena"
    printf 's\355\n' >> "$TRABAJO/$tabla.txt"
    if bash check.sh pedidos > "$tmp/salida" 2>&1; then falla "aceptó $tabla.txt en otra codificación"; fi
    grep "No puedo leer $tabla.txt" "$tmp/salida" || { cat "$tmp/salida"; falla 'no explicó la codificación'; }
    cp "$tmp/buena" "$TRABAJO/$tabla.txt"
done

echo '== otras rondas, en los dos idiomas'
cp "$TRABAJO/registro.txt" "$tmp/registro"
for caso in '7 es' '29 en' '2026 en'; do
    rm -r "$TRABAJO"
    # shellcheck disable=SC2086
    bash preparar.sh $caso
    cp "$tmp/registro" "$TRABAJO/registro.txt"
    if bash check.sh > /dev/null; then falla 'las tablas vacías pasaron'; fi
    python3 -B mantenimiento.py resolver pedidos > /dev/null
    python3 -B mantenimiento.py resolver metodos
    bash check.sh
done
echo '== todo bien'
