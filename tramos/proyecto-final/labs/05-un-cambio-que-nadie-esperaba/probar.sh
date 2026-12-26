#!/bin/sh
# Mantenimiento: arma proyectos con las soluciones publicadas de las etapas 1 a 4, abre las cuatro
# noticias, aplica lo que publica clases/05-un-cambio-que-nadie-esperaba, abre la web en 127.0.0.1
# y prueba el verificador. No instala nada.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B "$lab/probar.py" "$tmp"
