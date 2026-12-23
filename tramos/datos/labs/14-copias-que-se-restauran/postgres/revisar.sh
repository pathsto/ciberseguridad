#!/usr/bin/env bash
# Compara la base «ensayo2» del servidor nuevo con lo que tenía «orquideario» al copiarla.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")/.."
[[ -f trabajo/pg/entorno ]] || { echo 'Falta bash postgres/servidor.sh iniciar.' >&2; exit 2; }
# shellcheck disable=SC1091
. trabajo/pg/entorno

preguntar() { psql -X -At -v ON_ERROR_STOP=1 -h "$1" -d "$2" -c "$3"; }
preguntar "$ORIGEN" orquideario 'SELECT 1' > /dev/null || { echo 'No llego a «origen». ¿Corriste servidor.sh iniciar?' >&2; exit 2; }
preguntar "$NUEVO" ensayo2 'SELECT 1' > /dev/null || { echo 'No llego a la base ensayo2 de «nuevo».' >&2; exit 2; }

mal=0
decir() {
    if [[ "$2" == "$3" ]]; then echo "bien  $1"; return; fi
    echo "MAL   $1 (con < lo que tenía la original; con >, lo que hay en ensayo2)"
    diff <(echo "$2") <(echo "$3") | sed -n 's/^[<>]/      &/p' || true
    mal=1
}
# comparar <qué> <consulta>: tiene que dar lo mismo en las dos.
comparar() {
    local alla aca
    alla=$(preguntar "$ORIGEN" orquideario "$2")
    aca=$(preguntar "$NUEVO" ensayo2 "$2" 2>&1) || true
    decir "$1" "$alla" "$aca"
}

plantas='1|Cattleya|norte
2|Miltonia|norte
3|Oncidium|sur
4|Zygopetalum|sur
5|Cattleya|norte
6|Oncidium|norte'
floraciones='1|1|2026-09-02
2|3|2026-09-04
3|3|2026-09-19
4|5|2026-09-21
5|6|2026-09-28'
decir 'filas de plantas, como al copiar' "$plantas" \
    "$(preguntar "$NUEVO" ensayo2 'SELECT id, genero, sala FROM plantas ORDER BY id' 2>&1 || true)"
decir 'filas de floraciones, como al copiar' "$floraciones" \
    "$(preguntar "$NUEVO" ensayo2 'SELECT id, planta, fecha FROM floraciones ORDER BY id' 2>&1 || true)"
comparar 'restricciones' "SELECT conrelid::regclass::text, contype::text, pg_get_constraintdef(oid) FROM pg_constraint
    WHERE connamespace = 'public'::regnamespace ORDER BY 1, 2, 3"
comparar 'columnas obligatorias' "SELECT table_name, column_name, data_type, is_nullable FROM information_schema.columns
    WHERE table_schema = 'public' ORDER BY 1, 2"
comparar 'dueño de cada tabla' "SELECT relname, relowner::regrole FROM pg_class
    WHERE relnamespace = 'public'::regnamespace AND relkind = 'r' ORDER BY 1"
comparar 'permisos sobre las tablas' "SELECT relname, grantee::regrole::text, privilege_type FROM pg_class, aclexplode(relacl)
    WHERE relnamespace = 'public'::regnamespace AND relkind = 'r' ORDER BY 1, 2, 3"
comparar 'quién puede ser cada rol' "SELECT rolname, rolsuper, rolcreaterole, rolcreatedb, rolcanlogin FROM pg_roles
    WHERE rolname LIKE 'orq%' ORDER BY 1"
comparar 'quién puede entrar a la base' "SELECT rolname, has_database_privilege(oid, current_database(), 'CONNECT') FROM pg_roles
    WHERE rolname LIKE 'orq%' ORDER BY 1"
exit "$mal"
