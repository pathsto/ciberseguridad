#!/usr/bin/env bash
# Comprueba la práctica.
#   sudo bash check.sh        en tu máquina virtual: vuelve a arrancar turnos con tu unidad y prueba los dos lados
#   bash check.sh archivo     sin máquina virtual: solo lee trabajo/turnos.service
set -euo pipefail
cd "$(dirname "$0")"

if [[ ${1:-} == archivo ]]; then
    [[ -f trabajo/turnos.service ]] || { echo 'Falta trabajo/turnos.service: es el archivo que escribís vos.' >&2; exit 2; }
    exec python3 -B revisar.py archivo trabajo/turnos.service
fi
[[ $# == 0 ]] || { echo 'Uso: sudo bash check.sh, o bash check.sh archivo' >&2; exit 2; }
[[ $(id -u) == 0 ]] || { echo 'Hace falta root: sudo bash check.sh' >&2; exit 2; }
[[ -f /var/lib/vivero-06/creado ]] || { echo 'Primero corré: sudo bash vivero.sh crear' >&2; exit 2; }

mal=0
revisar() { echo "REVISAR  $*"; mal=1; }

echo '== etiquetas'
activa=$(systemctl is-active etiquetas.service || true)
habilitada=$(systemctl is-enabled etiquetas.service 2> /dev/null || true)
if [[ $activa == active ]]; then revisar 'etiquetas sigue corriendo'; fi
if [[ $habilitada == enabled* ]]; then revisar 'etiquetas va a volver a arrancar con el equipo'; fi
if [[ $activa != active && $habilitada != enabled* ]]; then echo 'BIEN  no corre y no arranca con el equipo.'; fi

echo '== turnos contesta'
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
systemctl daemon-reload
systemctl reset-failed turnos.service 2> /dev/null || true
# «restart» puede volver sin error aunque el programa falle enseguida: lo que vale es si contesta.
systemctl restart turnos.service 2> /dev/null || true
if python3 - <<'PY'
import sys, time, urllib.error, urllib.request
CONSULTAS = "/var/lib/turnos/consultas.txt"
def renglones():
    try:
        with open(CONSULTAS, encoding="utf-8") as f:
            return len(f.readlines())
    except FileNotFoundError:
        return 0
antes = renglones()
abrir = urllib.request.build_opener(urllib.request.ProxyHandler({})).open
for intento in range(20):
    try:
        with abrir("http://127.0.0.1/", timeout=5) as r:
            texto = r.read().decode("utf-8")
        break
    except urllib.error.HTTPError as error:
        sys.exit(f"REVISAR  contesta {error.code}. Mirá: sudo journalctl -u turnos -n 20")
    except OSError:
        time.sleep(0.25)
else:
    sys.exit("REVISAR  no contesta en 127.0.0.1:80. Mirá: sudo journalctl -u turnos -n 20")
with open("/srv/vivero-quintral/planillas/semana.csv", encoding="utf-8") as f:
    if texto != f.read():
        sys.exit("REVISAR  lo que contesta no es la planilla de la semana")
if renglones() != antes + 1:
    sys.exit("REVISAR  contestó y no anotó la consulta en " + CONSULTAS)
print("BIEN  contesta con la planilla y anota la consulta.")
PY
then :; else mal=1; fi

echo '== la sonda, con tu unidad'
if bash sonda.sh > "$tmp/sonda.txt"; then
    systemctl cat turnos.service > "$tmp/unidad.txt"
    python3 -B revisar.py sonda "$tmp/sonda.txt" "$tmp/unidad.txt" || mal=1
else
    mal=1
fi
exit "$mal"
