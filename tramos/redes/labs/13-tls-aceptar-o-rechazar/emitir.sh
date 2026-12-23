#!/usr/bin/env bash
# Emite un certificado: la autoridad firma un nombre, una clave pública y dos fechas.
# Uso: bash emitir.sh ARCHIVO NOMBRE AUTORIDAD [DESDE HASTA]
# Si son varios nombres, van separados por comas y sin espacios.
# Las fechas van como 20240101000000Z. Sin fechas, vale desde ahora y por 3650 días.
# Si el certificado ya existe, lo reemplaza por uno nuevo, con otra clave.
set -euo pipefail
umask 077

if [[ $# != 3 && $# != 5 ]]; then
    echo 'Uso: bash emitir.sh ARCHIVO NOMBRE AUTORIDAD [DESDE HASTA]' >&2
    exit 1
fi
archivo=$1 nombre=$2 autoridad=$3
carpeta=${TLS13:?Falta la variable TLS13: copiá la línea que mostró autoridad.sh}
[[ $archivo =~ ^[a-z]+$ && $archivo != club && $archivo != ajena ]] ||
    { echo 'ARCHIVO va en minúsculas y no puede ser club ni ajena, que son las autoridades.' >&2; exit 1; }
[[ $nombre =~ ^[a-z0-9.*-]+(,[a-z0-9.*-]+)*$ ]] || { echo 'NOMBRE tiene un signo que no va.' >&2; exit 1; }
[[ -f $carpeta/$autoridad.key ]] || { echo "No encuentro la autoridad $autoridad en $carpeta" >&2; exit 1; }
if [[ $# == 5 ]]; then fechas=(-startdate "$4" -enddate "$5"); else fechas=(-days 3650); fi

trabajo=$(mktemp -d "$carpeta/emision-XXXXXX")
trap 'rm -rf "$trabajo"' EXIT
touch "$trabajo/indice.txt"
cat > "$trabajo/reglas.cnf" <<FIN
[req]
distinguished_name = pedido
[ca]
default_ca = prueba
[prueba]
database = $trabajo/indice.txt
new_certs_dir = $trabajo
rand_serial = yes
default_md = sha256
policy = pedido
x509_extensions = servidor
[pedido]
commonName = optional
[servidor]
subjectAltName = DNS:${nombre//,/,DNS:}
basicConstraints = critical,CA:FALSE
extendedKeyUsage = serverAuth
authorityKeyIdentifier = keyid
FIN

# 1. El servidor crea su par de claves y un pedido de firma. La clave privada no se manda.
# 2. La autoridad firma con su propia clave privada. El nombre lo fija ella, en reglas.cnf.
{
    openssl req -new -config "$trabajo/reglas.cnf" -newkey ec -pkeyopt ec_paramgen_curve:P-256 -noenc \
        -keyout "$trabajo/nueva.key" -out "$trabajo/pedido.csr" -subj "/CN=servidor de prueba" &&
    openssl ca -batch -notext -config "$trabajo/reglas.cnf" \
        -cert "$carpeta/$autoridad.crt" -keyfile "$carpeta/$autoridad.key" \
        "${fechas[@]}" -in "$trabajo/pedido.csr" -out "$trabajo/nuevo.crt"
} 2> "$trabajo/registro.txt" || { cat "$trabajo/registro.txt" >&2; exit 1; }

mv "$trabajo/nueva.key" "$carpeta/$archivo.key"
mv "$trabajo/nuevo.crt" "$carpeta/$archivo.crt"
echo "Emitido $archivo.crt para $nombre, firmado por $autoridad"
