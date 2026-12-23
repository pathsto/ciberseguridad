#!/usr/bin/env bash
# Crea trabajo/, con la función para completar y el archivo de respuestas.
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
if [[ -e $destino ]]; then
    echo "Ya existe $destino. Para empezar de nuevo, cambiale el nombre a esa carpeta." >&2
    exit 1
fi
mkdir -p "$destino"
cp acceso.py "$destino/acceso.py"
cat > "$destino/respuestas.txt" <<'FIN'
# Una línea por pedido: número, permitido o negado, y la entrada que lo definió.
# Si no lo definió ninguna, escribí ninguna. Por ejemplo: 9 permitido 4
# In English: request number, allowed or denied, and the entry (or none).
FIN
echo "Listo: $destino/acceso.py y $destino/respuestas.txt"
