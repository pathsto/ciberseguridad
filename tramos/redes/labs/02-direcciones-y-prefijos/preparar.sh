#!/usr/bin/env bash
# Crea trabajo/ con un archivo por caso para escribir los repartos.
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
for caso in escuela cooperativa; do
    {
        echo '# Un renglón por red: el nombre, un espacio y la red con su prefijo.'
        echo '# Ejemplo, para una red que no es de este caso: patio 192.168.99.0/28'
    } > "trabajo/$caso.txt"
done
echo 'Listo: escribí tus repartos en trabajo/escuela.txt y trabajo/cooperativa.txt.'
