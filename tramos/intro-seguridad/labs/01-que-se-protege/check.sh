#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/trabajo"
if ! command -v sha256sum >/dev/null; then sha256sum() { shasum -a 256 "$@"; }; fi
values=()
for field in integridad exposicion copia; do
    value=$(awk -v field="$field" '
        $0 ~ "^[[:blank:]]*" field "[[:blank:]]*=" {
            sub(/^[^=]*=[[:blank:]]*/, "")
            sub(/[[:blank:]\r]+$/, "")
            print
            n++
        }
        END { if (n != 1) exit 1 }
    ' respuestas.txt) || { echo "Se necesita una sola línea $field="; exit 1; }
    [[ -n "$value" && "$value" != *$'\n'* ]] || { echo "Revisá la línea $field"; exit 1; }
    values+=("${value##*/}")
done
actual=$(printf '%s\n' "${values[@]}" | sha256sum | cut -d' ' -f1)
if [[ "$actual" != "$(cat .control)" ]]; then
    echo 'El conjunto no coincide. Revisá los hashes, los permisos y las copias.'
    exit 1
fi
echo 'Coinciden los tres nombres. Falta justificar cada uno con evidencia.'
