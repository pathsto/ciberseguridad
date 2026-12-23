#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica en una carpeta temporal.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d "${TMPDIR:-/tmp}/contar.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
cp base.sql taller.py preparar.sh check.sh "$tmp/"
cd "$tmp"

fallar() { echo "FALLÓ: $*" >&2; exit 1; }

# aceptar <pedido> <consulta>: tiene que dar bien, también con otros datos.
aceptar() {
    printf '%s\n' "$2" > "trabajo/$1.sql"
    for _ in 1 2 3 4 5; do
        python3 taller.py comprobar "$1" > salida.txt 2>&1 ||
            { cat salida.txt; fallar "rechazó una consulta válida de $1: $2"; }
    done
}

# rechazar <código> <texto esperado> <pedido> <consulta>
rechazar() {
    local estado=0
    printf '%s\n' "$4" > "trabajo/$3.sql"
    python3 taller.py comprobar "$3" > salida.txt 2>&1 || estado=$?
    [[ $estado == "$1" ]] || { cat salida.txt; fallar "salió con $estado y no con $1: $4"; }
    grep -Fq -- "$2" salida.txt || { cat salida.txt; fallar "no dijo «$2»: $4"; }
}

# da <resultado esperado> <consulta>: los números que cita la clase.
da() {
    local salida
    salida=$(python3 - "$2" <<'PY'
import sqlite3, sys
filas = sqlite3.connect("trabajo/taller.db").execute(sys.argv[1]).fetchall()
print(" / ".join(" ".join("NULL" if d is None else str(d) for d in f) for f in filas))
PY
    )
    [[ $salida == "$1" ]] || fallar "se esperaba «$1» y dio «$salida»: $2"
}

bash preparar.sh
if bash preparar.sh > /dev/null 2>&1; then fallar 'pisó una carpeta con trabajo'; fi
if bash check.sh > /dev/null 2>&1; then fallar 'aceptó los archivos sin completar'; fi

# --- Lecturas y chequeos ---
da '465' 'SELECT SUM(minutos) FROM visitas'
da 'Estación 2 90 / Mercado 1 45 / Municipalidad 3 180 / Parroquia 2 150' \
    'SELECT torre, COUNT(*), SUM(minutos) FROM visitas GROUP BY torre ORDER BY torre'
da 'Municipalidad 3 180 / Parroquia 2 150' \
    'SELECT torre, COUNT(*), SUM(minutos) FROM visitas GROUP BY torre HAVING SUM(minutos) > 100 ORDER BY torre'
da 'Parroquia 1 120' \
    'SELECT torre, COUNT(*), SUM(minutos) FROM visitas WHERE minutos > 100 GROUP BY torre'
da '8 6 2' 'SELECT COUNT(*), COUNT(relojero), COUNT(DISTINCT relojero) FROM visitas'
da 'NULL 2 / Bruno 2 / Elsa 4' 'SELECT relojero, COUNT(*) FROM visitas GROUP BY relojero ORDER BY relojero'
da '7 615' 'SELECT COUNT(*), SUM(minutos) FROM visitas JOIN repuestos ON repuestos.visita = visitas.id'
da '11 765' 'SELECT COUNT(*), SUM(minutos) FROM visitas LEFT JOIN repuestos ON repuestos.visita = visitas.id'
da '435' 'SELECT SUM(DISTINCT minutos) FROM visitas'
da 'Estación 2 2 0 / Mercado 1 1 1 / Municipalidad 5 3 4 / Parroquia 3 2 2' \
    'SELECT torre, COUNT(*), COUNT(DISTINCT visitas.id), COUNT(repuestos.pieza) FROM visitas LEFT JOIN repuestos ON repuestos.visita = visitas.id GROUP BY torre ORDER BY torre'

da '2026-08 Estación 2 / 2026-08 Mercado 1 / 2026-08 Municipalidad 3 / 2026-08 Parroquia 2' \
    "SELECT strftime('%Y-%m', fecha) AS mes, torre, COUNT(*) FROM visitas GROUP BY mes, torre ORDER BY torre"
# Error plantado: 4 y 9.
da 'Municipalidad 180 / Parroquia 150' \
    'SELECT torre, SUM(minutos) FROM visitas GROUP BY torre HAVING SUM(minutos) > 100 ORDER BY torre'
da '435' 'SELECT SUM(DISTINCT minutos) FROM visitas LEFT JOIN repuestos ON repuestos.visita = visitas.id'
da 'Estación 90 / Mercado 45 / Municipalidad 180 / Parroquia 150' \
    'SELECT torre, SUM(DISTINCT minutos) FROM visitas LEFT JOIN repuestos ON repuestos.visita = visitas.id GROUP BY torre ORDER BY torre'

