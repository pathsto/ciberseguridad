#!/usr/bin/env bash
# Arranca, recarga o detiene el servidor de práctica.
# Uso: bash servidor.sh iniciar | recargar | detener
source "$(dirname "$0")/comun.sh"
creado
# Con un error de escritura, un sshd que se recarga se apaga. Por eso se revisa antes.
revisar() { "$sshd" -t -f "$servidor/sshd_config" || aviso 'La configuración tiene un error: no cambié nada. Corregila y probá de nuevo.'; }
esperar() {
    for _ in {1..50}; do
        if corre && escucha "$(puerto)"; then return; fi
        sleep 0.1
    done
    aviso "El servidor no contesta. Mirá el final de trabajo/servidor/registro.txt"
}
case ${1:-} in
    iniciar)
        ! corre || aviso 'El servidor ya está andando.'
        revisar
        "$sshd" -f "$servidor/sshd_config" -E "$servidor/registro.txt"
        esperar
        echo "El servidor escucha en 127.0.0.1, puerto $(puerto)."
        ;;
    recargar)
        corre || aviso 'El servidor está apagado. Corré: bash servidor.sh iniciar'
        revisar
        kill -HUP "$(cat "$servidor/sshd.pid")"
        sleep 0.5
        esperar
        echo 'El servidor volvió a leer su configuración.'
        ;;
    detener)
        corre || aviso 'El servidor ya estaba apagado.'
        kill "$(cat "$servidor/sshd.pid")"
        echo 'El servidor se apagó. Las sesiones que ya estaban abiertas siguen hasta que las cierres.'
        ;;
    *) aviso 'Uso: bash servidor.sh iniciar | recargar | detener' ;;
esac
