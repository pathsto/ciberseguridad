#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica en una carpeta temporal.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d "${TMPDIR:-/tmp}/uniones.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
cp ./*.sql uniones.py preparar.sh check.sh "$tmp/"
cd "$tmp"

fallar() { echo "FALLÓ: $*" >&2; exit 1; }

python3 -c 'import sqlite3; print("SQLite del módulo de Python:", sqlite3.sqlite_version)'

# filas <base> <cantidad> <consulta>: la cuenta que dice la clase.
filas() {
    printf '%s\n' "$3" > prueba.sql
    python3 uniones.py correr "trabajo/$1.db" prueba.sql > salida.txt
    [[ $(tail -n 1 salida.txt) == "$2 fila"* ]] || { cat salida.txt; fallar "se esperaban $2 filas: $3"; }
}

# rechazar <texto esperado> <archivo> <consulta>
rechazar() {
    cp "trabajo/$2" guardada.sql
    printf '%s\n' "$3" > "trabajo/$2"
    if bash check.sh > salida.txt 2>&1; then fallar "aceptó: $3"; fi
    grep -F "MAL   $2" salida.txt | grep -Fq -- "$1" || { cat salida.txt; fallar "no explicó «$1»: $3"; }
    [[ $(grep -c '^MAL' salida.txt) == 1 ]] || { cat salida.txt; fallar 'dio más de un aviso'; }
    mv guardada.sql "trabajo/$2"
}

bash preparar.sh
if bash check.sh > /dev/null; then fallar 'aceptó los archivos sin completar'; fi
if bash preparar.sh > /dev/null 2>&1; then fallar 'pisó una carpeta con trabajo'; fi

# Las lecturas.
num='p.socio = s.numero'
filas ejemplo 15 'SELECT * FROM prestamos AS p JOIN socios AS s;'
filas ejemplo 3 "SELECT * FROM prestamos AS p JOIN socios AS s ON $num;"
filas ejemplo 5 "SELECT * FROM prestamos AS p LEFT JOIN socios AS s ON $num;"
filas ejemplo 4 "SELECT * FROM socios AS s LEFT JOIN prestamos AS p ON $num;"
filas ejemplo 2 "SELECT * FROM prestamos AS p LEFT JOIN socios AS s ON $num WHERE s.numero IS NULL;"
filas ejemplo 1 "SELECT * FROM prestamos AS p LEFT JOIN socios AS s ON $num WHERE s.nombre <> 'Nadia';"

# La práctica: por número, por nombre y el caso de los accesos.
filas agrupacion 54 'SELECT * FROM prestamos AS p JOIN socios AS s;'
filas agrupacion 6 "SELECT * FROM prestamos AS p JOIN socios AS s ON $num;"
filas agrupacion 9 "SELECT * FROM prestamos AS p LEFT JOIN socios AS s ON $num;"
filas agrupacion 8 "SELECT * FROM socios AS s LEFT JOIN prestamos AS p ON $num;"
filas agrupacion 9 "$(cat por-nombre.sql)"
nom='p.anotado = s.nombre'
filas agrupacion 11 "SELECT * FROM prestamos AS p LEFT JOIN socios AS s ON $nom;"
filas agrupacion 2 "SELECT * FROM prestamos AS p LEFT JOIN socios AS s ON $nom WHERE s.numero IS NULL;"
filas agrupacion 7 "SELECT DISTINCT p.id, p.equipo, s.nombre FROM prestamos AS p JOIN socios AS s ON $nom;"
cta='a.cuenta = r.cuenta'
filas accesos 7 'SELECT * FROM accesos;'
filas accesos 7 "SELECT * FROM accesos AS a JOIN responsables AS r ON $cta;"
filas accesos 9 "SELECT * FROM accesos AS a LEFT JOIN responsables AS r ON $cta;"
filas accesos 2 "SELECT * FROM accesos AS a LEFT JOIN responsables AS r ON $cta WHERE r.cuenta IS NULL;"
filas accesos 1 "SELECT * FROM responsables AS r LEFT JOIN accesos AS a ON $cta WHERE a.id IS NULL;"

# Una resolución.
uno="SELECT p.id, p.equipo, s.nombre FROM prestamos AS p JOIN socios AS s ON $num"
echo "$uno;" > trabajo/1-con-socio.sql
echo "SELECT p.id, p.equipo, s.nombre FROM prestamos AS p LEFT JOIN socios AS s ON $num;" > trabajo/2-todos-los-prestamos.sql
echo "SELECT s.numero, s.nombre, p.equipo FROM socios AS s LEFT JOIN prestamos AS p ON $num;" > trabajo/3-todos-los-socios.sql
echo "SELECT p.id, p.equipo, p.socio FROM prestamos AS p LEFT JOIN socios AS s ON $num WHERE s.numero IS NULL;" > trabajo/4-prestamos-sin-socio.sql
echo "SELECT s.numero, s.nombre FROM socios AS s LEFT JOIN prestamos AS p ON $num WHERE p.id IS NULL;" > trabajo/5-socios-sin-prestamos.sql
# La segunda base cambia en cada corrida.
for _ in {1..20}; do bash check.sh > salida.txt || { cat salida.txt; fallar 'rechazó la resolución'; }; done
cat salida.txt

# Otras consultas que también valen.
cp trabajo/5-socios-sin-prestamos.sql guardada.sql
echo 'SELECT numero, nombre FROM socios AS s WHERE NOT EXISTS (SELECT 1 FROM prestamos WHERE socio = s.numero) ORDER BY nombre' > trabajo/5-socios-sin-prestamos.sql
bash check.sh > salida.txt || { cat salida.txt; fallar 'rechazó NOT EXISTS'; }
mv guardada.sql trabajo/5-socios-sin-prestamos.sql

# Los errores esperables, de a uno.
rechazar 'faltan 3, sobran 0' 2-todos-los-prestamos.sql "$uno;"
rechazar 'faltan 2, sobran 3' 3-todos-los-socios.sql "SELECT s.numero, s.nombre, p.equipo FROM prestamos AS p LEFT JOIN socios AS s ON $num;"
rechazar 'faltan 0, sobran 48' 1-con-socio.sql 'SELECT p.id, p.equipo, s.nombre FROM prestamos AS p JOIN socios AS s;'
rechazar 'faltan 0, sobran 3' 1-con-socio.sql "SELECT p.id, p.equipo, s.nombre FROM prestamos AS p JOIN socios AS s ON $nom;"
rechazar 'faltan 0, sobran 1' 4-prestamos-sin-socio.sql "SELECT p.id, p.equipo, p.socio FROM prestamos AS p LEFT JOIN socios AS s ON $num WHERE s.barrio IS NULL;"
rechazar 'faltan 1, sobran 0' 4-prestamos-sin-socio.sql 'SELECT id, equipo, socio FROM prestamos WHERE socio IS NULL;'
rechazar 'pero con otros' 5-socios-sin-prestamos.sql 'SELECT numero, nombre FROM socios WHERE numero IN (25, 26);'
rechazar 'trae 4 columnas' 1-con-socio.sql "SELECT p.id, p.equipo, s.nombre, s.barrio FROM prestamos AS p JOIN socios AS s ON $num;"
rechazar 'no such column' 1-con-socio.sql 'SELECT p.nada FROM prestamos AS p;'
rechazar 'no pudo correr' 1-con-socio.sql "$uno; $uno;"

# Se abre solo para leer.
echo "DELETE FROM prestamos;" > prueba.sql
if python3 uniones.py correr trabajo/agrupacion.db prueba.sql > salida.txt 2>&1; then fallar 'dejó borrar'; fi
grep -Fq 'readonly' salida.txt || { cat salida.txt; fallar 'falló por otra cosa'; }
filas agrupacion 9 'SELECT * FROM prestamos;'

# La consola que usa la clase da las mismas filas que muestran las lecturas.
if command -v sqlite3 > /dev/null; then
    echo "SQLite de la consola: $(sqlite3 --version | cut -d' ' -f1)"
    echo "SELECT s.numero, s.nombre, p.id, p.equipo FROM socios AS s LEFT JOIN prestamos AS p ON $num ORDER BY s.numero, p.id;" > prueba.sql
    sqlite3 -readonly -box -nullvalue NULL trabajo/ejemplo.db < prueba.sql > salida.txt
    # Se sacan los espacios: desde la versión 3.53 los números se alinean a la derecha.
    tr -d ' ' < salida.txt > obtenida.txt
    tr -d ' ' > esperada.txt <<'S'
┌────────┬────────┬──────┬───────────────┐
│ numero │ nombre │  id  │    equipo     │
├────────┼────────┼──────┼───────────────┤
│ 11     │ Nadia  │ 1    │ Reflector 114 │
│ 11     │ Nadia  │ 3    │ Binoculares   │
│ 12     │ Bruno  │ 2    │ Refractor 70  │
│ 13     │ Inés   │ NULL │ NULL          │
└────────┴────────┴──────┴───────────────┘
S
    diff esperada.txt obtenida.txt || fallar 'la consola no muestra lo que dice la clase'
    cat salida.txt
else
    echo 'Sin sqlite3: no se probó la consola.'
fi
echo 'Pruebas completas.'
