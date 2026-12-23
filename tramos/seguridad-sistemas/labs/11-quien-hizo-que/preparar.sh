#!/usr/bin/env bash
# Crea trabajo/, con linea.txt para completar.
#   bash preparar.sh            para usar los registros de tu máquina virtual
#   bash preparar.sh muestra    sin máquina virtual: copia los registros de ejemplo
set -euo pipefail
cd "$(dirname "$0")"
case ${1:-} in '' | muestra) ;; *) echo 'Uso: bash preparar.sh, o bash preparar.sh muestra' >&2; exit 2 ;; esac
if [[ -n $(ls -A trabajo 2> /dev/null) ]]; then
    echo 'Ya existe trabajo/. Para empezar de nuevo, cambiale el nombre a esa carpeta.' >&2
    exit 1
fi
mkdir -p trabajo
if [[ ${1:-} == muestra ]]; then cp muestra/* trabajo/; fi
cat > trabajo/linea.txt <<'FIN'
# Seis hechos. Después del igual va la fuente y el número:
#   journal y el número entre corchetes del renglón, o audit y el número del evento.
#   Por ejemplo: journal 9000, o audit 9000
fallido =
ingreso =
sudo    =
cambio  =
abrio   =
falso   =
# Del registro SYSCALL del cambio. Solo el valor: 7, no ses=7
sesion  =
auid    =
uid     =
FIN
echo 'Listo: trabajo/linea.txt'
