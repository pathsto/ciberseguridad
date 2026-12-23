#!/usr/bin/env bash
# Alguien firma un certificado para otro. No pregunta si quien firma tiene permiso.
# Uso: bash emitir.sh QUIEN-FIRMA NOMBRE-NUEVO LIMITES     (LIMITES: intermedia o reloj)
source "$(dirname "$0")/comun.sh"
[[ $# == 3 && ($3 == intermedia || $3 == reloj) ]] || aviso 'Uso: bash emitir.sh QUIEN-FIRMA NOMBRE-NUEVO intermedia|reloj'
firma=$1 nombre=$2 limites=$3
tiene_que_estar "$firma.key"
nombre_nuevo "$nombre"

# 1. Quien pide crea su par de claves y un pedido (csr) con su nombre y su clave pública.
clave_nueva "$nombre"
callado openssl req -new -key "$carpeta/$nombre.key" -subj "/CN=$nombre" \
    -config <(printf '[req]\ndistinguished_name = nombre\n[nombre]\n') -out "$carpeta/$nombre.csr"

# 2. Quien firma agrega los límites y las fechas, y firma con su clave privada.
callado openssl x509 -req -in "$carpeta/$nombre.csr" -sha384 -days 365 \
    -CA "$carpeta/$firma.crt" -CAkey "$carpeta/$firma.key" \
    -extfile "$aca/limites.cnf" -extensions "$limites" -out "$carpeta/$nombre.crt"
rm "$carpeta/$nombre.csr"
echo "$firma firmó a $nombre, con los límites de [$limites]"
