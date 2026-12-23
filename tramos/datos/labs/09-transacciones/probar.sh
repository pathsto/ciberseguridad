#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta
# en una carpeta temporal, que se borra al salir. No usa la red.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export TRABAJO=$tmp PYTHONDONTWRITEBYTECODE=1
falla() { echo "FALLA: $*" >&2; exit 1; }
# tiene ARCHIVO TEXTO: el archivo contiene ese texto, tal cual.
tiene() { grep -qF -- "$2" "$1" || { cat "$1" >&2; falla "falta «$2» en $(basename "$1")"; }; }
nueva() { python3 taller.py nueva > /dev/null; }
# quedan GALPON PLAZA: lo que hay guardado, visto con otra conexión.
quedan() {
    python3 taller.py ver | tee "$tmp/ver"
    [[ $(awk '$1 == "galpon" || $1 == "plaza" { printf "%s ", $2 }' "$tmp/ver") == "$1 $2 " ]] || falla "se esperaba galpon $1, plaza $2"
}
# mover SALIDA ARGUMENTOS...: corre mover.py y controla su código de salida.
mover() {
    local esperada=$1 codigo=0
    shift
    echo "\$ mover.py $*"
    python3 "$tmp/mover.py" "$@" > "$tmp/salida" 2>&1 || codigo=$?
    cat "$tmp/salida"
    [[ $codigo == "$esperada" ]] || falla "salió con $codigo y se esperaba $esperada"
}

python3 --version
python3 -c 'import sqlite3; print("SQLite de Python:", sqlite3.sqlite_version)'
echo "Consola: $(sqlite3 --version)"

echo '== parte 2: el programa dado, sin BEGIN'
nueva; quedan 20 10
mover 0 galpon plaza 4; quedan 16 14
nueva; mover 9 galpon plaza 4 --cortar; quedan 16 10
[[ ! -e $tmp/gubias.db-journal ]] || falla 'no se esperaba un -journal'

echo '== parte 2: con BEGIN y COMMIT'
python3 solucion.py medio > "$tmp/mover.py"
nueva; mover 9 galpon plaza 4 --cortar
ls "$tmp"
[[ -e $tmp/gubias.db-journal ]] || falla 'se esperaba un -journal después del corte'
quedan 20 10
mover 0 galpon plaza 4; quedan 16 14
[[ ! -e $tmp/gubias.db-journal ]] || falla 'el -journal tenía que irse con el siguiente traslado'

echo '== lectura 1: el módulo sqlite3 sin isolation_level=None'
sed 's/, isolation_level=None//' mover.py > "$tmp/mover.py"
if grep -q 'isolation_level=None)' "$tmp/mover.py"; then falla 'no se sacó isolation_level'; fi
nueva; mover 9 galpon plaza 4 --cortar; quedan 20 10
echo '-- y sin commit(), un traslado que termina bien tampoco se guarda'
mover 0 galpon plaza 4; quedan 20 10

echo '== parte 3: la restricción en el medio, en la consola'
cat > "$tmp/consola.sql" <<'SQL'
BEGIN;
UPDATE sedes SET gubias = gubias - 6 WHERE sede = 'galpon';
UPDATE sedes SET gubias = gubias + 6 WHERE sede = 'plaza';
SELECT sede, gubias FROM sedes;
BEGIN;
SQL
# consola PROGRAMA...: escribe los dos finales, COMMIT y ROLLBACK, y mira qué queda.
consola() {
    nueva
    { cat "$tmp/consola.sql"; echo 'COMMIT;'; } | "$@" "$tmp/gubias.db" > "$tmp/salida" 2>&1 || true
    cat "$tmp/salida"
    tiene "$tmp/salida" 'CHECK constraint failed: entran_en_el_tablero'
    tiene "$tmp/salida" 'cannot start a transaction within a transaction'
    quedan 14 10
    nueva
    { cat "$tmp/consola.sql"; echo 'ROLLBACK;'; echo 'COMMIT;'; } | "$@" "$tmp/gubias.db" > "$tmp/salida" 2>&1 || true
    cat "$tmp/salida"
    tiene "$tmp/salida" 'cannot commit - no transaction is active'
    quedan 20 10
    # Salir sin COMMIT ni ROLLBACK también deshace.
    nueva
    "$@" "$tmp/gubias.db" < "$tmp/consola.sql" > /dev/null 2>&1 || true
    quedan 20 10
}
consola sqlite3
if python3 -c 'import sys; sys.exit(sys.version_info < (3, 12))'; then
    echo '-- la consola de Python'
    consola python3 -m sqlite3
