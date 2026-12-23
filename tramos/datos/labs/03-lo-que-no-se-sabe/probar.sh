#!/usr/bin/env bash
# Prueba el laboratorio de punta a punta: las salidas que muestra la clase, las soluciones
# y las consultas equivocadas que check.sh tiene que rechazar. Usa una carpeta temporal.
set -euo pipefail
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp "$lab"/*.sql "$lab"/*.py "$lab"/*.sh "$tmp"
cd "$tmp"

falla() { echo "FALLA: $*" >&2; exit 1; }
# Los espacios de .mode column cambian entre versiones: se comparan los valores.
consola() { # base, consulta
    sqlite3 -batch -readonly -cmd '.mode column' -cmd '.nullvalue -null-' "trabajo/$1.db" "$2" |
        sed -e 's/^ *//' -e 's/ *$//' -e 's/  */ /g' | { grep -v '^[- ]*$' || true; } | tail -n +2 | paste -sd'|' -
}
da() { # base, lo que tiene que salir, consulta
    local salio; salio=$(consola "$1" "$3")
    [[ "$salio" == "$2" ]] || falla "$3 dio «$salio» y se esperaba «$2»"
}

echo "== versiones: consola $(sqlite3 --version | cut -d' ' -f1), Python $(python3 -c 'import sqlite3; print(sqlite3.sqlite_version)')"
bash preparar.sh > /dev/null
if bash preparar.sh 2> /dev/null; then falla 'preparar.sh pisó trabajo/'; fi

echo '== lecturas: la sala de crías'
m='FROM mediciones'
da ejemplo 'martes|viernes' "SELECT dia $m WHERE grados < 20;"
da ejemplo 'lunes|jueves|domingo' "SELECT dia $m WHERE grados >= 20;"
da ejemplo 'miércoles|sábado' "SELECT dia $m WHERE grados IS NULL;"
da ejemplo '' "SELECT dia $m WHERE grados = NULL;"
da ejemplo '' "SELECT dia $m WHERE grados <> NULL;"
da ejemplo 'lunes|jueves|domingo' "SELECT dia $m WHERE NOT (grados < 20);"
da ejemplo 'lunes|martes|jueves|viernes|domingo' "SELECT dia $m WHERE grados < 20 OR grados >= 20;"
da ejemplo 'lunes 0|martes 1|miércoles -null-|jueves 0|viernes 1|sábado -null-|domingo 0' "SELECT dia, grados < 20 AS menos_de_20 $m;"
da ejemplo 'lunes 0|martes 1|miércoles -null-|jueves 0|viernes 0|sábado 0|domingo 0' "SELECT dia, grados < 20 AND estufa = 'no' AS resultado $m;"
da ejemplo 'lunes 0|martes 1|miércoles -null-|jueves 0|viernes 1|sábado 1|domingo 1' "SELECT dia, grados < 20 OR estufa = 'sí' AS resultado $m;"
da ejemplo 'lunes' "SELECT dia $m WHERE dia IN ('lunes', NULL);"
da ejemplo '' "SELECT dia $m WHERE dia NOT IN ('lunes', NULL);"
da ejemplo 'lunes 1 0|martes -null- -null-|miércoles -null- -null-|jueves -null- -null-|viernes -null- -null-|sábado -null- -null-|domingo -null- -null-' \
    "SELECT dia, dia IN ('lunes', NULL) AS esta, dia NOT IN ('lunes', NULL) AS no_esta $m;"

echo '== parte 1: la tabla de verdad'
da ejemplo '1 0 0' 'SELECT 1 AND 1, 1 AND 0, 0 AND 0;'
da ejemplo '-null- 0 -null-' 'SELECT 1 AND NULL, 0 AND NULL, NULL AND NULL;'
da ejemplo '1 -null- -null-' 'SELECT 1 OR NULL, 0 OR NULL, NULL OR NULL;'
da ejemplo '0 1 -null-' 'SELECT NOT 1, NOT 0, NOT NULL;'

