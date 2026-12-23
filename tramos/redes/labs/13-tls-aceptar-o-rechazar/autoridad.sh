#!/usr/bin/env bash
# Crea dos autoridades de prueba y cinco certificados. Leelo antes de correrlo.
# Todo queda en una carpeta temporal nueva, fuera del repositorio: hay claves privadas.
# Uso: bash autoridad.sh
set -euo pipefail
cd "$(dirname "$0")"
[[ $(openssl version) == 'OpenSSL '[3-9]* ]] ||
    { echo "Hace falta OpenSSL 3 o posterior, y este es: $(openssl version)" >&2; exit 1; }
umask 077 # lo que se crea acá lo puede leer solo tu usuario

carpeta=$(mktemp -d "${TMPDIR:-/tmp}/tls13-XXXXXX")
export TLS13=$carpeta

cat > "$carpeta/autoridad.cnf" <<'FIN'
[req]
distinguished_name = quien
x509_extensions = autoridad
[quien]
[autoridad]
basicConstraints = critical,CA:TRUE
keyUsage = critical,keyCertSign,cRLSign
subjectKeyIdentifier = hash
FIN

# nueva_autoridad ARCHIVO NOMBRE
# Un par de claves y un certificado que se firma a sí mismo: es el punto de partida.
nueva_autoridad() {
    openssl req -x509 -config "$carpeta/autoridad.cnf" -newkey ec -pkeyopt ec_paramgen_curve:P-384 -noenc \
        -keyout "$carpeta/$1.key" -out "$carpeta/$1.crt" \
        -subj "/CN=$2" -days 3650 2> "$carpeta/registro.txt" ||
        { cat "$carpeta/registro.txt" >&2; exit 1; }
}
nueva_autoridad club 'Autoridad de prueba del club'
nueva_autoridad ajena 'Otra autoridad de prueba'

# emitir.sh ARCHIVO NOMBRE AUTORIDAD [DESDE HASTA]
bash emitir.sh bueno reservas.remo.test club
bash emitir.sh nombre turnos.remo.test club
bash emitir.sh vencido reservas.remo.test club 20240101000000Z 20240331235959Z
bash emitir.sh ajeno reservas.remo.test ajena
bash emitir.sh doble turnos.remo.test club 20240101000000Z 20240331235959Z

echo
echo 'Copiá esta línea en cada terminal que uses:'
echo "export TLS13='$carpeta'"
