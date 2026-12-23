#!/usr/bin/env bash
# Lo usa check.sh. Arma otro reino en una carpeta temporal, hace cada cambio y anota qué pasó de verdad.
# No toca tu reino. No lo abras antes de terminar: muestra la práctica resuelta.
# Uso: bash medir.sh ARCHIVO
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
salida=$(realpath "$1")
carpeta=$(mktemp -d)
trap 'bash "$carpeta/kdc.sh" apagar > /dev/null 2>&1 || true; rm -rf "$carpeta"' EXIT
cp ./*.sh ./*.py "$carpeta"
cd "$carpeta"
puerto=
for candidato in $(seq 7100 7199); do
    if ! (: < "/dev/tcp/127.0.0.1/$candidato") 2> /dev/null; then puerto=$candidato; break; fi
done
[[ -n $puerto ]] || { echo 'No encontré un puerto libre entre 7100 y 7199.' >&2; exit 1; }
PUERTO=$puerto bash crear.sh > /dev/null
: > "$salida"

falla() { echo "La medición no salió como tenía que salir: $*" >&2; exit 1; }
como() { source entorno.sh "$1" > /dev/null; }
clave() { sed -n "s/^$1 *//p" trabajo/contrasenas.txt; }
entrar() { kinit "${@:2}" "$1" <<< "$(clave "$1")" > /dev/null; }
probar() { python3 pedir.py "$1" && python3 servicio.py "$1"; }
administrar() { kadmin.local -q "$1" > /dev/null 2>&1; }
# anotar FILA MOTIVO ORDEN...: sigue si la orden sale bien; corta si falla con uno de esos motivos y no otro.
anotar() {
    local fila=$1 motivos=$2 dijo
    shift 2
    if dijo=$("$@" 2>&1); then echo "$fila sigue" >> "$salida"; return; fi
    grep -qE "$motivos" <<< "$dijo" || falla "$fila: $dijo"
    echo "$fila corta" >> "$salida"
}
bien() { local dijo; dijo=$("$@" 2>&1) || falla "$*: $dijo"; }

# La baja, con tickets que duran poco para poder verlos vencer. Omar es el control: a él nada se le corta.
como omar; entrar omar; bien probar planillas
como celia; entrar celia -l 30s; bien probar planillas
inicio=$SECONDS
vence=$((inicio + 30 + 30 + 3)) # la duración, la tolerancia del reloj y un margen
administrar 'modify_principal -allow_tix celia'
anotar baja-planillas-con-el-ticket-que-tenia 'expired' probar planillas
anotar baja-boyas-con-el-ticket-inicial 'expired|revoked' probar boyas
KRB5CCNAME=FILE:$carpeta/trabajo/tickets/nuevo anotar baja-kinit-nuevo 'revoked' entrar celia
(( SECONDS < inicio + 25 )) || falla 'tardó tanto que los tickets pudieron vencer'
while (( SECONDS < vence )); do sleep 1; done
anotar vencido-planillas 'expired' probar planillas
anotar vencido-boyas 'expired' probar boyas
KRB5CCNAME=FILE:$carpeta/trabajo/tickets/nuevo anotar vencido-kinit-nuevo 'revoked' entrar celia
como omar; bien probar planillas; bien probar boyas

# La lista del servicio.
administrar 'modify_principal +allow_tix celia'
como celia; entrar celia; bien probar planillas; bien probar boyas
sed -i '/^celia@/d' trabajo/servicios/planillas/permitidos.txt
anotar lista-planillas-celia 'no está en mi lista' probar planillas
anotar lista-boyas-celia 'no está en mi lista' probar boyas
echo celia@MAREAS.EXAMPLE >> trabajo/servicios/planillas/permitidos.txt
bien probar planillas

# La clave del servicio: primero se agrega la nueva; después se saca la vieja.
administrar "ktadd -k $carpeta/trabajo/servicios/planillas/keytab planillas/faro.example"
anotar clave-con-la-vieja-celia 'RECHAZADO' probar planillas
administrar "ktremove -k $carpeta/trabajo/servicios/planillas/keytab planillas/faro.example old"
anotar clave-sin-la-vieja-celia 'RECHAZADO' probar planillas
como omar
anotar clave-sin-la-vieja-omar 'RECHAZADO' probar planillas
bien probar boyas
entrar omar; bien probar planillas # con un ticket nuevo, vuelve a entrar
