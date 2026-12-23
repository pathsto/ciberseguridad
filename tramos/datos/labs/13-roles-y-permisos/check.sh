#!/usr/bin/env bash
# Entra con cada rol, prueba lo que tiene que andar y lo que tiene que fallar, y
# deshace cada intento. Conviene escribir tu tabla antes de leer este archivo.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
if [[ ! -f trabajo/claves ]]; then
    echo 'No existe trabajo/claves: corré primero bash preparar.sh.' >&2
    exit 2
fi
export PGHOST=localhost PGDATABASE=mapoteca PGPASSFILE="$PWD/trabajo/claves"
command -v psql > /dev/null || { echo 'No encuentro psql: falta instalar PostgreSQL.' >&2; exit 2; }

vista=socios_sin_telefono
# <rol>|<objeto>|<anda o falla>|<instrucción>. Para lo que tiene que fallar se usa la
# forma que menos permisos pide: así aparece hasta un permiso sobre una sola columna.
pruebas() {
    local rol=$1
    if [[ $rol == propietario ]]; then
        cat <<S
$rol|mapas|anda|SELECT * FROM mapas
$rol|mapas|anda|INSERT INTO mapas VALUES (900, 'Prueba', '1:1000')
$rol|mapas|anda|UPDATE mapas SET titulo = 'Prueba' WHERE id = 1
$rol|mapas|anda|DELETE FROM mapas WHERE id = 3
$rol|socios|anda|SELECT * FROM socios
$rol|socios|anda|INSERT INTO socios VALUES (900, 'Prueba', '0')
$rol|socios|anda|UPDATE socios SET telefono = '0' WHERE numero = 11
$rol|socios|anda|DELETE FROM socios WHERE numero = 13
$rol|$vista|anda|SELECT numero, nombre FROM $vista
$rol|pedidos|anda|SELECT * FROM pedidos
$rol|pedidos|anda|INSERT INTO pedidos (mapa, socio, estado) VALUES (1, 11, 'nuevo')
$rol|pedidos|anda|UPDATE pedidos SET estado = 'rechazado' WHERE id = 2
$rol|pedidos|anda|DELETE FROM pedidos WHERE id = 1
S
        return
    fi
    # Igual para los tres: el catálogo se lee y nada más; nadie borra ni crea tablas.
    cat <<S
$rol|mapas|anda|SELECT * FROM mapas
$rol|mapas|falla|INSERT INTO mapas DEFAULT VALUES
$rol|mapas|falla|UPDATE mapas SET id = 1
$rol|mapas|falla|UPDATE mapas SET titulo = 'Prueba'
$rol|mapas|falla|UPDATE mapas SET escala = 'Prueba'
$rol|mapas|falla|DELETE FROM mapas
$rol|mapas|falla|TRUNCATE mapas
$rol|socios|falla|DELETE FROM socios
$rol|socios|falla|TRUNCATE socios
$rol|$vista|falla|INSERT INTO $vista DEFAULT VALUES
$rol|$vista|falla|UPDATE $vista SET numero = 1
$rol|$vista|falla|UPDATE $vista SET nombre = 'Prueba'
$rol|$vista|falla|DELETE FROM $vista
$rol|pedidos|anda|SELECT * FROM pedidos
$rol|pedidos|falla|DELETE FROM pedidos
$rol|pedidos|falla|TRUNCATE pedidos
$rol|tablas nuevas|falla|CREATE TABLE prueba (n integer)
S
    if [[ $rol == aplicacion ]]; then
        cat <<S
$rol|socios|anda|SELECT * FROM socios
$rol|socios|anda|INSERT INTO socios (numero, nombre, telefono) VALUES (900, 'Prueba', '0')
$rol|socios|anda|UPDATE socios SET nombre = 'Prueba', telefono = '0' WHERE numero = 11
$rol|$vista|falla|SELECT count(*) FROM $vista
$rol|pedidos|anda|INSERT INTO pedidos (mapa, socio, estado) VALUES (1, 11, 'aprobado')
$rol|pedidos|anda|UPDATE pedidos SET mapa = 1, socio = 11, estado = 'aprobado' WHERE id = 2
S
        return
    fi
    cat <<S
$rol|socios|falla|SELECT count(*) FROM socios
$rol|socios|falla|INSERT INTO socios DEFAULT VALUES
$rol|socios|falla|UPDATE socios SET numero = 1
$rol|socios|falla|UPDATE socios SET nombre = 'Prueba'
$rol|socios|falla|UPDATE socios SET telefono = '0'
$rol|$vista|anda|SELECT numero, nombre FROM $vista
$rol|pedidos|falla|UPDATE pedidos SET id = DEFAULT
$rol|pedidos|falla|UPDATE pedidos SET mapa = 1
$rol|pedidos|falla|UPDATE pedidos SET socio = 11
$rol|pedidos|falla|UPDATE pedidos SET estado = 'aprobado'
S
    if [[ $rol == agente ]]; then
        cat <<S
$rol|pedidos|anda|INSERT INTO pedidos (mapa, socio) VALUES (1, 11)
$rol|pedidos|falla|INSERT INTO pedidos (mapa, socio, estado) VALUES (1, 11, 'aprobado')
S
    else
        echo "$rol|pedidos|falla|INSERT INTO pedidos DEFAULT VALUES"
    fi
}

