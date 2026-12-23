#!/usr/bin/env bash
# Comprueba la práctica.
#   sudo bash check.sh        en tu máquina virtual: carga el perfil instalado y prueba los dos lados
#   bash check.sh archivo     sin máquina virtual: solo lee trabajo/anillado-resumen
set -euo pipefail
cd "$(dirname "$0")"
perfil=/etc/apparmor.d/anillado-resumen
mio=trabajo/anillado-resumen

if [[ ${1:-} == archivo ]]; then
    [[ -f $mio ]] || { echo "Falta $mio: es el perfil que escribís vos." >&2; exit 2; }
    exec python3 -B revisar.py archivo "$mio"
fi
[[ $# == 0 ]] || { echo 'Uso: sudo bash check.sh, o bash check.sh archivo' >&2; exit 2; }
[[ $(id -u) == 0 ]] || { echo 'Hace falta root: sudo bash check.sh' >&2; exit 2; }
[[ -e /var/lib/anillado-07 ]] || { echo 'Primero corré: sudo bash caso.sh crear' >&2; exit 2; }

mal=0
revisar() { echo "REVISAR  $*"; mal=1; }

echo '== el perfil'
[[ -f $perfil ]] || { revisar "falta $perfil: copiá ahí tu perfil"; exit 1; }
if [[ -f $mio ]] && ! cmp -s "$mio" "$perfil"; then echo "OJO  $mio es distinto del instalado: se prueba el instalado."; fi
# Se carga de nuevo para probar lo que dice el archivo, y no una versión anterior que quedó en el kernel.
if ! apparmor_parser -r "$perfil"; then revisar 'apparmor_parser no lo acepta: el motivo está arriba'; exit 1; fi
modo=$(sed -nE 's/^anillado-resumen \((.*)\)$/\1/p' /sys/kernel/security/apparmor/profiles)
case $modo in
    enforce) echo 'BIEN  está cargado en modo enforce.' ;;
    '') revisar 'no hay ningún perfil cargado con el nombre anillado-resumen'; exit 1 ;;
    *) revisar "está cargado en modo $modo" ;;
esac

echo '== el programa, corrido por root'
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
rm -f /srv/anillado/informes/resumen.txt
if LC_ALL=C.UTF-8 /opt/anillado/resumen.py > "$tmp/salida.txt" 2>&1 && [[ -s /srv/anillado/informes/resumen.txt ]]; then
    echo 'BIEN  escribe el informe.'
else
    revisar 'no pudo escribir el informe:'
    cat "$tmp/salida.txt"
fi
if grep -q 'ubicaciones leídas' "$tmp/salida.txt"; then revisar 'el programa leyó las ubicaciones de los nidos'; fi

echo '== la sonda, con tu perfil'
if bash sonda.sh > "$tmp/sonda.txt" 2>&1; then
    python3 -B revisar.py sonda "$tmp/sonda.txt" || mal=1
else
    revisar 'la sonda no arrancó con este perfil:'
    cat "$tmp/sonda.txt"
fi
exit "$mal"