echo '== partes 2 y 3: las soluciones y las equivocadas'
check() { bash check.sh "$@" > salida 2>&1; }
if check; then falla 'check.sh dio por buenas las plantillas'; fi
grep -qF 'sin-aprobar.sql: devuelve 0 filas; faltan 2 y sobran 0' salida || falla "la consulta dada: $(cat salida)"
buena() { # archivo, parte, consulta
    echo "$3" > "trabajo/$1.sql"
    check "$2" || grep -qF "bien  $1.sql" salida || falla "rechazó $1: $3 → $(cat salida)"
}
mala() { # archivo, parte, texto esperado, consulta
    echo "$4" > "trabajo/$1.sql"
    if check "$2"; then falla "aceptó $1: $4"; fi
    grep -qF "MAL   $1.sql: $3" salida || falla "$1: $4 → $(cat salida)"
}
a='SELECT id, aprobo FROM accesos WHERE'
mala vera tres 'todavía no tiene' '-- nada'
mala vera tres 'mostrá la columna id' "SELECT persona FROM accesos WHERE aprobo = 'Vera';"
mala vera tres 'anda con esta base' 'SELECT id FROM accesos WHERE id IN (1, 4, 6, 9, 12);'
mala vera tres 'SQLite no pudo' "SELECT id FROM accesos WHER aprobo = 'Vera';"
mala vera tres 'SQLite no pudo correr la consulta: no such column' 'SELECT id FROM accesos WHERE aprobo = Vera;'
mala vera tres 'el archivo lleva solo' $'.mode column\nSELECT id FROM accesos;'
mala vera tres 'SQLite no pudo' 'DELETE FROM accesos;'
buena vera tres "SELECT * FROM accesos WHERE aprobo = 'Vera';"
mala otra tres 'devuelve 10 filas; faltan 0 y sobran 4' "$a aprobo IS NOT 'Vera';"
mala otra tres 'devuelve 0 filas; faltan 6 y sobran 0' "$a aprobo <> NULL;"
buena otra tres "$a NOT (aprobo = 'Vera');"
buena otra tres "$a aprobo IS NOT NULL AND aprobo != 'Vera' ORDER BY aprobo;"
buena otra tres "$a aprobo <> 'Vera';"
mala no-se-sabe tres 'devuelve 0 filas; faltan 4 y sobran 0' "$a aprobo = NULL;"
mala no-se-sabe tres 'devuelve 0 filas; faltan 4 y sobran 0' "$a aprobo = '';"
buena no-se-sabe tres "$a aprobo IS NULL;"
check tres || falla "la parte 2: $(cat salida)"
[[ $(grep -oE '[0-9]+ filas' salida | paste -sd' ' -) == '5 filas 6 filas 4 filas' ]] || falla "las tres cuentas: $(cat salida)"
mala revisar revisar 'devuelve 1 fila; faltan 2 y sobran 0' "$a lugar = 'incubadora' AND aprobo <> 'Vera';"
mala revisar revisar 'devuelve 5 filas; faltan 0 y sobran 2' "$a lugar = 'incubadora' AND aprobo <> 'Vera' OR aprobo IS NULL;"
buena revisar revisar "$a lugar = 'incubadora' AND (aprobo <> 'Vera' OR aprobo IS NULL);"
buena revisar revisar "$a lugar = 'incubadora' AND aprobo IS NOT 'Vera';"
buena revisar revisar "$a lugar = 'incubadora' AND aprobo <> 'Vera' OR lugar = 'incubadora' AND aprobo IS NULL;"
n='SELECT nombre FROM equipo WHERE nombre'
mala sin-aprobar sin-aprobar 'devuelve 0 filas' "$n NOT IN (SELECT aprobo FROM accesos) OR nombre IS NULL;"
mala sin-aprobar sin-aprobar 'anda con esta base' "$n IN ('Ramiro', 'Delfina');"
buena sin-aprobar sin-aprobar "$n NOT IN (SELECT aprobo FROM accesos WHERE aprobo IS NOT NULL);"
check || falla "todo resuelto: $(cat salida)"
da accesos 'Vera 0|Nico 0|Olga 0|Ramiro -null-|Delfina -null-' 'SELECT nombre, nombre NOT IN (SELECT aprobo FROM accesos) AS no_figura FROM equipo;'

echo '== error plantado'
da accesos '3 -null-|7 -null-|10 0|13 0' "SELECT id, lugar = 'incubadora' AND aprobo = 'Vera' AS resultado FROM accesos WHERE aprobo IS NULL;"
da accesos '1|4|6|9|12' "SELECT id FROM accesos WHERE aprobo IN ('Vera', NULL);"
da accesos '' "SELECT id FROM accesos WHERE aprobo NOT IN ('Vera', NULL);"

echo '== parte 4: el taller'
t='FROM llaves WHERE autorizo'
da taller '1|4|7|9' "SELECT id $t = 'Iris';"
da taller '2|3|6|10|11' "SELECT id $t <> 'Iris';"
da taller '5|8|12' "SELECT id $t IS NULL;"
da taller '3|11' "SELECT id $t = '';"
da taller '2|6|10' "SELECT id $t <> 'Iris' AND autorizo <> '';"
da taller '3|5|8|11|12' "SELECT id $t IS NULL OR autorizo = '';"
da taller '' 'SELECT nombre FROM responsables WHERE nombre NOT IN (SELECT autorizo FROM llaves);'
da taller 'Saúl' 'SELECT nombre FROM responsables WHERE nombre NOT IN (SELECT autorizo FROM llaves WHERE autorizo IS NOT NULL);'

echo 'Todo bien.'
