#!/usr/bin/env bash
# La vuelta atrás: guarda la configuración de ahora y la repone sola si no la cancelás a tiempo.
# Uso: bash vuelta.sh MINUTOS      Después: bash vuelta.sh cancelar
source "$(dirname "$0")/comun.sh"
creado
copia=$servidor/copia
pendiente() { [[ -s $copia/pid ]] && kill -0 "$(cat "$copia/pid")" 2> /dev/null; }
case ${1:-} in
    cancelar)
        pendiente || aviso 'No hay ninguna vuelta atrás pendiente.'
        kill -- "-$(cat "$copia/pid")"
        rm -r "$copia"
        echo 'Cancelada: queda la configuración que está puesta.'
        ;;
    reponer) # la llama la propia espera, más abajo
        rm -r "$servidor/sshd_config.d"
        cp "$copia/sshd_config" "$servidor/sshd_config"
        cp -r "$copia/sshd_config.d" "$servidor/sshd_config.d"
        rm -r "$copia"
        bash servidor.sh recargar || bash servidor.sh iniciar
        ;;
    *)
        [[ ${1:-} =~ ^[0-9]+([.][0-9]+)?$ ]] || aviso 'Uso: bash vuelta.sh MINUTOS, o bash vuelta.sh cancelar'
        ! pendiente || aviso 'Ya hay una vuelta atrás pendiente. Cancelala antes de preparar otra.'
        rm -rf "$copia"
        mkdir "$copia"
        cp -r "$servidor/sshd_config" "$servidor/sshd_config.d" "$copia/"
        setsid bash -c 'echo $$ > "$2/pid"; sleep "$1m"; exec bash vuelta.sh reponer' espera "$1" "$copia" \
            < /dev/null > "$servidor/vuelta.txt" 2>&1 &
        # No dice que está lista hasta que la espera empezó.
        for _ in {1..50}; do
            if pendiente; then break; fi
            sleep 0.1
        done
        pendiente || aviso 'La vuelta atrás no arrancó. No cambies nada todavía y probá de nuevo.'
        echo "Dentro de $1 minutos vuelve la configuración de ahora, si no corrés: bash vuelta.sh cancelar"
        ;;
esac
