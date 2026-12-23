#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta.
# Todo pasa en 127.0.0.1 y en una carpeta temporal, que se borra al salir.
set -euo pipefail
cd "$(dirname "$0")"
base=${PUERTO:-8012}
tmp=$(mktemp -d)
servidor=''
limpiar() {
    if [[ -n $servidor ]]; then kill "$servidor" 2>/dev/null || true; wait "$servidor" 2>/dev/null || true; fi
    rm -rf "$tmp"
}
trap limpiar EXIT
falla() { echo "FALLA: $*" >&2; [[ ! -f $tmp/registro.txt ]] || cat "$tmp/registro.txt" >&2; exit 1; }
# tiene ARCHIVO TEXTO: el archivo contiene ese texto, tal cual.
tiene() { grep -qF -- "$2" "$1" || { cat "$1" >&2; falla "falta «$2» en $(basename "$1")"; }; }

python3 --version
curl --version | head -n 1

echo '== servidor'
python3 -B servidor.py --puerto "$base" --minutos 5 > "$tmp/registro.txt" 2>&1 &
servidor=$!
for _ in $(seq 50); do
    if grep -q '^\[listo\]' "$tmp/registro.txt"; then break; fi
    sleep 0.1
done
tiene "$tmp/registro.txt" '[listo]'

echo '== parte 1: un pedido'
printf 'GET /precio HTTP/1.1\r\nHost: ferreteria.test\r\n\r\n' > "$tmp/uno.txt"
python3 enviar.py "$tmp/uno.txt" --puerto "$base" | tee "$tmp/salida-uno.txt"
tiene "$tmp/salida-uno.txt" 'Content-Length: 17\r\n'
tiene "$tmp/salida-uno.txt" 'fin de la conexión: 5.0 s (la cerró el servidor)'

echo '== parte 1: sin la línea en blanco'
printf 'GET /precio HTTP/1.1\r\nHost: ferreteria.test\r\n' > "$tmp/sin-final.txt"
python3 enviar.py "$tmp/sin-final.txt" --puerto "$base" | tee "$tmp/salida-sin-final.txt"
tiene "$tmp/salida-sin-final.txt" 'HTTP/1.1 408 Request Timeout'

echo '== parte 1: sin Host'
printf 'GET /precio HTTP/1.1\r\n\r\n' > "$tmp/sin-host.txt"
python3 enviar.py "$tmp/sin-host.txt" --puerto "$base" | tee "$tmp/salida-sin-host.txt"
tiene "$tmp/salida-sin-host.txt" 'HTTP/1.1 400 Bad Request'

echo '== parte 2: tres pedidos, una conexión'
horario='GET /horario HTTP/1.1\r\nHost: ferreteria.test\r\n'
printf "$horario"'\r\nGET /precio HTTP/1.1\r\nHost: ferreteria.test\r\n\r\n'"$horario"'Connection: close\r\n\r\n' > "$tmp/tres.txt"
python3 enviar.py "$tmp/tres.txt" --puerto "$base" --guardar "$tmp/tres.bin" | tee "$tmp/salida-tres.txt"
tiene "$tmp/salida-tres.txt" 'llegaron 360 bytes'
corte() { tail -c "+$1" "$tmp/tres.bin" | head -n 1 | tr -d '\r'; }
for lugar in 113 230 229; do echo "con $lugar: $(corte "$lugar")"; done
[[ $(corte 113) == 'HTTP/1.1 200 OK' && $(corte 230) == 'HTTP/1.1 200 OK' ]] || falla 'los cortes no caen donde empieza cada respuesta'
[[ $(corte 229) == 'sHTTP/1.1 200 OK' ]] || falla 'el corte de un byte menos'
python3 -B mantenimiento.py resolver "$tmp/tres.bin"

echo '== parte 2: chunked'
printf 'GET /lista HTTP/1.1\r\nHost: ferreteria.test\r\nConnection: close\r\n\r\n' > "$tmp/lista.txt"
python3 enviar.py "$tmp/lista.txt" --puerto "$base" --guardar "$tmp/lista.bin" | tee "$tmp/salida-lista.txt"
[[ $(python3 -B mantenimiento.py resolver "$tmp/lista.bin") == '200 42 completo' ]] || falla 'la lista no da 42 bytes'