fi

echo '== parte 3: la primera ventana no guardó, y la segunda ve lo de antes'
nueva
python3 - "$tmp/gubias.db" <<'PY'
import sqlite3, sys
una = sqlite3.connect(sys.argv[1], isolation_level=None)
otra = sqlite3.connect(sys.argv[1], isolation_level=None)
una.execute("BEGIN")
una.execute("UPDATE sedes SET gubias = gubias - 6 WHERE sede = 'galpon'")
consulta = "SELECT gubias FROM sedes WHERE sede = 'galpon'"
adentro, afuera = una.execute(consulta).fetchone(), otra.execute(consulta).fetchone()
print("adentro:", adentro, "afuera:", afuera)
assert (adentro, afuera) == ((14,), (20,))
PY

echo '== parte 4: BEGIN y COMMIT no alcanzan'
python3 solucion.py medio > "$tmp/mover.py"
nueva; mover 0 galpon plaza 6; tiene "$tmp/salida" 'Traslado terminado.'; quedan 14 10
nueva; mover 0 galpon plasa 4; tiene "$tmp/salida" 'No hay ninguna fila para la sede plasa'; quedan 16 10
nueva; mover 0 plaza galpon 12; quedan 32 10
for programa in dado medio; do
    if [[ $programa == dado ]]; then cp mover.py "$tmp/mover.py"; else python3 solucion.py medio > "$tmp/mover.py"; fi
    if bash check.sh > "$tmp/salida"; then falla "check.sh aprobó el programa $programa"; fi
    tail -n 1 "$tmp/salida"
done

