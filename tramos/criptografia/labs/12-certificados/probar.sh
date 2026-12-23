#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta. No lo abras antes de terminarla.
# Trabaja en una carpeta temporal, que borra al salir. No instala nada ni abre conexiones.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
cp ./*.sh limites.cnf "$tmp"
cd "$tmp"

# verificar ERRORES OPCIONES...: los números de error tienen que ser esos, en ese orden. Con ERRORES=ok, ninguno.
verificar() {
    local esperado=$1 dio=0 errores
    shift
    echo "\$ openssl verify $*"
    openssl verify "$@" > salida 2>&1 || dio=$?
    cat salida
    echo "[código de salida: $dio]"
    errores=$(sed -n 's/^error \([0-9]*\) at.*/\1/p' salida | tr '\n' ' ')
    if [[ $esperado == ok ]]; then
        [[ $dio == 0 && -z $errores ]] || falla 'tenía que pasar'
    else
        [[ $dio != 0 && $errores == "$esperado " ]] || falla "se esperaba $esperado y dio $errores"
    fi
}
# rechaza TEXTO COMANDO...: tiene que fallar y decir eso.
rechaza() {
    local texto=$1
    shift
    echo "\$ $*"
    if "$@" > salida 2>&1; then falla 'tenía que fallar'; fi
    cat salida
    grep -q -- "$texto" salida || falla "no dijo: $texto"
}
T=trabajo
cadena=(-trusted $T/raiz.crt -untrusted $T/norte.crt)

echo '== parte 1'
openssl version
bash crear.sh
openssl x509 -in $T/reloj-07.crt -noout -subject -issuer -serial -ext basicConstraints,keyUsage
openssl x509 -in $T/reloj-07.crt -noout -text | grep 'NIST CURVE: P-384'
verificar ok "${cadena[@]}" $T/reloj-07.crt
rechaza 'Ya hay autoridades' bash crear.sh
[[ -z $(find $T -name '*.key' ! -perm 600) ]] || falla 'otro usuario puede leer las claves privadas'

echo '== parte 3'
verificar 20 -trusted $T/raiz.crt $T/reloj-07.crt
bash emitir.sh reloj-07 reloj-99 reloj
verificar '79 25 32' "${cadena[@]}" -untrusted $T/reloj-07.crt $T/reloj-99.crt
bash emitir.sh norte reloj-08 intermedia
bash emitir.sh reloj-08 reloj-98 reloj
verificar ok "${cadena[@]}" $T/reloj-08.crt
verificar 25 "${cadena[@]}" -untrusted $T/reloj-08.crt $T/reloj-98.crt
rechaza 'Ya hay un certificado' bash emitir.sh norte reloj-08 reloj
rechaza 'No encuentro reloj-55.key' bash emitir.sh reloj-55 reloj-56 reloj

echo '== parte 4'
bash publicar.sh norte norte-lunes.crl
verificar ok "${cadena[@]}" -crl_check -CRLfile $T/norte-lunes.crl $T/reloj-07.crt
bash revocar.sh norte reloj-07 keyCompromise
rechaza 'ya había anotado' bash revocar.sh norte reloj-07 keyCompromise
bash publicar.sh norte norte.crl
openssl crl -in $T/norte-lunes.crl -noout -text | grep 'No Revoked Certificates.'
openssl crl -in $T/norte.crl -noout -text | sed '/Signature Value/,$d'
echo '-- 1 sin pedirle la lista'
verificar ok "${cadena[@]}" $T/reloj-07.crt
echo '-- 2 con la lista del lunes'
verificar ok "${cadena[@]}" -crl_check -CRLfile $T/norte-lunes.crl $T/reloj-07.crt
echo '-- 3 con la lista nueva'
verificar 23 "${cadena[@]}" -crl_check -CRLfile $T/norte.crl $T/reloj-07.crt
echo '-- 4 pide una lista y no se la da'
verificar 3 "${cadena[@]}" -crl_check $T/reloj-07.crt
echo '-- 5 la lista está y nadie pidió mirarla'
verificar ok "${cadena[@]}" -CRLfile $T/norte.crl $T/reloj-07.crt
echo '-- dentro de ocho días'
verificar 12 "${cadena[@]}" -crl_check -CRLfile $T/norte.crl -attime $(($(date +%s) + 8 * 86400)) $T/reloj-08.crt
echo '-- las opciones después del certificado: no las lee como opciones'
rechaza 'reloj-07.crt: OK' openssl verify "${cadena[@]}" $T/reloj-07.crt -crl_check -CRLfile $T/norte.crl
dio=0
openssl verify "${cadena[@]}" $T/reloj-07.crt -crl_check -CRLfile $T/norte.crl > salida 2>&1 || dio=$?
echo "[código de salida: $dio]"
[[ $dio == 2 ]] || falla 'el código de salida cambió'
echo '-- un certificado nuevo para el mismo reloj'
bash emitir.sh norte reloj-07b reloj
verificar ok "${cadena[@]}" -crl_check -CRLfile $T/norte.crl $T/reloj-07b.crt

