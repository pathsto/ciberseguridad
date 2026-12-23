#!/usr/bin/env bash
# Arranca, apaga o muestra el KDC de prueba. «registro» resume los pedidos que anotó. Uso: bash kdc.sh arrancar|apagar|estado|registro
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
PATH=$PATH:/usr/sbin
t=$PWD/trabajo
[[ -f $t/kdc.conf ]] || { echo 'Todavía no hay reino. Corré: bash crear.sh' >&2; exit 1; }
export KRB5_CONFIG=$t/krb5.conf KRB5_KDC_PROFILE=$t/kdc.conf LC_ALL=C.UTF-8
direccion=$(sed -n 's/^ *kdc_listen = //p' "$t/kdc.conf")
corre() { [[ -s $t/kdc/pid ]] && [[ $(cat "/proc/$(cat "$t/kdc/pid")/comm" 2> /dev/null) == krb5kdc ]]; }
escucha() { (: < "/dev/tcp/${direccion/://}") 2> /dev/null; }

case ${1:-} in
    arrancar)
        if corre; then echo "El KDC ya corre en $direccion."; exit 0; fi
        rm -f "$t/kdc/pid"
        if escucha; then
            echo "Otro programa usa $direccion. Borrá trabajo/ y creá el reino en otro puerto: PUERTO=7089 bash crear.sh" >&2
            exit 1
        fi
        krb5kdc -P "$t/kdc/pid"
        for _ in $(seq 50); do if corre && escucha; then break; fi; sleep 0.1; done
        corre || { echo 'El KDC no arrancó. Mirá trabajo/kdc/registro.log' >&2; exit 1; }
        echo "El KDC corre y escucha solo en $direccion." ;;
    apagar)
        if corre; then
            pid=$(cat "$t/kdc/pid")
            kill "$pid"
            for _ in $(seq 50); do corre || break; sleep 0.1; done
        fi
        rm -f "$t/kdc/pid"
        echo 'El KDC está apagado.' ;;
    estado)
        if corre; then echo "El KDC corre y escucha en $direccion."; else echo 'El KDC está apagado.'; fi ;;
    registro)
        # Un renglón por pedido, sin los tipos de cifrado ni los números internos.
        sed -nE '/(AS|TGS)_REQ /{
            s/^[A-Za-z]+ +[0-9]+ ([0-9:]+) .*\): (AS|TGS)_REQ \([0-9]+ etypes \{[^}]*\}\) [^ ]+: /\1 \2_REQ /
            s/authtime [0-9]+, etypes \{[^}]*\}, //
            s/( for [^ ,]+),.*/\1/
            p
        }' "$t/kdc/registro.log" ;;
    *) echo 'Uso: bash kdc.sh arrancar|apagar|estado|registro' >&2; exit 2 ;;
esac
