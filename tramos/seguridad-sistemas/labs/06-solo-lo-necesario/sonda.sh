#!/usr/bin/env bash
# Corre sonda.py con las mismas restricciones que turnos.service. No toca el servicio.
#   sudo bash sonda.sh
# Arma una unidad de paso, turnos-sonda.service: tu archivo tal cual y, al final, otro programa en lugar de turnos.py.
set -euo pipefail
[[ $(id -u) == 0 ]] || { echo 'Hace falta root: sudo bash sonda.sh' >&2; exit 2; }
[[ -f /var/lib/vivero-06/creado ]] || { echo 'Primero corré: sudo bash vivero.sh crear' >&2; exit 2; }

unidad=/run/systemd/system/turnos-sonda.service
salida=/run/turnos-sonda.txt
aviso=/tmp/aviso-de-otro-programa.txt
limpiar() { rm -f "$unidad" "$salida" "$aviso"; systemctl daemon-reload; systemctl reset-failed turnos-sonda.service 2> /dev/null || true; }
trap limpiar EXIT

systemctl daemon-reload
mkdir -p "${unidad%/*}"
systemctl cat turnos.service > "$unidad"
cat >> "$unidad" <<FIN

[Service]
Type=oneshot
Restart=no
RemainAfterExit=no
ExecStartPre=
ExecStartPost=
ExecStart=
ExecStart=/usr/bin/python3 /opt/vivero-quintral/sonda.py
StandardOutput=truncate:$salida
StandardError=journal
FIN
# Sin User=, la cuenta de DynamicUser= sale del nombre de la unidad: se pide la misma que tiene turnos.service.
if [[ $(systemctl show -P DynamicUser turnos.service) == yes && -z $(systemctl show -P User turnos.service) ]]; then
    echo 'User=turnos' >> "$unidad"
fi
rm -f "$aviso"
echo 'Un archivo que dejó otro programa.' > "$aviso"
chmod 644 "$aviso"
systemctl daemon-reload
if ! systemctl start turnos-sonda.service 2> /dev/null; then
    echo 'La sonda no arrancó con esta unidad. Lo que dice el registro:' >&2
    journalctl -u turnos-sonda.service -n 8 -o cat --no-pager >&2
    exit 1
fi
cat "$salida"