mal=0
total=0
falta_vista=no
for rol in propietario aplicacion lectura agente; do
    mapfile -t lista < <(pruebas "$rol")
    if ! codigos=$(
        {
            echo '\set QUIET on'
            echo '\o /dev/null'
            for prueba in "${lista[@]}"; do
                printf 'BEGIN;\n%s;\n\\echo :SQLSTATE\nROLLBACK;\n' "${prueba#*|*|*|}"
            done
        } | psql -X -w -U "$rol" 2> trabajo/.error
    ); then
        cat trabajo/.error >&2
        echo "No pude entrar como $rol: eso no dice nada de sus permisos." >&2
        exit 2
    fi
    mapfile -t codigos <<< "$codigos"
    declare -A malas=()
    objetos=()
    for i in "${!lista[@]}"; do
        IFS='|' read -r _ objeto espera sql <<< "${lista[i]}"
        codigo=${codigos[i]}
        total=$((total + 1))
        [[ -n ${malas[$objeto]:-} ]] || { malas[$objeto]=0; objetos+=("$objeto"); }
        problema=
        if [[ $objeto == "$vista" && $codigo == 42P01 ]]; then
            falta_vista=sí
            problema="no existe la vista $vista"
        elif [[ $espera == anda && $codigo == 42501 ]]; then
            problema='tendría que andar y le falta permiso'
        elif [[ $espera == anda && $codigo != 00000 ]]; then
            problema='tendría que andar y falla por otra cosa, no por un permiso'
        # 55000: la vista no admite cambios, tenga o no tenga permiso.
        elif [[ $espera == falla && $codigo != 42501 && ! ($objeto == "$vista" && $codigo == 55000) ]]; then
            problema='tendría que faltarle permiso y no le falta'
        fi
        if [[ -n $problema ]]; then
            echo "MAL   $rol, $objeto: $problema ($codigo): $sql"
            malas[$objeto]=1
            mal=$((mal + 1))
        fi
    done
    for objeto in "${objetos[@]}"; do
        [[ ${malas[$objeto]} == 1 ]] || echo "bien  $rol, $objeto"
    done
    unset malas
done

# La vista puede tener las columnas pedidas y mostrar el teléfono en otra.
if [[ $falta_vista == no ]]; then
    telefonos=$(psql -X -w -At -U propietario -c 'SELECT telefono FROM socios')
    filas=$(psql -X -w -At -U propietario -c "SELECT * FROM $vista")
    if [[ -n $telefonos ]] && grep -Fq -- "$telefonos" <<< "$filas"; then
        echo "MAL   la vista $vista muestra teléfonos"
        mal=$((mal + 1))
    fi
fi

# Lo que recibe PUBLIC lo recibe también cualquier rol que se cree después.
publicos=$(psql -X -w -At -U propietario -c "
    SELECT string_agg(DISTINCT c.relname, ', ')
    FROM pg_class AS c,
         LATERAL (SELECT c.relacl AS acl UNION ALL
                  SELECT a.attacl FROM pg_attribute AS a WHERE a.attrelid = c.oid) AS x,
         LATERAL aclexplode(x.acl) AS e
    WHERE c.relnamespace = 'public'::regnamespace AND e.grantee = 0")
if [[ -n $publicos ]]; then
    echo "MAL   PUBLIC tiene permisos sobre: $publicos"
    mal=$((mal + 1))
fi

rm -f trabajo/.error
if [[ $mal == 0 ]]; then
    echo "Los $total intentos dieron lo que pide la mapoteca."
else
    echo "Hay $mal para revisar."
    exit 1
fi
