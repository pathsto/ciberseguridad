#!/usr/bin/env bash
# Entra con un rol, prueba una instrucción y la deshace.
# Uso: bash intentar.sh <rol> "<instrucción>"
set -euo pipefail
if [[ $# != 2 ]]; then
    echo 'Uso: bash intentar.sh <rol> "<instrucción>"' >&2
    exit 2
fi
lab=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
export PGHOST=${PGHOST:-localhost} PGDATABASE=${PGDATABASE:-mapoteca} PGPASSFILE=${PGPASSFILE:-$lab/trabajo/claves}
echo "rol: $1"
# BEGIN abre una transacción y ROLLBACK la deshace: la base queda como estaba.
psql -X -w -U "$1" 2>&1 <<S
\\set QUIET on
BEGIN;
\\set QUIET off
$2
;
\\echo código: :SQLSTATE
\\set QUIET on
ROLLBACK;
S
