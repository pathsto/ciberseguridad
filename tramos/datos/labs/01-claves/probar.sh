#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica en una carpeta temporal.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d "${TMPDIR:-/tmp}/claves.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
cp prestamos.sql ronda.py preparar.sh check.sh "$tmp/"
cd "$tmp"

fallar() { echo "FALLÓ: $*" >&2; exit 1; }
command -v sqlite3 > /dev/null || fallar 'no está la consola sqlite3'
echo "SQLite $(sqlite3 --version | cut -d' ' -f1)"

# con_clave <archivo> <clave>: la misma tabla con otra clave, como la edita quien estudia.
con_clave() { sed "s/PRIMARY KEY (socio)/PRIMARY KEY ($2)/" "$1"; }

# cargar <clave> <filas que entran> <recibos rechazados>
cargar() {
    local clave=$1 entran=$2 rechazados=$3 estado=0 salida avisos=0 recibo
    con_clave prestamos.sql "$clave" > una.sql
    grep -Fq "PRIMARY KEY ($clave)" una.sql || fallar "no cambió la clave: $clave"
    salida=$(sqlite3 :memory: < una.sql 2> errores.txt) || estado=$?
    echo "== PRIMARY KEY ($clave)"
    cat errores.txt
    grep -Fxq "filas que entraron|$entran" <<< "$salida" || { echo "$salida"; fallar "$clave: no entraron $entran"; }
    for recibo in $rechazados; do
        avisos=$((avisos + 1))
        ! grep -q "^$recibo|" <<< "$salida" || fallar "$clave: entró el recibo $recibo"
    done
    # Un aviso por fila rechazada, y el número de línea es el de su INSERT.
    [[ $(grep -c 'UNIQUE constraint failed' errores.txt || true) == "$avisos" ]] || fallar "$clave: cantidad de avisos"
    for recibo in $rechazados; do
        grep -Eq "line $(grep -n "($recibo," una.sql | cut -d: -f1)( |:)" errores.txt || fallar "$clave: la línea del recibo $recibo"
    done
    [[ $avisos == 0 && $estado == 0 || $avisos != 0 && $estado != 0 ]] || fallar "$clave: salió con $estado"
}

cargar 'socio' 3 '202 205 206 207 208'
cargar 'herramienta' 4 '204 205 206 207'
cargar 'socio, salida' 7 '202'
cargar 'socio, herramienta' 7 '207'
cargar 'herramienta, salida' 8 ''
cargar 'recibo' 8 ''
cargar 'socio, herramienta, salida' 8 ''

# Parte 5: dos préstamos que las reglas permiten y uno anotado dos veces.
cp prestamos.sql original.sql
{
    sed '/^SELECT/d' original.sql
    echo "INSERT INTO prestamos VALUES (209, 'Bruno', 'gubia-2', '2026-03-27', '2026-04-03');"
    echo "INSERT INTO prestamos VALUES (210, 'Dalia', 'gubia-2', '2026-03-27', '2026-04-03');"
    echo "INSERT INTO prestamos VALUES (211, 'Dalia', 'gubia-2', '2026-03-27', '2026-04-03');"
    grep '^SELECT' original.sql
} > prestamos.sql
cargar 'herramienta, salida' 9 '210 211'
cargar 'recibo' 11 ''
cargar 'socio, herramienta, salida' 10 '211'
mv original.sql prestamos.sql

# La tabla de la primera lectura: sin clave entran dos filas iguales; STRICT mira el tipo y no el dominio.
sqlite3 :memory: > salida.txt 2> errores.txt <<'SQL' || true
CREATE TABLE puntajes (
  frasco   INTEGER NOT NULL,
  jurado   TEXT NOT NULL,
  puntaje  INTEGER NOT NULL
) STRICT;
INSERT INTO puntajes VALUES (14, 'Inés', 8);
INSERT INTO puntajes VALUES (14, 'Inés', 8);
INSERT INTO puntajes VALUES (21, 'Inés', 'seis');
INSERT INTO puntajes VALUES (21, 'Inés', 60);
SELECT * FROM puntajes;
SQL
echo '== puntajes sin clave'
cat errores.txt salida.txt
[[ $(cat salida.txt) == $'14|Inés|8\n14|Inés|8\n21|Inés|60' ]] || fallar 'la tabla sin clave dio otra cosa'
grep -Fq 'cannot store TEXT value in INTEGER column puntajes.puntaje' errores.txt || fallar 'no rechazó el texto'

# resolver: completa las respuestas mirando las filas, sin usar ronda.py.
resolver() {
    local clave entran par
    while IFS='|' read -r clave _; do
        clave=${clave% }
        [[ -n $clave && $clave != \#* ]] || continue
        con_clave trabajo/ronda.sql "$clave" > una.sql
        # Con filas rechazadas, sqlite3 sale con 1: acá solo interesa la cuenta.
        entran=$({ sqlite3 :memory: < una.sql 2> /dev/null || true; } | tail -n 1 | cut -d'|' -f2)
        local iguales='' columna
        for columna in ${clave//,/ }; do iguales+=" AND a.$columna = b.$columna"; done
        par=$({ sed '/PRIMARY KEY/d; /^SELECT/d; s/vence        TEXT NOT NULL,/vence TEXT NOT NULL/' trabajo/ronda.sql
            echo "SELECT a.recibo || ' ' || b.recibo FROM prestamos a, prestamos b WHERE a.recibo < b.recibo$iguales LIMIT 1;"
        } | sqlite3 :memory:)
        echo "$clave | $entran | ${par:-ninguno}"
    done < trabajo/respuestas.txt > resueltas.txt
    mv resueltas.txt trabajo/respuestas.txt
}

# La base y el verificador tienen que contar lo mismo en rondas distintas.
for numero in 1 2 3 4 5 6 7 8 9 10 11 12; do
    rm -rf trabajo
    bash preparar.sh "$numero" > /dev/null
    if bash check.sh > /dev/null; then fallar 'aceptó respuestas sin completar'; fi
    resolver
    bash check.sh > salida.txt || { cat salida.txt trabajo/respuestas.txt trabajo/ronda.sql; fallar "ronda $numero"; }
done

# La ronda 1 es la impresa en la práctica: si cambia, hay que cambiar el listado y la solución.
rm -rf trabajo
bash preparar.sh 1 > /dev/null
echo '== ronda 1'
cat trabajo/ronda.sql
resolver
cat trabajo/respuestas.txt
cp trabajo/respuestas.txt buenas.txt

# rechazar <código> <texto esperado> <sed>
rechazar() {
    local codigo=$1 texto=$2 cambio=$3 estado=0
    sed "$cambio" buenas.txt > trabajo/respuestas.txt
    ! cmp -s buenas.txt trabajo/respuestas.txt || fallar "la prueba no cambió nada: $cambio"
    bash check.sh > salida.txt 2>&1 || estado=$?
    [[ $estado == "$codigo" ]] || { cat salida.txt; fallar "salió con $estado y no con $codigo: $cambio"; }
    grep -Fq -- "$texto" salida.txt || { cat salida.txt; fallar "no explicó «$texto»"; }
}
rechazar 1 'la cantidad de filas que entran no coincide' 's/^socio | [0-9]*/socio | 9/'
rechazar 1 'hay al menos dos filas que la descartan' 's/^\(herramienta | [0-9]*\) | .*/\1 | ninguno/'
rechazar 1 'los dos recibos son el mismo' 's/^\(socio | [0-9]* |\) \([0-9]*\) .*/\1 \2 \2/'
rechazar 1 'no está en la ronda' 's/^\(socio | [0-9]* |\) .*/\1 1 2/'
rechazar 1 'faltan los dos recibos' 's/^\(socio | [0-9]* |\) .*/\1 ?/'
rechazar 1 'falta el renglón' '/^socio |/d'
rechazar 2 'se esperan una clave de la lista' 's/^socio |/socia |/'
if bash preparar.sh > /dev/null 2>&1; then fallar 'pisó una carpeta con trabajo'; fi
cp buenas.txt trabajo/respuestas.txt
bash check.sh
echo 'Pruebas completas.'
