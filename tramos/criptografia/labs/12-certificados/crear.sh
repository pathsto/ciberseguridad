#!/usr/bin/env bash
# Crea la raíz de la Liga, la autoridad intermedia norte y el certificado de un reloj.
# Uso: bash crear.sh
source "$(dirname "$0")/comun.sh"
[[ ! -e $carpeta/raiz.crt ]] || aviso 'Ya hay autoridades en trabajo/. Para empezar de nuevo, borrá esa carpeta.'
mkdir -p "$carpeta"

# La raíz se firma a sí misma: nadie responde por ella. Por eso hay que confiar en ella de antemano.
clave_nueva raiz
callado openssl req -x509 -new -key "$carpeta/raiz.key" -subj "/CN=raiz" -days 3650 \
    -config <(printf '[req]\ndistinguished_name = nombre\n[nombre]\n'; cat "$aca/limites.cnf") \
    -extensions raiz -out "$carpeta/raiz.crt"
echo 'raiz firmó a raiz, con los límites de [raiz]'

bash "$aca/emitir.sh" raiz norte intermedia
bash "$aca/emitir.sh" norte reloj-07 reloj
