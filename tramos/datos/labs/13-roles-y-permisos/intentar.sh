#!/usr/bin/env bash
# Entra con un rol, prueba una instrucción y la deshace.
# Uso: bash intentar.sh <rol> "<instrucción>"
set -euo pipefail
if [[ $# != 2 ]]; then
    echo 'Uso: bash intentar.sh <rol> "<instrucción>"' >&2
    exit 2
fi
# Sin el punto y coma del final: otro más abajo mandaría una instrucción vacía, que da 00000.
sql=${2%"${2##*[![:space:]]}"}
sql=${sql%;}
lab=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
export PGHOST=${PGHOST:-localhost} PGDATABASE=${PGDATABASE:-mapoteca} PGPASSFILE=${PGPASSFILE:-$lab/trabajo/claves}
echo "rol: $1"
# BEGIN abre una transacción y ROLLBACK la deshace: la base queda como estaba.
psql -X -w -U "$1" 2>&1 <<S
\\set QUIET on
BEGIN;
\\set QUIET off
$sql
;
\\echo código: :SQLSTATE
\\set QUIET on
ROLLBACK;
S
