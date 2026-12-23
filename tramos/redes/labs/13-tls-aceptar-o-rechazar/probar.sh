#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta.
# Todo pasa en 127.0.0.1 y en una carpeta temporal, que se borra al salir.
set -euo pipefail
cd "$(dirname "$0")"
base=${PUERTO:-8130}
espia=$((base - 1))
tmp=$(mktemp -d)
export TMPDIR=$tmp
servidor=''
cerrar() {
    if [[ -n $servidor ]]; then kill "$servidor" 2>/dev/null || true; wait "$servidor" 2>/dev/null || true; fi
    servidor=''
}
trap 'cerrar; rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; [[ ! -f $tmp/registro.txt ]] || cat "$tmp/registro.txt" >&2; exit 1; }
# tiene ARCHIVO TEXTO: el archivo contiene ese texto, tal cual.
tiene() { grep -qF -- "$2" "$1" || { cat "$1" >&2; falla "falta «$2» en $(basename "$1")"; }; }
# espera ARCHIVO TEXTO: hasta 10 segundos.
espera() {
    for _ in $(seq 100); do
        if grep -qF -- "$2" "$1" 2>/dev/null; then return; fi
        sleep 0.1
    done
    falla "no apareció «$2» en $(basename "$1")"
}
abrir() {
    python3 -B servidor.py --puerto "$base" --minutos 5 > "$tmp/registro.txt" 2>&1 &
    servidor=$!
    espera "$tmp/registro.txt" '[listo]'
}
# pedir SALIDA TEXTO LUGAR NOMBRE [OPCIONES]: corre el cliente y mira cómo sale.
pedir() {
    local salida=$1 texto=$2 puerto=$((base + $3)) dio=0
    shift 3
    echo "-- cliente.py $puerto $*"
    python3 -B cliente.py "$puerto" "$@" > "$tmp/caso" 2>&1 || dio=$?
    cat "$tmp/caso"
    [[ $dio == "$salida" ]] || falla "salió con $dio y se esperaba $salida"
    tiene "$tmp/caso" "$texto"
}

python3 --version
python3 -c 'import ssl; print("ssl de Python:", ssl.OPENSSL_VERSION)'
openssl version
curl --version | head -n 1

