#!/usr/bin/env bash
# Crea trabajo/ con la base y un archivo por pedido.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
if [[ -e trabajo || -L trabajo ]]; then
    # Una carpeta vacía se puede usar; una con archivos, no.
    if [[ -L trabajo || ! -d trabajo ]] || ! contenido=$(ls -A trabajo) || [[ -n $contenido ]]; then
        echo 'Ya hay algo en trabajo. Guardalo en otro lugar antes de empezar de nuevo.' >&2
        exit 1
    fi
fi
mkdir -p trabajo
python3 - <<'PY'
import sqlite3
from pathlib import Path

base = sqlite3.connect("trabajo/funicular.db")
base.executescript(Path("funicular.sql").read_text(encoding="utf-8"))
base.close()
PY
for n in 1 2 3 4; do
    echo "-- Pedido $n. Escribí tu consulta abajo de esta línea y terminala con ;" > "trabajo/p$n.sql"
done
echo 'Listo: la base está en trabajo/funicular.db y los pedidos van en trabajo/p1.sql a p4.sql.'
