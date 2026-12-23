#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica en una carpeta temporal.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d "${TMPDIR:-/tmp}/reparto.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
cp -R casos reparto.py preparar.sh check.sh "$tmp/"
cd "$tmp"

fallar() { echo "FALLÓ: $*" >&2; exit 1; }

# aceptar <caso> <red>...: el reparto tiene que cumplir las condiciones.
aceptar() {
    local caso=$1; shift
    printf '%s\n' "$@" > prueba.txt
    python3 reparto.py "casos/$caso.txt" prueba.txt > salida.txt 2>&1 ||
        { cat salida.txt; fallar "rechazó un reparto válido de $caso: $*"; }
}

# rechazar <código> <texto esperado> <caso> <red>...
rechazar() {
    local codigo=$1 texto=$2 caso=$3 estado=0; shift 3
    printf '%s\n' "$@" > prueba.txt
    python3 reparto.py "casos/$caso.txt" prueba.txt > salida.txt 2>&1 || estado=$?
    [[ $estado == "$codigo" ]] || { cat salida.txt; fallar "salió con $estado y no con $codigo: $*"; }
    grep -Fq -- "$texto" salida.txt || { cat salida.txt; fallar "no explicó «$texto»: $*"; }
    [[ $codigo != 1 ]] || cantidad=$(grep -c '^MAL' salida.txt)
}

# Más de un reparto es válido, también con huecos y en otro orden.
aceptar escuela 'aulas 192.168.40.0/25' 'oficina 192.168.40.128/26' 'visitas 192.168.40.192/27'
aceptar escuela 'visitas 192.168.40.32/27' 'oficina 192.168.40.64/26' 'aulas 192.168.40.128/25'
aceptar escuela 'aulas 192.168.40.0/25' 'oficina 192.168.40.192/26' 'visitas 192.168.40.128/26'
aceptar cooperativa 'planta 10.20.8.0/24' 'oficina 10.20.9.0/25' 'camaras 10.20.9.128/26'
aceptar cooperativa 'camaras 10.20.8.0/25' 'oficina 10.20.8.128/25' 'planta 10.20.9.0/24'

# Cada condición falla por separado y con un solo aviso.
uno_solo() { [[ $cantidad == 1 ]] || { cat salida.txt; fallar 'dio más de un aviso'; }; }
rechazar 1 'no está alineada' escuela 'aulas 192.168.40.0/25' 'oficina 192.168.40.160/26' 'visitas 192.168.40.224/27'
uno_solo
rechazar 1 'se pisan' escuela 'aulas 192.168.40.0/25' 'oficina 192.168.40.128/26' 'visitas 192.168.40.160/27'
uno_solo
rechazar 1 'no entra en el bloque' escuela 'aulas 192.168.40.0/25' 'oficina 192.168.40.128/26' 'visitas 192.168.41.0/27'
uno_solo
rechazar 1 'no alcanza' escuela 'aulas 192.168.40.0/25' 'oficina 192.168.40.128/27' 'visitas 192.168.40.192/27'
uno_solo
# Con la oficina mal alineada no se la compara con visitas: un solo aviso.
rechazar 1 'no está alineada' escuela 'aulas 192.168.40.0/25' 'oficina 192.168.40.160/26' 'visitas 192.168.40.192/27'
uno_solo
for largo in 31 32; do
    rechazar 1 'Una /31 sirve para un enlace' escuela 'aulas 192.168.40.0/25' 'oficina 192.168.40.128/26' "visitas 192.168.40.192/$largo"
    uno_solo
done
# 126 equipos y el router no entran en un /25; 62 y el router, tampoco en un /26.
rechazar 1 'hacen falta 127' cooperativa 'planta 10.20.8.0/25' 'oficina 10.20.9.0/25' 'camaras 10.20.9.128/26'
uno_solo
rechazar 1 'hacen falta 63' cooperativa 'planta 10.20.8.0/24' 'oficina 10.20.9.0/26' 'camaras 10.20.9.128/26'
uno_solo
rechazar 1 'visitas: falta en el reparto' escuela 'aulas 192.168.40.0/25' 'oficina 192.168.40.128/26'
rechazar 1 'patio: no es una red de este caso' escuela 'aulas 192.168.40.0/25' 'oficina 192.168.40.128/26' 'visitas 192.168.40.192/27' 'patio 192.168.40.224/27'

# Lo que no se puede leer sale con 2 y dice dónde.
rechazar 2 'va el largo del prefijo' escuela 'aulas 192.168.40.0'
rechazar 2 'va el largo del prefijo' escuela 'aulas 192.168.40.0/255.255.255.128'
rechazar 2 'no es una red IPv4' escuela 'aulas 192.168.40.0/33'
rechazar 2 'no es una red IPv4' escuela 'aulas 192.168.400.0/25'
rechazar 2 'está repetido' escuela 'aulas 192.168.40.0/25' 'aulas 192.168.40.128/25'
rechazar 2 'se esperan un nombre y un dato' escuela 'aulas 192.168.40.0 /25'

# El recorrido de quien estudia.
bash preparar.sh > /dev/null
if bash check.sh > /dev/null 2>&1; then fallar 'aceptó los archivos sin completar'; fi
if bash preparar.sh > /dev/null 2>&1; then fallar 'pisó una carpeta con trabajo'; fi
printf '%s\n' 'aulas 192.168.40.0/25' 'oficina 192.168.40.128/26' 'visitas 192.168.40.192/27' >> trabajo/escuela.txt
if bash check.sh > /dev/null 2>&1; then fallar 'aceptó un caso resuelto y otro sin completar'; fi
printf '%s\n' 'planta 10.20.8.0/24' 'oficina 10.20.9.0/25' 'camaras 10.20.9.128/26' >> trabajo/cooperativa.txt
bash check.sh
echo 'Pruebas completas.'
