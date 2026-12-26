#!/bin/sh
# Mantenimiento: arma un proyecto con las soluciones publicadas y prueba el sorteo y el verificador.
# Lee clases/09-explicarlo-y-sostenerlo-ante-preguntas y las demás clases del tramo. No abre la web
# ni instala nada.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B "$lab/probar.py" "$tmp"