# --- Práctica: los números de la solución ---
da '24' 'SELECT COUNT(*) FROM intentos'
da '14' "SELECT COUNT(*) FROM intentos WHERE resultado = 'falla'"
da '08 2 / 09 9 / 21 3' "SELECT strftime('%H', momento), COUNT(*) FROM intentos WHERE resultado = 'falla' GROUP BY 1 ORDER BY 1"
da 'admin 3 / deposito 3 / tobias 5' \
    "SELECT cuenta, COUNT(*) FROM intentos WHERE resultado = 'falla' GROUP BY cuenta, strftime('%H', momento) HAVING COUNT(*) >= 3 ORDER BY cuenta"
da '24 19' 'SELECT COUNT(*), COUNT(equipo) FROM intentos'
da '20' "SELECT COUNT(*) FROM intentos JOIN permisos ON permisos.cuenta = intentos.cuenta WHERE resultado = 'falla'"
da 'clientes 2 / planos 7 / repuestos 11' \
    "SELECT area, COUNT(*) FROM intentos JOIN permisos ON permisos.cuenta = intentos.cuenta WHERE resultado = 'falla' GROUP BY area ORDER BY area"
da '9 15' 'SELECT COUNT(*), SUM(veces) FROM rechazos'
da '9 15 7' 'SELECT COUNT(*), SUM(veces), COUNT(DISTINCT rechazos.id) FROM rechazos JOIN turnos ON turnos.tarjeta = rechazos.tarjeta'
da 'mañana 9 / tarde 6' \
    'SELECT turno, SUM(veces) FROM rechazos JOIN turnos ON turnos.tarjeta = rechazos.tarjeta GROUP BY turno ORDER BY turno'

# --- Los errores previsibles, cada uno con su aviso ---
hora="strftime('%Y-%m-%d %H', momento)"
rechazar 1 'no tendría que salir: nadia | 5' por-cuenta 'SELECT cuenta, COUNT(*) FROM intentos GROUP BY cuenta'
rechazar 1 'faltan 2 filas' por-cuenta "SELECT cuenta, COUNT(equipo) FROM intentos WHERE resultado = 'falla' GROUP BY cuenta"
rechazar 1 'con otros, guardados en trabajo/otra.db, no' por-cuenta \
    "SELECT 'tobias', 5 UNION ALL SELECT 'deposito', 4 UNION ALL SELECT 'admin', 3 UNION ALL SELECT 'irene', 2"
[[ -f trabajo/otra.db ]] || fallar 'no guardó los otros datos'
rechazar 1 'no tendría que salir: 09 | 9' por-hora "SELECT strftime('%H', momento), COUNT(*) FROM intentos WHERE resultado = 'falla' GROUP BY 1"
rechazar 1 'no tendría que salir: deposito' tres-o-mas \
    "SELECT cuenta, $hora, COUNT(*) FROM intentos WHERE resultado = 'falla' GROUP BY cuenta, strftime('%H', momento) HAVING COUNT(*) >= 3"
rechazar 1 'faltan 2 filas' tres-o-mas "SELECT cuenta, $hora, COUNT(*) FROM intentos WHERE resultado = 'falla' GROUP BY 1, 2 HAVING COUNT(*) > 3"
rechazar 1 'no tendría que salir: tobias | 2026-09-14 09 | 4' tres-o-mas "SELECT cuenta, $hora, COUNT(*) FROM intentos GROUP BY 1, 2 HAVING COUNT(*) >= 3"
rechazar 1 'no tendría que salir: tobias | 6 | 6 | 6' equipos 'SELECT cuenta, COUNT(*), COUNT(equipo), COUNT(equipo) FROM intentos GROUP BY cuenta'
rechazar 1 'no tendría que salir: tobias | 10 | 2' con-areas \
    "SELECT i.cuenta, COUNT(*), COUNT(DISTINCT p.area) FROM intentos i LEFT JOIN permisos p ON p.cuenta = i.cuenta WHERE i.resultado = 'falla' GROUP BY i.cuenta"
rechazar 1 'falta 1 fila' con-areas \
    "SELECT i.cuenta, COUNT(DISTINCT i.id), COUNT(DISTINCT p.area) FROM intentos i JOIN permisos p ON p.cuenta = i.cuenta WHERE i.resultado = 'falla' GROUP BY i.cuenta"
