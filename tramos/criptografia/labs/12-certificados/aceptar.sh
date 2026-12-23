#!/usr/bin/env bash
# Decide si la mesa de la Liga acepta el certificado que presenta un reloj.
# Uso: bash aceptar.sh CARPETA CERTIFICADO
#
# En CARPETA están:
#   raiz.crt     la única autoridad en la que la mesa confía de antemano
#   cadena.pem   los certificados que trajo el reloj para llegar a la raíz: vienen de afuera
#   norte.crl    la lista de revocación de norte que tiene la mesa
#   raiz.crl     la lista de revocación de la raíz que tiene la mesa
carpeta=$1
certificado=$2

# Falta mirar las listas. Agregá tus opciones antes de "$certificado".
# La barra \ al final de un renglón dice que el comando sigue en el de abajo.
if openssl verify \
    -trusted "$carpeta/raiz.crt" \
    -untrusted "$carpeta/cadena.pem" \
    "$certificado"
then
    echo ACEPTA
else
    echo RECHAZA
fi