echo '== lectura 3: la raíz revocó a norte, y el que se presenta es el reloj'
export LIGA=$tmp/otra
bash crear.sh
bash revocar.sh raiz norte CACompromise
bash publicar.sh raiz raiz.crl
bash publicar.sh norte norte.crl
cd otra
listas=(-CRLfile norte.crl -CRLfile raiz.crl)
verificar ok -trusted raiz.crt -untrusted norte.crt -crl_check "${listas[@]}" reloj-07.crt
verificar 23 -trusted raiz.crt -untrusted norte.crt -crl_check_all "${listas[@]}" reloj-07.crt
cd ..
unset LIGA

echo '== parte 5'
cp aceptar.sh entregado.sh
# con OPCIONES: escribe un aceptar.sh con esas opciones antes del certificado.
con() {
    while IFS= read -r renglon; do
        [[ $renglon != '    "$certificado"' ]] || printf '    %s \\\n' "$1"
        printf '%s\n' "$renglon"
    done < entregado.sh > aceptar.sh
}
# revisar CUANTOS NOMBRE: check.sh tiene que marcar esa cantidad de casos.
revisar() {
    local dio=0
    echo "-- check.sh: $2"
    bash check.sh > salida 2>&1 || dio=$?
    cat salida
    if [[ $1 == 0 ]]; then
        [[ $dio == 0 ]] && grep -q '^Todo coincide: 9 casos$' salida || falla "$2: tenía que pasar"
    else
        [[ $dio == 1 && $(grep -c '^REVISAR' salida) == "$1" ]] || falla "$2: se esperaban $1 casos para revisar"
    fi
}
uno='-CRLfile "$carpeta/norte.crl"' dos='-CRLfile "$carpeta/raiz.crl"'
revisar 5 'como se entrega'
con "-crl_check $uno"
revisar 2 'mira solo la lista de norte'
con "-crl_check_all $uno $dos"
revisar 0 'resuelto'

echo '-- otra solución que cumple: dos comprobaciones separadas'
cat > aceptar.sh <<'OTRA'
c=$1
if openssl verify -crl_check -CRLfile "$c/raiz.crl" -trusted "$c/raiz.crt" "$c/cadena.pem" &&
    openssl verify -crl_check -CRLfile "$c/norte.crl" -trusted "$c/raiz.crt" -untrusted "$c/cadena.pem" "$2"
then echo ACEPTA; else echo RECHAZA; fi
OTRA
revisar 0 'dos comprobaciones'
echo '-- otra solución que cumple: las dos listas en un archivo'
cat > aceptar.sh <<'OTRA'
c=$1
if [[ ! -s $c/norte.crl || ! -s $c/raiz.crl ]]; then echo RECHAZA; exit 1; fi
if cat "$c/norte.crl" "$c/raiz.crl" |
    openssl verify -x509_strict -CAfile "$c/raiz.crt" -untrusted "$c/cadena.pem" -crl_check_all -CRLfile /dev/stdin "$2"
then echo ACEPTA; else echo RECHAZA; exit 1; fi
OTRA
revisar 0 'las dos listas juntas'

# Cada versión tiene una falla que alguien puede cometer, y el verificador la tiene que ver.
con "$uno $dos"
revisar 3 'carga las listas y no pide mirarlas'
con "-crl_check $uno $dos"
revisar 1 'no mira si la raíz revocó a norte'
con "-crl_check_all $uno"
revisar 2 'pide todas las listas y da una sola'
sed 's/-untrusted/-trusted/' entregado.sh > aceptar.sh
revisar 6 'confía en la cadena que vino de afuera'
sed 's/^    "\$certificado"$/    "$certificado" -crl_check_all -CRLfile "$carpeta\/norte.crl" -CRLfile "$carpeta\/raiz.crl"/' entregado.sh > aceptar.sh
revisar 2 'las opciones van después del certificado'
sed 's/^if openssl/if ! openssl/; s/^    "\$certificado"$/    "$certificado" -crl_check_all 2>\&1 | grep -v OK/' entregado.sh > aceptar.sh
bash check.sh > salida 2>&1 && falla 'pasó uno que busca la palabra OK'
cat > aceptar.sh <<'MAL'
c=$1 opciones=()
if [[ -f $c/norte.crl ]]; then opciones+=(-crl_check -CRLfile "$c/norte.crl"); fi
if [[ -f $c/norte.crl && -f $c/raiz.crl ]]; then opciones+=(-crl_check_all -CRLfile "$c/raiz.crl"); fi
if openssl verify -trusted "$c/raiz.crt" -untrusted "$c/cadena.pem" ${opciones[@]+"${opciones[@]}"} "$2"
then echo ACEPTA; else echo RECHAZA; fi
MAL
revisar 2 'si falta una lista, sigue de largo'
echo 'echo ACEPTA' > aceptar.sh
revisar 7 'acepta todo'
echo 'echo RECHAZA' > aceptar.sh
revisar 2 'rechaza todo'
echo 'if' > aceptar.sh
rechaza 'error de escritura' bash check.sh

echo '== con un openssl que no sirve'
mkdir falso
printf '#!/bin/sh\necho LibreSSL 3.3.6\n' > falso/openssl
chmod +x falso/openssl
con_otro() { PATH="$tmp/falso:$PATH" bash "$@"; }
rechaza 'dice: LibreSSL 3.3.6' con_otro emitir.sh norte reloj-10 reloj
echo '== todo bien'
