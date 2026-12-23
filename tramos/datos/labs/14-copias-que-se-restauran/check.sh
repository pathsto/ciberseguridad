#!/usr/bin/env bash
# Revisa tus copias. Sin nada, las de SQLite; con «postgres», la base restaurada en PostgreSQL.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
case "${1:-sqlite}" in
    sqlite) python3 orquideas.py revisar ;;
    postgres) bash postgres/revisar.sh ;;
    *) echo 'Uso: bash check.sh [postgres]' >&2; exit 2 ;;
esac
