#!/usr/bin/env sh
# Para quien mantiene la clase: resuelve la práctica de punta a punta. No lo abras antes de terminarla.
# Trabaja en una carpeta temporal y la borra al salir. No usa red ni instala nada.
exec "${PYTHON:-python3}" -B "$(dirname "$0")/probar.py"
