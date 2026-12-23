#!/usr/bin/env bash
# Una autoridad firma su lista de revocación (CRL), con todo lo que anotó hasta ahora. Vale 7 días.
# Uso: bash publicar.sh AUTORIDAD ARCHIVO
source "$(dirname "$0")/comun.sh"
[[ $# == 2 && $2 == *.crl ]] || aviso 'Uso: bash publicar.sh AUTORIDAD ARCHIVO.crl'
tiene_que_estar "$1.key"
con_registro "$1" -gencrl -crldays 7 -crlexts lista -out "$2"
echo "$1 publicó $2"