echo '== dos maneras de decir el largo: se rechaza y se cierra'
printf 'GET /precio HTTP/1.1\r\nHost: ferreteria.test\r\nContent-Length: 0\r\nTransfer-Encoding: chunked\r\n\r\n' > "$tmp/doble.txt"
python3 enviar.py "$tmp/doble.txt" --puerto "$base" > "$tmp/salida-doble.txt"
tiene "$tmp/salida-doble.txt" 'HTTP/1.1 400 Bad Request'
tiene "$tmp/salida-doble.txt" 'Connection: close'

echo '== parte 3: rondas'
python3 -B mantenimiento.py contrastar
for numero in 12 7 2026; do
    TRABAJO=$tmp/ronda bash preparar.sh "$numero"
    if TRABAJO=$tmp/ronda bash preparar.sh "$numero" 2>/dev/null; then falla 'pisó una ronda empezada'; fi
    if TRABAJO=$tmp/ronda bash check.sh > /dev/null; then falla 'una ronda sin contestar pasó'; fi
    if [[ $numero == 12 ]]; then
        cat "$tmp/ronda/conexion.txt"
        # El corte que da la solución para la primera respuesta de la ronda impresa.
        [[ $(tail -c +142 "$tmp/ronda/conexion.bin" | head -n 1) == $'HTTP/1.1 200 OK\r' ]] || falla 'el corte de la ronda 12'
    fi
    python3 -B mantenimiento.py resolver "$tmp/ronda/conexion.bin" | tee "$tmp/respuestas"
    cp "$tmp/ronda/respuestas.txt" "$tmp/consigna"
    cat "$tmp/consigna" "$tmp/respuestas" > "$tmp/ronda/respuestas.txt"
    TRABAJO=$tmp/ronda bash check.sh
    { cat "$tmp/consigna"; sed '2s/^[0-9]* [0-9]*/999 999/' "$tmp/respuestas"; } > "$tmp/ronda/respuestas.txt"
    if TRABAJO=$tmp/ronda bash check.sh; then falla 'una respuesta equivocada pasó'; fi
    # Otra manera de escribir lo mismo vale; con comas, avisa cómo se escribe.
    sed 's/incompleto/Incomplete/; s/completo/Complete/' "$tmp/respuestas" > "$tmp/ronda/respuestas.txt"
    TRABAJO=$tmp/ronda bash check.sh
    sed 's/ /, /g' "$tmp/respuestas" > "$tmp/ronda/respuestas.txt"
    if TRABAJO=$tmp/ronda bash check.sh > "$tmp/aviso"; then falla 'una respuesta con comas pasó'; fi
    tiene "$tmp/aviso" 'separados por espacios'
    rm -r "$tmp/ronda"
done

echo '== parte 4: de qué lado está la falla'
# pedir PUERTO RUTA: el mismo comando de la práctica.
pedir() {
    curl -sS -i --noproxy '*' --max-time 3 --resolve "ferreteria.test:$1:127.0.0.1" \
        -w '\n[conexión: %{time_connect} s]\n' "http://ferreteria.test:$1$2"
    echo "[salida: $?]"
}
# caso SALIDA TEXTO PUERTO RUTA
caso() {
    echo "-- pedir $3 $4"
    pedir "$3" "$4" > "$tmp/caso" 2>&1
    cat "$tmp/caso"
    tiene "$tmp/caso" "[salida: $1]"
    [[ -z $2 ]] || tiene "$tmp/caso" "$2"
}
set +e
echo '-- sin --resolve'
curl -sS -i --noproxy '*' --max-time 3 "http://ferreteria.test:$base/precio" > "$tmp/caso" 2>&1
echo "[salida: $?]" >> "$tmp/caso"
cat "$tmp/caso"
tiene "$tmp/caso" '[salida: 6]'
# Si --max-time vence antes de que conteste el DNS, curl también sale con 28.
echo '-- sin --resolve y con un milisegundo de tiempo máximo'
for _ in $(seq 30); do
    curl -sS --noproxy '*' --max-time 0.001 -w '\n[conexión: %{time_connect} s]\n' "http://ferreteria.test:$base/precio" > "$tmp/caso" 2>&1
    echo "[salida: $?]" >> "$tmp/caso"
    if grep -qF 'Resolving timed out' "$tmp/caso"; then break; fi