rechazar 1 'no tendría que salir: lucio | 3' puerta 'SELECT tarjeta, COUNT(*) FROM rechazos GROUP BY tarjeta'
rechazar 1 'no tendría que salir: marta | 6' puerta \
    'SELECT r.tarjeta, SUM(veces) FROM rechazos r LEFT JOIN turnos t ON t.tarjeta = r.tarjeta GROUP BY r.tarjeta'
rechazar 1 'se piden 2 columnas' por-cuenta 'SELECT COUNT(*) FROM intentos'
rechazar 2 'SQLite no pudo correr la consulta' por-cuenta 'SELECT cuenta, COUNT(*) FROM intento GROUP BY cuenta'
rechazar 2 'SQLite no pudo correr la consulta' por-cuenta 'DELETE FROM intentos'
rechazar 2 'SQLite no pudo correr la consulta' por-cuenta 'SELECT 1, 2; SELECT 3, 4'
rechazar 2 'no such column: falla' por-cuenta 'SELECT cuenta, COUNT(*) FROM intentos WHERE resultado = falla GROUP BY cuenta'
rechazar 2 'ambiguous column name: cuenta' con-areas 'SELECT cuenta, COUNT(*), 0 FROM intentos LEFT JOIN permisos ON permisos.cuenta = intentos.cuenta GROUP BY intentos.cuenta'
rechazar 2 'todavía no tiene una consulta' por-cuenta '-- nada'

# --- Otras formas válidas ---
aceptar por-hora "SELECT substr(momento, 1, 13), COUNT(id) FROM intentos WHERE resultado = 'falla' GROUP BY substr(momento, 1, 13)"
aceptar por-hora "SELECT strftime('%Y-%m-%d %H:00', momento), COUNT(*) FROM intentos WHERE resultado = 'falla' GROUP BY 1"
aceptar con-areas "SELECT f.cuenta, f.n, (SELECT COUNT(*) FROM permisos p WHERE p.cuenta = f.cuenta) FROM (SELECT cuenta, COUNT(*) AS n FROM intentos WHERE resultado = 'falla' GROUP BY cuenta) f"

# --- La solución de la clase ---
aceptar por-cuenta "SELECT cuenta, COUNT(*) AS fallos
FROM intentos
WHERE resultado = 'falla'
GROUP BY cuenta
ORDER BY fallos DESC;"
aceptar por-hora "SELECT $hora AS hora, COUNT(*) AS fallos
FROM intentos
WHERE resultado = 'falla'
GROUP BY hora
ORDER BY hora;"
aceptar tres-o-mas "SELECT cuenta, $hora AS hora, COUNT(*) AS fallos
FROM intentos
WHERE resultado = 'falla'
GROUP BY cuenta, hora
HAVING COUNT(*) >= 3
ORDER BY hora;"
aceptar equipos "SELECT cuenta, COUNT(*) AS intentos, COUNT(equipo) AS con_equipo,
       COUNT(DISTINCT equipo) AS equipos
FROM intentos
GROUP BY cuenta
ORDER BY cuenta;"
aceptar con-areas "SELECT intentos.cuenta, COUNT(DISTINCT intentos.id) AS fallos,
       COUNT(DISTINCT permisos.area) AS areas
FROM intentos
LEFT JOIN permisos ON permisos.cuenta = intentos.cuenta
WHERE intentos.resultado = 'falla'
GROUP BY intentos.cuenta
ORDER BY fallos DESC;"
aceptar puerta "SELECT tarjeta, SUM(veces) AS veces_rechazada
FROM rechazos
GROUP BY tarjeta
ORDER BY veces_rechazada DESC;"
bash check.sh

# --- La consola, tal como la usa la práctica ---
if command -v sqlite3 > /dev/null; then
    echo "Consola: $(sqlite3 --version | cut -d' ' -f1)"
    printf '%s\n' '.read trabajo/tres-o-mas.sql' 'SELECT id, relojero FROM visitas WHERE id = 3;' |
        sqlite3 -readonly -box -nullvalue NULL trabajo/taller.db > consola.txt 2>&1 ||
        { cat consola.txt; fallar 'la consola salió con error'; }
    cat consola.txt
    grep -Fq '2026-09-14 21' consola.txt || fallar 'la consola no leyó el archivo'
    grep -Eq '3 .*NULL' consola.txt || fallar 'la consola no mostró NULL'
    if sqlite3 -readonly trabajo/taller.db 'DELETE FROM intentos;' > /dev/null 2>&1; then
        fallar 'la consola dejó borrar con -readonly'
    fi
else
    echo 'Sin sqlite3 en esta máquina: la consola quedó sin probar.'
fi
python3 taller.py consulta trabajo/tres-o-mas.sql
echo 'Pruebas completas.'
