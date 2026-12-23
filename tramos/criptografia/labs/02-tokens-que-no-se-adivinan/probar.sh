#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica en una carpeta temporal.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d "${TMPDIR:-/tmp}/tokens.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
cp -R ./*.py ./*.sh plantillas "$tmp/"
cd "$tmp"

fallar() { echo "FALLÓ: $*" >&2; exit 1; }
# esperar <código> <texto> <comando>...: tiene que salir con ese código y decir ese texto.
esperar() {
    local codigo=$1 texto=$2 estado=0; shift 2
    "$@" > salida.txt 2>&1 || estado=$?
    [[ $estado == "$codigo" ]] || { cat salida.txt; fallar "salió con $estado y no con $codigo: $*"; }
    grep -Fq -- "$texto" salida.txt || { cat salida.txt; fallar "no dijo «$texto»: $*"; }
}
# agregar <línea de la plantilla> <código>: pone el código después de esa línea.
agregar() {
    python3 - "$1" "$2" <<'FIN'
import sys
ruta = "trabajo/busqueda.py"
texto = open(ruta, encoding="utf-8").read()
linea = sys.argv[1] + "\n"
assert texto.count(linea) == 1, linea
open(ruta, "w", encoding="utf-8").write(texto.replace(linea, linea + sys.argv[2] + "\n"))
FIN
}
en_buscar='        # devolver la semilla y la cantidad de intentos.'
en_bits='    # FALTA: calcular cuántos códigos distintos hay y pasarlo a bits.'

python3 --version
echo '1. Antes de completar nada'
esperar 2 'corré antes python3 preparar.py' python3 comprobar.py
esperar 2 'corré antes python3 preparar.py' python3 buscar.py segundos 00000000000000000000000000000000 1 2
esperar 0 'Listo' bash preparar.sh
esperar 1 'no lo toco' python3 preparar.py
esperar 1 'Para revisar: 6' bash check.sh

echo '2. Errores que tiene que notar comprobar.py'
cp trabajo/busqueda.py plantilla.py
agregar "$en_buscar" $'        if con_semilla(semilla) == token:\n            return intentos, semilla'
esperar 1 'en ese orden' python3 comprobar.py
cp plantilla.py trabajo/busqueda.py
agregar "$en_buscar" $'        if con_semila(semilla) == token:\n            return semilla, intentos'
esperar 1 'Python se detuvo con NameError' python3 comprobar.py
cp plantilla.py trabajo/busqueda.py
agregar "$en_buscar" $'\tif con_semilla(semilla) == token:\n\t\treturn semilla, intentos'
esperar 1 'TabError' python3 comprobar.py
# Una lista funciona igual que dos valores separados por una coma.
cp plantilla.py trabajo/busqueda.py
agregar "$en_buscar" $'        if con_semilla(semilla) == token:\n            return [semilla, intentos]'
sed 's/return None, intentos/return [None, intentos]/' trabajo/busqueda.py > lista.py
mv lista.py trabajo/busqueda.py
esperar 1 'Para revisar: 3' python3 comprobar.py

echo '3. La práctica resuelta'
cp plantilla.py trabajo/busqueda.py
agregar "$en_buscar" $'        if con_semilla(semilla) == token:\n            return semilla, intentos'
esperar 1 'Para revisar: 3' python3 comprobar.py
agregar "$en_bits" '    return math.log2(simbolos ** largo)'
esperar 0 'Las dos funciones hacen lo que se pide.' bash check.sh

echo '4. Un token de cada clase, fabricado y buscado'
generar() {
    echo "-- generar.py $1"
    python3 generar.py "$1" | tee generado.txt
    token=$(awk '/^token/ {print $2}' generado.txt)
    hora=$(awk '/^hora/ {print $3}' generado.txt)
}
# buscar <texto esperado> <modo> <token> <desde> <hasta>
buscar() {
    local texto=$1; shift
    echo "-- buscar.py $1, de $3 a $4"
    python3 buscar.py "$@" | tee salida.txt
    grep -Fq -- "$texto" salida.txt || fallar "se esperaba «$texto»"
}
generar segundos
buscar 'Apareció' segundos "$token" $((hora - 3600)) $((hora + 3600))
buscar 'Apareció' segundos "$token" "$hora" $((hora + 1799))
generar secrets
buscar 'No apareció. Intentos: 7201' segundos "$token" $((hora - 3600)) $((hora + 3600))
generar milisegundos
buscar 'No apareció. Intentos: 7201' segundos "$token" $((hora - 3600)) $((hora + 3600))
buscar 'Apareció' milisegundos "$token" "$hora" $((hora + 1799))

echo '5. Las salidas guardadas en la práctica se repiten con esta versión de Python'
buscar 'semilla 1798047348 en el intento 3949' segundos 3870a237ed18fd659bd4fb83552f474b 1798043400 1798050600
buscar 'semilla 1798047348 en el intento 349' segundos 3870a237ed18fd659bd4fb83552f474b 1798047000 1798048799
buscar 'No apareció. Intentos: 7201' segundos 280e24f15a182cf0413e3de09887dbc0 1798043400 1798050600
buscar 'No apareció. Intentos: 7201' segundos 387f737d9c16da068af416509fdbf20d 1798043400 1798050600
buscar 'semilla 1798047349300 en el intento 349301' milisegundos 387f737d9c16da068af416509fdbf20d 1798047000 1798048799

echo '6. Datos mal escritos'
esperar 2 'Uso:' python3 generar.py
esperar 2 'Uso:' python3 buscar.py segundos "$token"
esperar 2 'este tiene 3' python3 buscar.py segundos abc 1 2
esperar 2 'números enteros' python3 buscar.py segundos "$token" 1.798 2
esperar 2 'no hay nada para probar' python3 buscar.py segundos "$token" 2 1
echo 'Laboratorio probado.'
