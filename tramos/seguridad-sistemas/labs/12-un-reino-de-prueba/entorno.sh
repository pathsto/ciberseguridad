# Prepara esta terminal para el reino de prueba. No se corre: se carga, con source.
# Uso: source entorno.sh celia        (o el nombre de otra persona)
if [[ -z ${1:-} || $1 == */* ]]; then
    echo 'Falta el nombre de la persona. Por ejemplo: source entorno.sh celia' >&2
    return 1
fi
carpeta_reino=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/trabajo
if [[ ! -f $carpeta_reino/krb5.conf ]]; then
    echo 'Todavía no hay reino. Corré: bash crear.sh' >&2
    return 1
fi
export KRB5_CONFIG=$carpeta_reino/krb5.conf        # la configuración de este reino, en lugar de la del sistema
export KRB5_KDC_PROFILE=$carpeta_reino/kdc.conf    # la del KDC, para krb5kdc y kadmin.local
export KRB5CCNAME=FILE:$carpeta_reino/tickets/$1   # el archivo donde se guardan los tickets de esta persona
export LC_ALL=C.UTF-8                      # mensajes y fechas iguales a los de la clase
[[ :$PATH: == *:/usr/sbin:* ]] || PATH=$PATH:/usr/sbin
echo "Esta terminal usa el reino de prueba. Los tickets de $1 van a trabajo/tickets/$1."
unset carpeta_reino
