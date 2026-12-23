#!/usr/bin/env bash
# Copia en trabajo/ los registros de este arranque que usa la práctica. No cambia los originales.
#   sudo bash recolectar.sh
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C.UTF-8 PATH="$PATH:/usr/sbin:/sbin"
[[ $(id -u) == 0 ]] || { echo 'Hace falta root para leer los registros: sudo bash recolectar.sh' >&2; exit 1; }
[[ -d trabajo ]] || { echo 'Falta trabajo/. Primero, sin sudo: bash preparar.sh' >&2; exit 1; }
maia=$(id -u maia)
journalctl -b --no-pager -o json \
    --output-fields=MESSAGE,SYSLOG_IDENTIFIER,_PID,_UID,_COMM,_EXE,_CMDLINE,_AUDIT_SESSION,_AUDIT_LOGINUID,_SYSTEMD_UNIT,_TRANSPORT,_HOSTNAME,_SOURCE_REALTIME_TIMESTAMP \
    SYSLOG_IDENTIFIER=sshd + SYSLOG_IDENTIFIER=sshd-session + SYSLOG_IDENTIFIER=sudo + _UID="$maia" \
    > trabajo/journal.jsonl
ausearch --input-logs --start boot --raw > trabajo/audit.log
# Última modificación, tamaño y nombre.
stat -c '%.Y %s %n' /srv/fundicion/aleaciones.txt > trabajo/planilla.txt
if [[ -n ${SUDO_UID:-} ]]; then chown "$SUDO_UID:$SUDO_GID" trabajo/{journal.jsonl,audit.log,planilla.txt}; fi
chmod 600 trabajo/{journal.jsonl,audit.log}
wc -l trabajo/journal.jsonl trabajo/audit.log
echo 'Listo. Son registros de tu máquina: no los publiques.'
