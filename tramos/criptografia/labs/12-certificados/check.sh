#!/usr/bin/env bash
# Prueba tu aceptar.sh con certificados y listas nuevos. No dice cómo corregirlo: dice qué caso revisar.
# Uso: bash check.sh
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export LIGA=$tmp/liga
source ./comun.sh
[[ -f aceptar.sh ]] || aviso 'No encuentro aceptar.sh'
bash -n aceptar.sh || aviso 'aceptar.sh tiene un error de escritura: mirá el renglón que nombra el mensaje.'

prueba() { "$@" > "$tmp/registro" || aviso 'No pude armar los casos.'; }
prueba bash crear.sh
prueba bash publicar.sh norte limpia.crl
prueba bash publicar.sh raiz raiz.crl
prueba bash emitir.sh norte reloj-08 reloj
prueba bash emitir.sh reloj-07 reloj-99 reloj
prueba bash revocar.sh norte reloj-08 keyCompromise
prueba bash publicar.sh norte norte.crl
# Una lista de norte, de verdad, que venció el 8 de diciembre de 2026.
(con_registro norte -gencrl -crl_lastupdate 20261201000000Z -crl_nextupdate 20261208000000Z -crlexts lista -out vencida.crl)
prueba bash revocar.sh raiz norte CACompromise
prueba bash publicar.sh raiz raiz-sin-norte.crl
# Otra organización, con autoridades que se llaman igual.
LIGA=$tmp/ajena prueba bash crear.sh

mesas=0 fallas=0 total=0
# mesa CADENA LISTA-DE-NORTE LISTA-DE-LA-RAIZ: lo que tiene la mesa en un caso. Un guion quiere decir que falta.
mesa() {
    mesas=$((mesas + 1))
    mesa=$tmp/mesa-$mesas
    mkdir "$mesa"
    cp "$LIGA/raiz.crt" "$mesa/raiz.crt"
    cat $1 > "$mesa/cadena.pem"
    [[ $2 == - ]] || cp "$LIGA/$2" "$mesa/norte.crl"
    [[ $3 == - ]] || cp "$LIGA/$3" "$mesa/raiz.crl"
}
caso() {
    local nombre=$1 certificado=$2 esperado=$3 dijo
    total=$((total + 1))
    cp "$certificado" "$mesa/presentado.crt"
    bash ./aceptar.sh "$mesa" "$mesa/presentado.crt" > "$tmp/dijo" 2>&1 < /dev/null || true
    dijo=$(tail -n 1 "$tmp/dijo")
    if [[ $dijo == "$esperado" ]]; then
        echo "bien     $nombre"
        return
    fi
    fallas=$((fallas + 1))
    [[ $dijo == ACEPTA || $dijo == RECHAZA ]] || dijo="algo que no es ACEPTA ni RECHAZA"
    echo "REVISAR  $nombre. Tu programa dijo: $dijo"
    if [[ $esperado == ACEPTA ]]; then sed "s|$mesa/||g; s/^/           /" "$tmp/dijo"; fi
}

norte=$LIGA/norte.crt
mesa "$norte" norte.crl raiz.crl
caso 'un reloj en regla' "$LIGA/reloj-07.crt" ACEPTA
caso 'un reloj que norte revocó' "$LIGA/reloj-08.crt" RECHAZA
mesa "$norte" limpia.crl raiz.crl
caso 'el mismo reloj, antes de que lo revocaran' "$LIGA/reloj-08.crt" ACEPTA
mesa "$LIGA/reloj-07.crt $norte" norte.crl raiz.crl
caso 'un reloj firmado por otro reloj' "$LIGA/reloj-99.crt" RECHAZA
mesa "$tmp/ajena/norte.crt $tmp/ajena/raiz.crt" norte.crl raiz.crl
caso 'un reloj de otra organización que trae su propia raíz' "$tmp/ajena/reloj-07.crt" RECHAZA
mesa "$norte" - raiz.crl
caso 'falta la lista de norte' "$LIGA/reloj-07.crt" RECHAZA
mesa "$norte" vencida.crl raiz.crl
caso 'la lista de norte está vencida' "$LIGA/reloj-07.crt" RECHAZA
mesa "$norte" norte.crl raiz-sin-norte.crl
caso 'un reloj en regla, cuando la raíz revocó a norte' "$LIGA/reloj-07.crt" RECHAZA
mesa "$norte" norte.crl -
caso 'falta la lista de la raíz' "$LIGA/reloj-07.crt" RECHAZA

if [[ $fallas != 0 ]]; then
    echo "Casos para revisar: $fallas de $total"
    exit 1
fi
echo "Todo coincide: $total casos"
