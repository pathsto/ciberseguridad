#!/usr/bin/env bash
# Una autoridad anota en su registro que revocó un certificado. No publica nada: eso lo hace publicar.sh.
# Uso: bash revocar.sh AUTORIDAD NOMBRE MOTIVO     (MOTIVO, por ejemplo: keyCompromise)
source "$(dirname "$0")/comun.sh"
[[ $# == 3 ]] || aviso 'Uso: bash revocar.sh AUTORIDAD NOMBRE MOTIVO'
tiene_que_estar "$1.key"
tiene_que_estar "$2.crt"
serie=$(openssl x509 -in "$carpeta/$2.crt" -noout -serial)
if [[ -f $carpeta/$1.registro ]] && grep -q "^R.*${serie#serial=}" "$carpeta/$1.registro"; then
    aviso "$1 ya había anotado a $2 como revocado."
fi
con_registro "$1" -revoke "$2.crt" -crl_reason "$3"
echo "$1 anotó que revocó $2 ($3). Todavía no publicó la lista."