done
cat "$tmp/caso"
tiene "$tmp/caso" 'Resolving timed out'
tiene "$tmp/caso" '[conexión: 0.000000 s]'
tiene "$tmp/caso" '[salida: 28]'
caso 0 'Server: ferreteria' "$base" /precio
caso 7 '[conexión: 0.000000 s]' "$((base + 3))" /precio
curl -v --noproxy '*' --max-time 3 "http://127.0.0.1:$((base + 3))/precio" > "$tmp/caso" 2>&1
tiene "$tmp/caso" 'Connection refused'
caso 28 '[conexión: 0.000000 s]' "$((base + 2))" /precio
caso 28 '0 bytes received' "$base" /lenta
if grep -qF '[conexión: 0.000000 s]' "$tmp/caso"; then falla '/lenta tenía que conectarse'; fi
caso 0 'HTTP/1.1 404 Not Found' "$base" /preciso
caso 18 'HTTP/1.1 200 OK' "$base" /cortada
caso 0 'Via: 1.1 mostrador' "$((base + 1))" /precio
caso 0 'HTTP/1.1 502 Bad Gateway' "$((base + 1))" /deposito
tiene "$tmp/caso" 'Server: mostrador'
caso 0 'HTTP/1.1 500 Internal Server Error' "$((base + 1))" /falla
tiene "$tmp/caso" 'Server: ferreteria'
echo '-- dos direcciones en un mismo curl'
curl -sS --noproxy '*' --max-time 3 -w ' [conexiones nuevas: %{num_connects}]\n' "http://127.0.0.1:$base/precio" "http://127.0.0.1:$base/horario" | tee "$tmp/caso"
tiene "$tmp/caso" 'Abre a las 9 [conexiones nuevas: 0]'
set -e

echo '== lectura 1: dos pedidos, una conexión'
printf 'GET /precio HTTP/1.1\r\nHost: ferreteria.test\r\n\r\nGET /horario HTTP/1.1\r\nHost: ferreteria.test\r\nConnection: close\r\n\r\n' > "$tmp/dos.txt"
python3 enviar.py "$tmp/dos.txt" --puerto "$base" --guardar "$tmp/dos.bin" | tee "$tmp/salida-dos.txt"
tiene "$tmp/salida-dos.txt" 'pesosHTTP/1.1 200 OK\r\n'
largo=$(python3 -c 'import sys; print(open(sys.argv[1], "rb").read().index(b"\r\n\r\n") + 4)' "$tmp/dos.bin")
echo "cabeza de la primera: $largo bytes; total: $(wc -c < "$tmp/dos.bin")"
head -c "$largo" "$tmp/dos.bin" | tail -n 1 | od -c
segunda=$(tail -c "+$((largo + 17 + 1))" "$tmp/dos.bin" | head -n 1 | tr -d '\r')
echo "con $((largo + 17 + 1)): $segunda"
[[ $segunda == 'HTTP/1.1 200 OK' ]] || falla 'el corte no cae donde empieza la segunda'
echo "con $((largo + 16 + 1)): $(tail -c "+$((largo + 16 + 1))" "$tmp/dos.bin" | head -n 1 | tr -d '\r')"
python3 -B mantenimiento.py resolver "$tmp/dos.bin"

echo '== lectura 3: el servidor cierra sin contestar'
curl -sS --noproxy '*' --max-time 20 "http://127.0.0.1:$base/lenta" > "$tmp/caso" 2>&1 || echo "[salida: $?]" >> "$tmp/caso"
cat "$tmp/caso"
tiene "$tmp/caso" '[salida: 52]'

echo '== registro del servidor'
kill "$servidor"
wait "$servidor" || falla 'el servidor no cerró bien'
servidor=''
cat "$tmp/registro.txt"
tiene "$tmp/registro.txt" 'servidor cerrado'
if grep -q Traceback "$tmp/registro.txt"; then falla 'el servidor tuvo un error'; fi
echo '== todo bien'