echo '== parte 4: corregido'
python3 solucion.py entero > "$tmp/mover.py"
nueva
mover 1 galpon plaza 6; quedan 20 10
mover 1 galpon plasa 4; quedan 20 10
mover 1 plaza galpon 12; quedan 20 10
mover 9 galpon plaza 4 --cortar; quedan 20 10
mover 0 galpon plaza 4; quedan 16 14
for _ in 1 2 3; do bash check.sh > "$tmp/salida" || { cat "$tmp/salida"; falla 'check.sh rechazó la solución'; }; done
cat "$tmp/salida"
echo '-- sin ROLLBACK también queda como antes, porque la base se cierra'
python3 solucion.py entero | grep -v 'ROLLBACK' > "$tmp/mover.py"
bash check.sh > "$tmp/salida" || { cat "$tmp/salida"; falla 'check.sh rechazó un programa sin ROLLBACK'; }
echo '-- otra manera válida: una excepción y el módulo que abre la transacción'
cat > "$tmp/mover.py" <<'PY'
import os, sqlite3, sys
desde, hacia, cuantas = sys.argv[1], sys.argv[2], int(sys.argv[3])
con = sqlite3.connect(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gubias.db"))
with con:
    for sede, cantidad in ((desde, -cuantas), (hacia, cuantas)):
        hecho = con.execute("UPDATE sedes SET gubias = gubias + ? WHERE sede = ?", (cantidad, sede))
        if hecho.rowcount != 1:
            raise ValueError("no existe la sede " + sede)
PY
bash check.sh > "$tmp/salida" || { cat "$tmp/salida"; falla 'check.sh rechazó otra solución válida'; }
echo '-- dice que terminó aunque haya cancelado'
python3 solucion.py entero | sed 's/Traslado cancelado: no se guardó ningún cambio./Traslado terminado./' > "$tmp/mover.py"
if bash check.sh > "$tmp/salida"; then falla 'check.sh aprobó un programa que miente'; fi
tiene "$tmp/salida" 'dice «Traslado terminado»'

echo '== parte 5: el registro'
ver_caso() { sqlite3 -list "$tmp/caso.db" 'SELECT sede, gubias FROM sedes; SELECT * FROM traslados;' | tr '\n' ' '; }
python3 taller.py caso
codigo=0; sqlite3 -list "$tmp/caso.db" < registro.sql > "$tmp/salida" 2>&1 || codigo=$?
cat "$tmp/salida"; echo "[salida: $codigo]"
[[ $codigo == 1 ]] || falla 'la consola tenía que salir con 1'
tiene "$tmp/salida" 'UNIQUE constraint failed: traslados.numero'
[[ $(ver_caso) == 'galpon|17 plaza|13 6|plaza|galpon|2 7|galpon|plaza|5 ' ]] || falla "quedó $(ver_caso)"
echo '-- correrlo de nuevo con el número 8'
sed 's/(7,/(8,/' registro.sql > "$tmp/ocho.sql"
sqlite3 -list "$tmp/caso.db" < "$tmp/ocho.sql" 2>&1 || true
[[ $(ver_caso) == 'galpon|14 plaza|13 6|plaza|galpon|2 7|galpon|plaza|5 8|galpon|plaza|3 ' ]] || falla "quedó $(ver_caso)"
if python3 -c 'import sys; sys.exit(sys.version_info < (3, 12))'; then
    echo '-- la consola de Python guarda lo mismo y sale con 0'
    python3 taller.py caso
    python3 -m sqlite3 "$tmp/caso.db" < registro.sql > "$tmp/salida" 2>&1 || falla 'la consola de Python tenía que salir con 0'
    tiene "$tmp/salida" 'UNIQUE constraint failed: traslados.numero'
    [[ $(ver_caso) == 'galpon|17 plaza|13 6|plaza|galpon|2 7|galpon|plaza|5 ' ]] || falla "quedó $(ver_caso)"
fi
echo '-- con -bail'
python3 taller.py caso
codigo=0; sqlite3 -list -bail "$tmp/caso.db" < registro.sql 2>&1 || codigo=$?
echo "[salida: $codigo]"
[[ $codigo == 1 ]] || falla '-bail tenía que salir con 1'
[[ $(ver_caso) == 'galpon|20 plaza|10 6|plaza|galpon|2 7|galpon|plaza|5 ' ]] || falla "quedó $(ver_caso)"

echo '== casos de la autoevaluación'
echo '-- quinientas filas, una rechazada, sin -bail'
{
    echo 'CREATE TABLE socios (numero INTEGER PRIMARY KEY, cuota INTEGER CHECK (cuota >= 0));'
    echo 'BEGIN;'
    for n in $(seq 500); do
        if [[ $n == 212 ]]; then echo "INSERT INTO socios VALUES ($n, -1);"; else echo "INSERT INTO socios VALUES ($n, 10);"; fi
    done
    echo 'COMMIT;'
} > "$tmp/socios.sql"
codigo=0; sqlite3 "$tmp/socios.db" < "$tmp/socios.sql" || codigo=$?
cuenta=$(sqlite3 "$tmp/socios.db" 'SELECT count(*) FROM socios')
echo "$cuenta filas, salida $codigo"
[[ $cuenta == 499 && $codigo == 1 ]] || falla 'se esperaban 499 filas y salida 1'
echo '-- un UPDATE rechazado no deja a medias sus propias filas'
sqlite3 "$tmp/precios.db" "CREATE TABLE p (n INTEGER PRIMARY KEY, v INTEGER CHECK (v <= 100)); INSERT INTO p VALUES (1, 50), (2, 60), (3, 95);"
sqlite3 "$tmp/precios.db" 'UPDATE p SET v = v + 10;' 2>&1 || true
[[ $(sqlite3 "$tmp/precios.db" 'SELECT group_concat(v) FROM p') == '50,60,95' ]] || falla 'el UPDATE rechazado dejó filas cambiadas'
echo '== todo bien'