echo '== la autoridad y los certificados'
bash autoridad.sh | tee "$tmp/salida"
eval "$(tail -n 1 "$tmp/salida")"
[[ $TLS13 == "$tmp"/* ]] || falla 'las claves no quedaron en la carpeta temporal'
[[ -z $(find "$TLS13" -type f -perm +077 2>/dev/null || find "$TLS13" -type f -perm /077) ]] || falla 'otro usuario puede leer las claves'
[[ -z $(find . -name '*.key' -o -name '*.crt') ]] || falla 'hay claves o certificados en el laboratorio'
for uno in club bueno nombre vencido ajeno doble; do
    echo "-- $uno.crt"
    openssl x509 -in "$TLS13/$uno.crt" -noout -subject -issuer -dates
    openssl x509 -in "$TLS13/$uno.crt" -noout -ext subjectAltName 2>&1 | tail -n 1
done
# Los certificados sanos tienen que durar: esta prueba no puede vencer con el calendario.
for uno in club ajena bueno nombre ajeno; do
    openssl x509 -in "$TLS13/$uno.crt" -noout -checkend $((9 * 365 * 86400)) > /dev/null || falla "$uno.crt vence pronto"
done

echo '== parte 1: qué se ve'
abrir
mirar() {
    python3 -B mirar.py "$((base + $1))" --puerto "$espia" > "$tmp/visto" 2>&1 &
    local mirando=$!
    espera "$tmp/visto" 'espero una conexión'
    shift
    pedir "$1" "$2" -1 reservas.remo.test "${@:3}"
    wait "$mirando" || falla 'mirar.py terminó mal'
    cat "$tmp/visto"
}
mirar 0 0 'ACEPTADO con TLSv1.3'
tiene "$tmp/visto" 'cliente -> servidor: reservas.remo.test'
tiene "$tmp/visto" 'servidor -> cliente: ninguno'
tiene "$tmp/visto" 'la respuesta del servidor no se lee'
if grep -qF 'a la vista: Certificate' "$tmp/visto"; then falla 'el certificado viajó a la vista en TLS 1.3'; fi
mirar 0 0 'ACEPTADO con TLSv1.2' --tls12
tiene "$tmp/visto" 'Certificate'
tiene "$tmp/visto" 'servidor -> cliente: reservas.remo.test'
tiene "$tmp/visto" 'la respuesta del servidor no se lee'
mirar 2 1 'RECHAZADO: error 10'

echo '== parte 3: cinco servidores, el mismo nombre'
pedir 0 'ACEPTADO' 0 reservas.remo.test
pedir 1 'error 62' 1 reservas.remo.test
pedir 1 'error 10' 2 reservas.remo.test
pedir 1 'error 20' 3 reservas.remo.test
pedir 1 'error 62' 4 reservas.remo.test
sleep 0.5
grep -v escucha "$tmp/registro.txt" | tail -n 6
tiene "$tmp/registro.txt" '[nombre] no llegó ningún pedido; el cliente avisó'
tiene "$tmp/registro.txt" '[vencido] no llegó ningún pedido; el cliente avisó'
tiene "$tmp/registro.txt" '[ajeno] no llegó ningún pedido; el cliente avisó'
echo '-- cambiar una sola cosa'
pedir 0 'ACEPTADO' 1 turnos.remo.test
pedir 1 'error 10' 4 turnos.remo.test
pedir 1 'error 64' 0 127.0.0.1
pedir 0 'ACEPTADO' 3 reservas.remo.test --confia ajena.crt
pedir 1 'error 20' 0 reservas.remo.test --confia ajena.crt
echo '-- curl'
for lugar in 0 1 2 3 4; do
    dio=0
    curl -sS --noproxy '*' --max-time 5 --cacert "$TLS13/club.crt" --resolve "reservas.remo.test:$((base + lugar)):127.0.0.1" \
        "https://reservas.remo.test:$((base + lugar))/reservas" > "$tmp/caso" 2>&1 || dio=$?
    cat "$tmp/caso"
    echo "[salida: $dio]"
    if [[ $lugar == 0 ]]; then [[ $dio == 0 ]] || falla 'curl rechazó el bueno'; else [[ $dio == 60 ]] || falla "curl salió con $dio"; fi
done

echo '== parte 4: arreglar la causa'
bash emitir.sh vencido reservas.remo.test club
echo '-- con el certificado nuevo y el servidor sin reiniciar'
pedir 1 'error 10' 2 reservas.remo.test
bash emitir.sh nombre reservas.remo.test club
bash emitir.sh ajeno reservas.remo.test club
bash emitir.sh doble turnos.remo.test club
cerrar
if grep -q Traceback "$tmp/registro.txt"; then falla 'el servidor tuvo un error'; fi
abrir
echo '-- con el servidor reiniciado'
for lugar in 0 1 2 3; do pedir 0 'ACEPTADO' "$lugar" reservas.remo.test; done
echo '-- el doble, arreglado a medias'
pedir 1 'error 62' 4 reservas.remo.test
bash emitir.sh doble reservas.remo.test,turnos.remo.test club
cerrar
abrir
pedir 0 'ACEPTADO' 4 reservas.remo.test
pedir 0 'ACEPTADO' 4 turnos.remo.test
echo '-- lectura 2: el caso resuelto, con dos fallas, y después con una sola arreglada'
for autoridad in ajena club; do
    bash emitir.sh doble fotos.remo.test "$autoridad" 20240501000000Z 20240731235959Z
    openssl x509 -in "$TLS13/doble.crt" -noout -subject -issuer -dates -ext subjectAltName
    cerrar
    abrir
    if [[ $autoridad == ajena ]]; then pedir 1 'error 20' 4 fotos.remo.test; else pedir 1 'error 10' 4 fotos.remo.test; fi
done
echo '-- lectura 3: un certificado que todavía no empezó'
bash emitir.sh doble reservas.remo.test club 20900101000000Z 20910101000000Z
cerrar
abrir
pedir 1 'error 9' 4 reservas.remo.test
cerrar

echo '== avisos'
if bash emitir.sh club reservas.remo.test club 2> "$tmp/caso"; then falla 'emitir.sh pisó la autoridad'; fi
tiene "$tmp/caso" 'son las autoridades'
if env -u TLS13 python3 -B servidor.py 2> "$tmp/caso"; then falla 'el servidor abrió sin certificados'; fi
tiene "$tmp/caso" 'Falta la variable TLS13'
mkdir "$tmp/otro"
printf '#!/bin/sh\necho LibreSSL 3.3.6\n' > "$tmp/otro/openssl"
chmod +x "$tmp/otro/openssl"
if PATH="$tmp/otro:$PATH" bash autoridad.sh 2> "$tmp/caso"; then falla 'autoridad.sh siguió con otro openssl'; fi
tiene "$tmp/caso" 'Hace falta OpenSSL 3'

echo '== parte 5: rondas'
export TRABAJO=$tmp/ronda
for numero in 13 7 2026; do
    bash preparar.sh "$numero"
    if bash preparar.sh "$numero" 2>/dev/null; then falla 'pisó una ronda empezada'; fi
    if bash check.sh > /dev/null; then falla 'una ronda sin contestar pasó'; fi
    [[ $numero != 13 ]] || cat "$tmp/ronda/casos.txt"
    python3 -B mantenimiento.py resolver "$numero" | tee "$tmp/buenas"
    cp "$tmp/buenas" "$tmp/ronda/respuestas.txt"
    bash check.sh
    # Otra manera de escribir lo mismo vale: en inglés, con comas, sin orden.
    awk '{ printf "%s", tolower($1); for (i = NF; i > 1; i--) printf "%s %s", (i < NF ? "," : ":"), $i; print "" }' "$tmp/buenas" |
        sed 's/acepta/Accepts/; s/nombre/name/; s/fecha/date/; s/autoridad/authority/' | sort -r > "$tmp/ronda/respuestas.txt"
    cat "$tmp/ronda/respuestas.txt"
    bash check.sh
    # También con paréntesis, con el signo más y con punto final.
    awk '{ printf "%s) %s", $1, $2; for (i = 3; i <= NF; i++) printf "+%s", $i; print "." }' "$tmp/buenas" > "$tmp/ronda/respuestas.txt"
    cat "$tmp/ronda/respuestas.txt"
    bash check.sh
    # Decir una sola falla donde hay dos, no.
    awk 'NF == 3 { print $1, $2; next } { print }' "$tmp/buenas" > "$tmp/ronda/respuestas.txt"
    if bash check.sh; then falla 'pasó una respuesta a medias'; fi
    sed 's/^A .*/A quizás/' "$tmp/buenas" > "$tmp/ronda/respuestas.txt"
    if bash check.sh > "$tmp/caso"; then falla 'pasó una respuesta que no se entiende'; fi
    tiene "$tmp/caso" 'No entiendo'
    sed 1d "$tmp/buenas" > "$tmp/ronda/respuestas.txt"
    if bash check.sh > "$tmp/caso"; then falla 'pasó una ronda incompleta'; fi
    tiene "$tmp/caso" 'Caso A: falta.'
    rm -r "$tmp/ronda"
done
for numero in 13 7 2026 1 2 3 4 5 6 8; do python3 -B mantenimiento.py contrastar "$numero"; done
echo '== todo bien'
