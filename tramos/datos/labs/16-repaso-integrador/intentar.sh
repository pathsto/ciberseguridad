#!/usr/bin/env bash
# Entra a la base del taller con un rol, prueba una instrucción y la deshace.
# Uso: bash intentar.sh <rol> "<instrucción>"
set -euo pipefail
if [[ $# != 2 ]]; then
    echo 'Uso: bash intentar.sh <rol> "<instrucción>"' >&2
    exit 2
fi
lab=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
[[ -f "$lab/trabajo/entorno" ]] || { echo 'Falta el servidor: corré bash servidor.sh iniciar.' >&2; exit 2; }
# shellcheck disable=SC1091
. "$lab/trabajo/entorno"
# Sin el punto y coma del final: otro más abajo mandaría una instrucción vacía, que da 00000.
sql=${2%"${2##*[![:space:]]}"}
sql=${sql%;}
echo "rol: $1"
psql -X -U "$1" 2>&1 <<S2
\\set QUIET on
BEGIN;
\\set QUIET off
$sql
;
\\echo código: :SQLSTATE
\\set QUIET on
ROLLBACK;
S2
