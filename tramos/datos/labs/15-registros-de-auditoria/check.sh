#!/usr/bin/env bash
# Prueba el registro de la base bonsais y revisa las respuestas de la ronda.
# No deja cambios: todo lo que prueba termina en ROLLBACK.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
fallas=0
bien() { echo "bien  $*"; }
mal() { echo "MAL   $*"; fallas=1; }
sql() { bash base.sh consulta "$@"; }

[[ -d trabajo ]] || { echo 'No existe trabajo/. Corré bash preparar.sh' >&2; exit 2; }
sql postgres bonsais 'SELECT 1' > /dev/null || exit 2

# cambio <orden>: la hace una sesión de app y devuelve lo que se anotó. Después deshace todo.
cambio() {
    sql postgres bonsais "BEGIN; SET SESSION AUTHORIZATION app; $1; RESET SESSION AUTHORIZATION;
        SELECT rol, operacion, arbol, riego_antes, riego_despues, telefono_cambio FROM cambios ORDER BY id DESC LIMIT 1; ROLLBACK" 2>&1
}
revisar_cambio() {
    local salida
    if salida=$(cambio "$2") && [[ "$salida" == "$3" ]]; then bien "$1"; else mal "$1: se esperaba «$3» y dio «$salida»"; fi
}
alta="INSERT INTO arboles VALUES (900, 'Prueba', 3, '555-0900')"
revisar_cambio 'anota un alta' "$alta" 'app|INSERT|900|NULL|3|t'
revisar_cambio 'anota el valor anterior y el nuevo' "$alta; UPDATE arboles SET riego = 8 WHERE id = 900" 'app|UPDATE|900|3|8|f'
revisar_cambio 'anota que cambió el teléfono' "$alta; UPDATE arboles SET telefono = '555-0901' WHERE id = 900" 'app|UPDATE|900|3|3|t'
revisar_cambio 'anota una baja' "$alta; DELETE FROM arboles WHERE id = 900" 'app|DELETE|900|3|NULL|t'

if salida=$(sql postgres bonsais "BEGIN; $alta; UPDATE arboles SET telefono = '555-0901' WHERE id = 900;
    SELECT count(*) FROM cambios c WHERE c::text LIKE '%555-%'; ROLLBACK" 2>&1) && [[ "$salida" == 0 ]]
then bien 'no copia teléfonos'; else mal "copia teléfonos, o no se pudo probar: $salida"; fi

duenio=$(sql postgres bonsais "SELECT proowner::regrole FROM pg_proc WHERE proname = 'anotar_cambio'")
if [[ "$duenio" == duena ]]; then bien 'la función es de duena'; else mal "la función tiene que ser de duena, y es de: ${duenio:-nadie, no existe}"; fi

# Cada intento va en su propia conexión, con su rol.
negado() {
    local rol=$1 salida
    if salida=$(sql "$rol" bonsais "BEGIN; $3; ROLLBACK" 2>&1); then mal "$rol pudo $2"
    elif [[ "$salida" == *'permission denied'* || "$salida" == *'must be owner'* ]]; then bien "$rol no puede $2"
    else mal "$rol no pudo $2, pero por otra causa: $salida"; fi
}
for rol in app agente; do
    negado "$rol" 'leer el registro' 'SELECT * FROM cambios'
    negado "$rol" 'agregar una anotación' "INSERT INTO cambios (rol, operacion, arbol, telefono_cambio) VALUES ('x', 'UPDATE', 1, false)"
    negado "$rol" 'cambiar una anotación' "UPDATE cambios SET rol = 'x'"
    negado "$rol" 'borrar anotaciones' 'DELETE FROM cambios'
    negado "$rol" 'vaciar el registro' 'TRUNCATE cambios'
    negado "$rol" 'apagar el trigger' 'ALTER TABLE arboles DISABLE TRIGGER ALL'
    negado "$rol" 'vaciar la tabla' 'TRUNCATE arboles'
    negado "$rol" 'usar la función en otra tabla' 'CREATE TEMP TABLE falsa (LIKE pg_catalog.pg_class); CREATE TRIGGER f AFTER INSERT ON falsa FOR EACH ROW EXECUTE FUNCTION anotar_cambio()'
done

if [[ -d trabajo/ronda ]]; then
    echo 'La ronda:'
    python3 revisar.py trabajo/ronda || fallas=1
else
    echo 'Todavía no hay ronda: bash base.sh ronda'
fi
exit "$fallas"
