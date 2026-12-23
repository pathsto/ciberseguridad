# Lo que comparten los demás. No se corre solo y no hace falta cambiarlo.
# Todo se guarda en trabajo/, o en la carpeta que diga la variable LIGA.
set -euo pipefail
aca=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
carpeta=${LIGA:-$aca/trabajo}
umask 077 # lo que se crea lo puede leer solo tu usuario: hay claves privadas

aviso() { echo "$*" >&2; exit 1; }
[[ $(openssl version 2>&1 || true) == 'OpenSSL '[3-9]* ]] ||
    aviso "Hace falta OpenSSL 3.0 o posterior, y openssl version dice: $(openssl version 2>&1 || true)"

# callado COMANDO...: no muestra nada, salvo que falle.
callado() {
    local dijo
    dijo=$("$@" 2>&1) || aviso "$dijo"
}

nombre_nuevo() {
    [[ $1 =~ ^[a-z][a-z0-9-]*$ ]] || aviso 'El nombre va en minúsculas, con números y guiones: reloj-09'
    [[ ! -e $carpeta/$1.crt ]] || aviso "Ya hay un certificado $1. Elegí otro nombre."
}
tiene_que_estar() { [[ -f $carpeta/$1 ]] || aviso "No encuentro $1. ¿Está bien escrito? ¿Corriste crear.sh?"; }

# Un par de claves nuevo, en la curva P-384.
clave_nueva() {
    callado openssl genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-384 -out "$carpeta/$1.key"
}

# La autoridad anota lo que revocó en un registro. openssl ca pide ese dato en un archivo de configuración.
con_registro() {
    local quien=$1 ajustes
    shift
    ajustes=$(mktemp -d)
    trap "rm -rf '$ajustes'" EXIT
    touch "$carpeta/$quien.registro"
    {
        printf '[ca]\ndefault_ca = autoridad\n[autoridad]\ndatabase = %s\ndefault_md = sha384\n' "$quien.registro"
        cat "$aca/limites.cnf"
    } > "$ajustes/ca.cnf"
    # openssl ca escribe en la carpeta desde donde se lo llama.
    cd "$carpeta"
    callado openssl ca -config "$ajustes/ca.cnf" -cert "$quien.crt" -keyfile "$quien.key" "$@"
}
