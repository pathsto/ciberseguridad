#!/usr/bin/env bash
# Arma un reino de Kerberos de prueba en la carpeta trabajo/ y arranca su KDC, solo para esta máquina.
# Uso: bash crear.sh        Si el puerto 7088 está ocupado: PUERTO=7089 bash crear.sh
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
umask 077 # lo que se crea lo puede leer solo tu usuario: hay claves
PATH=$PATH:/usr/sbin
puerto=${PUERTO:-7088}
reino=MAREAS.EXAMPLE

[[ $(id -u) != 0 ]] || { echo 'Corré esto con tu usuario, sin sudo.' >&2; exit 1; }
for programa in krb5kdc kdb5_util kadmin.local kinit; do
    command -v "$programa" > /dev/null || { echo "Falta el programa $programa. Mirá «Instalarlo» en el README." >&2; exit 1; }
done
if [[ -e trabajo ]]; then
    echo 'Ya hay un reino en trabajo/. Para volver a arrancarlo: bash kdc.sh arrancar' >&2
    echo 'Para empezar de cero: bash kdc.sh apagar y después rm -r trabajo' >&2
    exit 1
fi
mkdir -p trabajo/{kdc,tickets,servicios/planillas,servicios/boyas}
t=$PWD/trabajo

# Lo que lee todo programa que usa Kerberos: quién es el KDC del reino y cuánto pueden diferir los relojes.
cat > trabajo/krb5.conf <<FIN
[libdefaults]
    default_realm = $reino
    dns_lookup_kdc = false
    dns_lookup_realm = false
    dns_canonicalize_hostname = false
    qualify_shortname = ""
    ticket_lifetime = 8h
    clockskew = 30
[realms]
    $reino = {
        kdc = 127.0.0.1:$puerto
    }
[logging]
    kdc = FILE:$t/kdc/registro.log
    admin_server = FILE:$t/kdc/administracion.log
    default = FILE:$t/kdc/otros.log
FIN
# Lo que lee solo el KDC. Escucha en 127.0.0.1: otra máquina no llega.
cat > trabajo/kdc.conf <<FIN
[kdcdefaults]
    kdc_listen = 127.0.0.1:$puerto
    kdc_tcp_listen = 127.0.0.1:$puerto
[realms]
    $reino = {
        database_name = $t/kdc/base
        key_stash_file = $t/kdc/clave-maestra
        acl_file = ""
        max_life = 8h
        max_renewable_life = 0
        supported_enctypes = aes256-cts-hmac-sha384-192:normal
        default_principal_flags = +preauth
    }
FIN
export KRB5_CONFIG=$t/krb5.conf KRB5_KDC_PROFILE=$t/kdc.conf LC_ALL=C.UTF-8

azar() { od -An -N"$1" -tx1 /dev/urandom | tr -d ' \n'; }
administrar() {
    kadmin.local -q "$1" >> trabajo/kdc/armado.txt 2>&1 && return
    echo 'No se pudo armar el reino:' >&2
    tail -n 3 trabajo/kdc/armado.txt >&2
    exit 1
}

# La base del reino, cifrada con una clave maestra al azar que queda en trabajo/kdc/clave-maestra.
maestra=$(azar 24)
printf '%s\n%s\n' "$maestra" "$maestra" | kdb5_util create -s -r "$reino" > trabajo/kdc/armado.txt 2>&1 \
    || { cat trabajo/kdc/armado.txt >&2; exit 1; }
unset maestra

# Dos personas, con una contraseña inventada para esta práctica.
for persona in celia omar; do
    clave=bajamar-$(azar 3)
    administrar "add_principal -pw $clave $persona"
    printf '%-6s %s\n' "$persona" "$clave" >> trabajo/contrasenas.txt
done
# Dos servicios, cada uno con una clave al azar en su propio keytab y su lista de quién puede usarlo.
for servicio in planillas boyas; do
    administrar "add_principal -randkey $servicio/faro.example"
    administrar "ktadd -k $t/servicios/$servicio/keytab $servicio/faro.example"
    printf 'celia@%s\nomar@%s\n' "$reino" "$reino" > "trabajo/servicios/$servicio/permitidos.txt"
done
for esperado in celia omar planillas/faro.example boyas/faro.example; do
    kadmin.local -q "get_principal $esperado" 2>&1 | grep -q "^Principal: $esperado@" \
        || { echo "No se pudo crear $esperado. Mirá trabajo/kdc/armado.txt" >&2; exit 1; }
done
if [[ -f respuestas.txt ]]; then cp respuestas.txt trabajo/respuestas.txt; chmod u+rw trabajo/respuestas.txt; fi

bash kdc.sh arrancar
echo "Reino $reino listo. Contraseñas de práctica, en trabajo/contrasenas.txt:"
cat trabajo/contrasenas.txt
