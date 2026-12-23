#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica en una carpeta temporal.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d "${TMPDIR:-/tmp}/restricciones.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
cp ./*.sql turnos.py preparar.sh check.sh "$tmp/"
cd "$tmp"

fallar() { echo "FALLÓ: $*" >&2; exit 1; }

# salir <código> <orden>...: la salida queda en salida.txt.
salir() {
    local codigo=$1 estado=0; shift
    "$@" > salida.txt 2>&1 || estado=$?
    [[ $estado == "$codigo" ]] || { cat salida.txt; fallar "salió con $estado y no con $codigo: $*"; }
}
dice() { grep -Fq -- "$1" salida.txt || { cat salida.txt; fallar "no dijo «$1»"; }; }

python3 -c 'import sqlite3; print("SQLite de Python:", sqlite3.sqlite_version)'

cat > resuelto.sql <<'SQL'
CREATE TABLE sillon (
  codigo      TEXT PRIMARY KEY
) STRICT;

CREATE TABLE paciente (
  ficha       INTEGER PRIMARY KEY,
  nombre      TEXT NOT NULL CHECK (nombre <> ''),
  documento   TEXT UNIQUE,
  nacimiento  INTEGER
) STRICT;

CREATE TABLE turno (
  numero      INTEGER PRIMARY KEY,
  paciente    INTEGER NOT NULL REFERENCES paciente (ficha),
  sillon      TEXT NOT NULL REFERENCES sillon (codigo),
  dia         TEXT NOT NULL CHECK (dia IS date(dia)),
  hora        TEXT NOT NULL CHECK (hora IS strftime('%H:%M', hora)),
  minutos     INTEGER NOT NULL CHECK (minutos IN (20, 40, 60)),
  tipo        TEXT NOT NULL CHECK (tipo IN ('primera', 'control')),
  UNIQUE (sillon, dia, hora)
) STRICT;
SQL

cat > filas-resueltas.sql <<'SQL'
-- v1 espera: entra
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo)
  VALUES (14, 'S2', '2027-03-02', '10:00', 40, 'control');
-- v2 espera: entra
INSERT INTO paciente (ficha, nombre, documento, nacimiento)
  VALUES (15, 'Darío Funes', NULL, 1990);
-- v3 espera: entra
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo)
  VALUES (14, 'S1', '2027-03-03', '10:00', 20, 'control');
-- m1 espera: PRIMARY KEY
INSERT INTO sillon (codigo) VALUES ('S1');
-- m2 espera: PRIMARY KEY
INSERT INTO sillon (codigo) VALUES (NULL);
-- m3 espera: NOT NULL
INSERT INTO paciente (ficha, nombre, documento, nacimiento)
  VALUES (15, NULL, 'D-503', 1990);
-- m4 espera: CHECK
INSERT INTO paciente (ficha, nombre, documento, nacimiento)
  VALUES (15, '', 'D-503', 1990);
-- m5 espera: UNIQUE
INSERT INTO paciente (ficha, nombre, documento, nacimiento)
  VALUES (15, 'Darío Funes', 'D-501', 1990);
-- m6 espera: STRICT
INSERT INTO paciente (ficha, nombre, documento, nacimiento)
  VALUES (15, 'Darío Funes', 'D-503', 'no sabe');
-- m7 espera: FOREIGN KEY
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo)
  VALUES (99, 'S2', '2027-03-02', '10:00', 40, 'control');
-- m8 espera: CHECK
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo)
  VALUES (14, 'S2', '2027-03-02', '10:00', 30, 'control');
-- m9 espera: CHECK
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo)
  VALUES (14, 'S2', '2027-03-02', '10:00', NULL, 'control');
-- m10 espera: UNIQUE
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo)
  VALUES (14, 'S1', '2027-03-02', '10:00', 20, 'control');
SQL

# El recorrido de quien estudia.
bash preparar.sh > /dev/null
salir 1 bash check.sh
dice 'Regla 1: entró un código de sillón repetido.'
dice 'La tabla turno no es STRICT.'
salir 1 bash preparar.sh
cp resuelto.sql trabajo/reglas.sql
salir 1 bash check.sh
dice 'todas dieron lo previsto'
dice 'Faltan filas'
cp filas-resueltas.sql trabajo/filas.sql
salir 0 bash check.sh
dice 'Predicciones que coinciden: 11 de 13.'
cat salida.txt

# Las pruebas usan valores al azar: tienen que dar lo mismo siempre.
for _ in 1 2 3 4 5; do salir 0 python3 turnos.py reglas; done

# sin <regla> <texto> <reemplazo>: al sacar una restricción avisa esa regla y ninguna otra.
sin() {
    python3 - "$2" "$3" <<'PY'
import sys
texto = open('resuelto.sql', encoding='utf-8').read()
assert texto.count(sys.argv[1]) == 1, sys.argv[1]
open('rota.sql', 'w', encoding='utf-8').write(texto.replace(sys.argv[1], sys.argv[2]))
PY
    salir 1 python3 turnos.py reglas rota.sql
    dice "Regla $1: "
    if grep '^Regla ' salida.txt | grep -Fv "Regla $1: "; then fallar "avisó de otra regla al sacar «$2»"; fi
}
sin 1 'codigo      TEXT PRIMARY KEY' 'codigo      TEXT UNIQUE'
sin 2 'ficha       INTEGER PRIMARY KEY' 'ficha       INTEGER UNIQUE'
sin 3 "NOT NULL CHECK (nombre <> '')" "CHECK (nombre <> '')"
sin 3 "NOT NULL CHECK (nombre <> '')" 'NOT NULL'
sin 4 'documento   TEXT UNIQUE' 'documento   TEXT'
sin 5 'nacimiento  INTEGER' 'nacimiento  ANY'
sin 6 'INTEGER NOT NULL REFERENCES paciente (ficha)' 'INTEGER REFERENCES paciente (ficha)'
sin 6 'NOT NULL REFERENCES sillon (codigo)' 'NOT NULL'
sin 7 'NOT NULL CHECK (minutos IN (20, 40, 60))' 'CHECK (minutos IN (20, 40, 60))'
sin 7 " CHECK (tipo IN ('primera', 'control'))" ''
sin 8 'UNIQUE (sillon, dia, hora)' 'UNIQUE (sillon, dia, hora, paciente)'
sin 8 'UNIQUE (sillon, dia, hora)' 'UNIQUE (dia, hora)'
sin 9 'CHECK (dia IS date(dia))' 'CHECK (dia = date(dia))'

# Otras maneras de escribir lo mismo también valen.
sed -e 's/TEXT PRIMARY KEY/TEXT NOT NULL UNIQUE/' -e 's/ficha       INTEGER PRIMARY KEY/ficha       INTEGER NOT NULL UNIQUE/' -e "s/nombre <> ''/length(trim(nombre)) > 0/" \
    -e 's/minutos IN (20, 40, 60)/minutos BETWEEN 20 AND 60 AND minutos % 20 = 0/' resuelto.sql > otra.sql
salir 0 python3 turnos.py reglas otra.sql

# Lo que no se puede leer sale con 2 y dice dónde.
sed 's/documento   TEXT UNIQUE/documento   TEXT NOT NULL UNIQUE/' resuelto.sql > rota.sql
salir 2 python3 turnos.py reglas rota.sql
dice 'no dejan entrar un dato que el consultorio ya tiene'
sed 's/) STRICT/ STRICT/' resuelto.sql > rota.sql
salir 2 python3 turnos.py reglas rota.sql
dice 'la base no entendió las tablas'
salir 2 python3 turnos.py reglas no-existe.sql
# Sin clave en paciente, la clave foránea del turno no tiene a qué apuntar.
sed 's/ficha       INTEGER PRIMARY KEY/ficha       INTEGER/' resuelto.sql > rota.sql
salir 2 python3 turnos.py reglas rota.sql
dice 'foreign key mismatch'
una_fila() { printf '%s\n' "$1" "$2" > fila.sql; }
una_fila '-- m1 espera: REPETIDA' "INSERT INTO sillon (codigo) VALUES ('S1');"
salir 2 python3 turnos.py filas resuelto.sql fila.sql
dice 'fila.sql, línea 1'
una_fila '-- m1 espera: UNIQUE' "INSERT OR IGNORE INTO sillon (codigo) VALUES ('S1');"
salir 2 python3 turnos.py filas resuelto.sql fila.sql
dice 'un INSERT INTO, y uno solo'
una_fila '-- m1 espera: UNIQUE' "INSERT INTO sillon (nombre) VALUES ('S1');"
salir 2 python3 turnos.py filas resuelto.sql fila.sql
dice 'esto no lo frenó una restricción'

# La parte 5: dos reglas se pueden sumar y los turnos que se pisan siguen entrando.
sed 's/^  UNIQUE (sillon, dia, hora)$/  UNIQUE (sillon, dia, hora),\
  UNIQUE (paciente, dia),\
  CHECK (tipo <> '"'primera'"' OR minutos = 60)/' resuelto.sql > trabajo/reglas-2.sql
salir 0 python3 turnos.py reglas trabajo/reglas-2.sql
cat > trabajo/filas-2.sql <<'SQL'
-- m1 espera: CHECK
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo)
  VALUES (13, 'S2', '2027-03-03', '10:00', 40, 'primera');
-- m2 espera: UNIQUE
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo)
  VALUES (13, 'S2', '2027-03-02', '16:00', 20, 'control');
SQL
salir 0 python3 turnos.py filas trabajo/reglas-2.sql trabajo/filas-2.sql
dice 'Predicciones que coinciden: 2 de 2.'
una_fila '-- m1 espera: entra' "INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (14, 'S1', '2027-03-02', '10:20', 20, 'control');"
salir 1 python3 turnos.py filas trabajo/reglas-2.sql fila.sql
dice '<- ENTRÓ'

# La parte 4, en conexiones separadas del mismo archivo.
salir 0 python3 turnos.py crear
python3 - <<'PY'
import sqlite3
TURNO = 'INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (?, ?, ?, ?, ?, ?)'
MALO = (99, 'S2', '2027-03-04', '10:00', 20, 'control')

def abrir():
    return sqlite3.connect('trabajo/consultorio.db', isolation_level=None)

def frena(base, valores):
    try:
        base.execute(TURNO, valores)
    except sqlite3.IntegrityError as error:
        return str(error)
    return None

una = abrir()
una.execute('PRAGMA foreign_keys = ON')
assert frena(una, MALO) == 'FOREIGN KEY constraint failed'
una.close()
otra = abrir()
assert otra.execute('PRAGMA foreign_keys').fetchone() == (0,)
assert frena(otra, MALO) is None
otra.execute('PRAGMA foreign_keys = ON')
assert [f[:3] for f in otra.execute('PRAGMA foreign_key_check')] == [('turno', 3, 'paciente')]
otra.execute('DELETE FROM turno WHERE paciente = 99')
assert otra.execute('PRAGMA foreign_key_check').fetchall() == []
assert frena(otra, (14, 'S2', '2027-03-04', '10:00', 30, 'control')) == 'CHECK constraint failed: minutos IN (20, 40, 60)'
print('Conexiones: la clave foránea frena solo donde se activó; el CHECK, siempre.')
PY

# La consola, si está: los mensajes que cita la clase.
if command -v sqlite3 > /dev/null; then
    sqlite3 --version
    sqlite3 pianos.db < ejemplo.sql
    consola() { sqlite3 pianos.db "PRAGMA foreign_keys = ON; $1" > salida.txt 2>&1 || true; }
    V='INSERT INTO visita (piano, dia, minutos) VALUES'
    consola "$V ('P-01', '2027-04-07', -90);"; dice 'CHECK constraint failed: minutos BETWEEN 30 AND 240'
    consola "$V ('P-01', '2027-04-07', 'un rato');"; dice 'cannot store TEXT value in INTEGER column visita.minutos'
    consola "$V (NULL, '2027-04-07', 90);"; dice 'NOT NULL constraint failed: visita.piano'
    consola "$V ('P-99', '2027-04-07', 90);"; dice 'FOREIGN KEY constraint failed'
    consola "INSERT INTO piano (codigo, lugar) VALUES ('P-01', 'Iglesia');"; dice 'UNIQUE constraint failed: piano.codigo'
    consola "INSERT INTO piano (codigo, lugar) VALUES (NULL, 'Iglesia');"; dice 'NOT NULL constraint failed: piano.codigo'
    consola 'UPDATE visita SET minutos = 300 WHERE numero = 1;'; dice 'CHECK constraint failed'
    consola "DELETE FROM piano WHERE codigo = 'P-01';"; dice 'FOREIGN KEY constraint failed'
    consola 'SELECT count(*) FROM piano; SELECT count(*) FROM visita;'
    [[ $(tr '\n' ' ' < salida.txt) == '2 1 ' ]] || fallar 'una fila frenada quedó en la base'
    consola "$V ('P-02', '2027-04-07', '90'); $V ('P-02', '2027-04-08', NULL); SELECT typeof(minutos) FROM visita;"
    [[ $(tr '\n' ' ' < salida.txt) == 'integer integer null ' ]] || { cat salida.txt; fallar 'cambió qué entra en minutos'; }
fi
echo 'Pruebas completas.'
