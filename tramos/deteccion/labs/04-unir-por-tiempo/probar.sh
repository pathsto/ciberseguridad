#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica en una carpeta temporal.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
lab=$PWD
tmp=$(mktemp -d "${TMPDIR:-/tmp}/tiempo.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
cp -R datos taller.py revisar.py preparar.sh check.sh "$tmp/"
cd "$tmp"
export PYTHONDONTWRITEBYTECODE=1

falla() { echo "FALLA: $*" >&2; exit 1; }
tiene() { grep -qF -- "$2" "$1" || { cat "$1" >&2; falla "falta «$2»"; }; }
# acepta <parte> <qué es>: check.sh sale con 0.
acepta() { bash check.sh "$1" > salida 2>&1 || { cat salida >&2; falla "no aceptó: $2"; }; }
# rechaza <código> <parte> <qué es> <texto que tiene que decir>
rechaza() {
    local estado=0
    bash check.sh "$2" > salida 2>&1 || estado=$?
    [[ $estado == "$1" ]] || { cat salida >&2; falla "salió con $estado y no con $1: $3"; }
    tiene salida "$4"
}
# cambiar <archivo> <de> <a>: reemplaza en una copia y comprueba que algo cambió.
cambiar() {
    python3 - "$@" <<'PY'
import sys
from pathlib import Path
archivo, de, a = sys.argv[1:]
texto = Path(archivo).read_text(encoding="utf-8")
assert de in texto, (archivo, de)
Path(archivo).write_text(texto.replace(de, a), encoding="utf-8")
PY
}

python3 -c 'import sqlite3, sys; print("Python", sys.version.split()[0], "con SQLite", sqlite3.sqlite_version)'
bash preparar.sh
if bash preparar.sh > /dev/null 2>&1; then falla 'pisó una carpeta con trabajo'; fi
rechaza 2 a-mano 'la lista sin hacer' 'todavía no tiene ningún renglón'
for parte in por-hora regla a-tal-hora; do rechaza 2 "$parte" 'el archivo sin completar' 'todavía no tiene una consulta'; done

echo '== los registros: veinte eventos, y cada línea original dice lo mismo que sus columnas'
python3 - <<'PY'
import taller
veinte, bordes = taller.leer_filas("veinte"), taller.leer_filas("bordes")
assert len(veinte) == 20
for filas in (veinte, bordes):
    por_id = {f["id"]: f for f in filas}
    assert len(por_id) == len(filas)
    for f in filas:
        partes = f["original"].split()
        datos = dict(p.split("=", 1) for p in partes[3:])
        assert partes[:3] == [f["hora"], f["equipo"], f["accion"]], f
        assert (datos.get("cuenta", ""), datos.get("resultado", "")) == (f["actor"], f["resultado"]), f
        assert f["hora"] < f["hora_llegada"], f
        assert datos.get("desde", "") == f["origen"] and f["id"].startswith(f"{f['fuente']}.log:"), f
        if f["repite"]:
            primera = por_id[f["repite"]]
            assert primera["original"] == f["original"] and not primera["repite"] and primera["hora_llegada"] < f["hora_llegada"]
    base = taller.crear_base(filas)
    ingresos = sum(f["accion"] == "ingreso" for f in filas)
    assert base.execute("SELECT COUNT(*), COUNT(DISTINCT id) FROM ingresos").fetchone() == (ingresos, ingresos)
PY

echo '== parte 2: a mano'
bien='ingresos.log:5 no
ingresos.log:6 avisa
ingresos.log:12 no
ingresos.log:18 dudoso'
printf '%s\n' "$bien" > trabajo/a-mano.txt; acepta a-mano 'la solución'
printf '# nota\nINGRESOS.LOG:18: Doubtful\ningresos:06, alert\ningresos.log:5 | no\n\ningresos-12 no.\n' > trabajo/a-mano.txt
acepta a-mano 'otro orden, en inglés y sin los ceros'
printf '%s\n' "${bien/:12 no/:12 avisa}" > trabajo/a-mano.txt; rechaza 1 a-mano 'los 601 segundos' 'ingresos.log:12: revisalo'
printf '%s\n' "${bien/:18 dudoso/:18 avisa}" > trabajo/a-mano.txt; rechaza 1 a-mano 'el repetido contado' 'ingresos.log:18: revisalo'
printf '%s\n' "${bien/:18 dudoso/:18 no}" > trabajo/a-mano.txt; rechaza 1 a-mano 'el dudoso descartado' 'ingresos.log:18: revisalo'
printf '%s\n' "${bien#*$'\n'}" > trabajo/a-mano.txt; rechaza 1 a-mano 'uno de menos' 'falta 1 ingreso correcto'
printf '%s\n' "$bien" 'ingresos.log:7 no' > trabajo/a-mano.txt; rechaza 1 a-mano 'un fallo en la lista' 'ingresos.log:7: no es un ingreso correcto'
printf '%s\n' "$bien" 'ingresos.log:6 no' > trabajo/a-mano.txt; rechaza 2 a-mano 'dos respuestas para uno' 'está en dos renglones'
printf 'ingresos.log:6 quizás\n' > trabajo/a-mano.txt; rechaza 2 a-mano 'una palabra que no va' 'No entiendo'
printf '%s\n' "$bien" > trabajo/a-mano.txt

echo '== parte 3: por hora de reloj'
cat > por-hora.sql <<'SQL'
SELECT identidad, strftime('%Y-%m-%d %H', hora) AS hora_de_reloj,
       SUM(resultado = 'fallo') AS fallos, SUM(resultado = 'éxito') AS correctos
FROM ingresos
WHERE repite IS NULL
GROUP BY identidad, hora_de_reloj
HAVING fallos >= 5 AND correctos >= 1
ORDER BY hora_de_reloj, identidad;
SQL
hora() { cp por-hora.sql trabajo/por-hora.sql; cambiar trabajo/por-hora.sql "$1" "$2"; }
cp por-hora.sql trabajo/por-hora.sql; acepta por-hora 'la solución'
hora "strftime('%Y-%m-%d %H', hora)" 'substr(hora, 1, 13)'; acepta por-hora 'la hora cortada del texto'
hora "WHERE repite IS NULL" ''; rechaza 1 por-hora 'los repetidos contados' 'no tendría que salir'
hora '%Y-%m-%d %H' '%H'; rechaza 1 por-hora 'la hora sin la fecha' 'no tendría que salir'
hora ' AND correctos >= 1' ''; rechaza 1 por-hora 'sin pedir el ingreso correcto' 'no tendría que salir'
hora 'fallos >= 5' 'fallos > 5'; rechaza 1 por-hora 'más de cinco' 'falta: Tomás Luna'
hora 'AS hora_de_reloj' 'AS h'; cambiar trabajo/por-hora.sql hora_de_reloj h; rechaza 2 por-hora 'otro nombre de columna' 'Falta la columna hora_de_reloj'
cp por-hora.sql trabajo/por-hora.sql

echo '== partes 4 y 5: la regla'
cat > regla.sql <<'SQL'
WITH con_segundos AS (
  SELECT id, hora, identidad, resultado, repite,
         CAST(strftime('%s', hora) AS INTEGER) AS segundos
  FROM ingresos
), contados AS (
  SELECT id, hora, identidad, resultado, repite,
         COUNT(*) FILTER (WHERE resultado = 'fallo' AND repite IS NULL) OVER (
           PARTITION BY identidad ORDER BY segundos
           RANGE BETWEEN 600 PRECEDING AND 1 PRECEDING
         ) AS seguros,
         COUNT(*) FILTER (WHERE resultado = 'fallo') OVER (
           PARTITION BY identidad ORDER BY segundos
           RANGE BETWEEN 600 PRECEDING AND CURRENT ROW
         ) AS posibles
  FROM con_segundos
)
SELECT id, identidad, hora, seguros, posibles,
       CASE WHEN seguros >= 5 THEN 'avisa' ELSE 'dudoso' END AS veredicto
FROM contados
WHERE resultado = 'éxito' AND repite IS NULL AND posibles >= 5
ORDER BY hora;
SQL
regla() { cp regla.sql trabajo/regla.sql; while (( $# )); do cambiar trabajo/regla.sql "$1" "$2"; shift 2; done; }
regla; acepta regla 'la solución'
# Otras formas de escribir lo mismo.
regla "CAST(strftime('%s', hora) AS INTEGER)" "strftime('%s', hora) - 0"; acepta regla 'los segundos por una resta'
if python3 -c 'import sqlite3, sys; sys.exit(sqlite3.sqlite_version_info < (3, 38))'; then
    regla "CAST(strftime('%s', hora) AS INTEGER)" 'unixepoch(hora)'; acepta regla 'unixepoch'
fi
regla 'posibles >= 5' '1' "ELSE 'dudoso'" "WHEN posibles >= 5 THEN 'dudoso' ELSE 'no'"; acepta regla 'con las filas que dan no'
cat > trabajo/regla.sql <<'SQL'
SELECT bien.id, CASE WHEN SUM(f.repite IS NULL AND f.hora < bien.hora) >= 5 THEN 'avisa' ELSE 'dudoso' END AS veredicto
FROM ingresos AS bien
JOIN ingresos AS f ON f.identidad = bien.identidad AND f.resultado = 'fallo'
 AND strftime('%s', bien.hora) - strftime('%s', f.hora) BETWEEN 0 AND 600
WHERE bien.resultado = 'éxito' AND bien.repite IS NULL
GROUP BY bien.id
HAVING COUNT(*) >= 5
SQL
acepta regla 'la tabla unida con ella misma'
# Las equivocaciones más probables. Cada una tiene que fallar con los registros de la clase.
mal() { rechaza 1 regla "$1" "$2"; tiene salida "con la base $3"; }
regla RANGE ROWS; mal 'ROWS en lugar de RANGE' 'no tendría que salir: ingresos.log:12' veinte
regla 600 601; mal 'un segundo de más' 'no tendría que salir: ingresos.log:12' veinte
regla 600 599; mal 'el borde afuera' 'falta: ingresos.log:92 | avisa' bordes
regla 'PARTITION BY identidad' ''; mal 'todas las identidades juntas' 'no tendría que salir' veinte
regla 'PARTITION BY identidad' 'PARTITION BY actor' 'hora, identidad, resultado' 'hora, identidad, actor, resultado'
mal 'por nombre de cuenta' 'falta: ingresos.log:6 | avisa' veinte
regla ' AND repite IS NULL) OVER' ') OVER'; mal 'la línea repetida como segura' 'ingresos.log:18 | avisa' veinte
regla '1 PRECEDING' 'CURRENT ROW'; mal 'el empate como seguro' 'ingresos.log:103 | avisa' bordes
regla 'AND CURRENT ROW' 'AND 1 PRECEDING'; mal 'el empate descartado' 'falta: ingresos.log:103 | dudoso' bordes
regla 'posibles >= 5' 'seguros >= 5'; mal 'sin la lista de dudosos' 'falta: ingresos.log:18 | dudoso' veinte
regla "strftime('%s', hora)" "strftime('%s', hora_llegada)"; mal 'la ventana por hora de llegada' 'falta: ingresos.log:122 | avisa' bordes
regla 'AND 1 PRECEDING' 'AND 600 FOLLOWING' 'AND CURRENT ROW' 'AND 600 FOLLOWING'; mal 'sin mirar el orden' 'no tendría que salir' bordes
# Estas dos no dan error: devuelven cero filas, como avisa el README.
vacia() { python3 taller.py correr trabajo/regla.sql > salida 2>&1 || falla "$1 dio error"; tiene salida '(0 filas)'; }
regla "'éxito'" "'exito'"; vacia 'exito sin tilde'; mal 'exito sin tilde' 'falta: ingresos.log:6 | avisa' veinte
regla "CAST(strftime('%s', hora) AS INTEGER)" "strftime('%s', hora)"; vacia 'los segundos como texto'; mal 'los segundos como texto' 'falta: ingresos.log:6 | avisa' veinte
printf "SELECT 'ingresos.log:6' AS id, 'avisa' AS veredicto UNION ALL SELECT 'ingresos.log:18', 'dudoso'\n" > trabajo/regla.sql
mal 'las respuestas escritas a mano' 'falta: ingresos.log:92' bordes
cat > trabajo/regla.sql <<'SQL'
SELECT id, CASE id WHEN 'ingresos.log:18' THEN 'dudoso' WHEN 'ingresos.log:103' THEN 'dudoso' ELSE 'avisa' END AS veredicto
FROM ingresos WHERE id || substr(hora, 9, 2) IN
  ('ingresos.log:617', 'ingresos.log:1817', 'ingresos.log:9218', 'ingresos.log:10318', 'ingresos.log:12218', 'ingresos.log:14618')
SQL
rechaza 1 regla 'las respuestas de las dos bases, copiadas' 'con otros registros, guardados en trabajo/otra.db'
[[ -f trabajo/otra.db ]] || falla 'no guardó los otros registros'
python3 taller.py mostrar --base otra > /dev/null
regla '  SELECT id, hora' '  SELECT id'; rechaza 2 regla 'una columna que no está' 'SQLite no pudo correr la consulta'
echo 'DELETE FROM eventos' > trabajo/regla.sql; rechaza 2 regla 'algo que borra' 'La consulta'
if python3 taller.py correr trabajo/regla.sql > salida 2>&1; then falla 'dejó borrar'; fi
echo "SELECT id, 'avisa' AS veredicto, COUNT(*) OVER () AS seguros FROM ingresos WHERE seguros >= 5" > trabajo/regla.sql
rechaza 2 regla 'una ventana en el WHERE' 'misuse of aliased window function'
regla

echo '== parte 5: a tal hora'
corte() { cp regla.sql trabajo/a-tal-hora.sql; cambiar trabajo/a-tal-hora.sql "  FROM ingresos" "  FROM ingresos
  WHERE $1"; }
corte 'hora_llegada <= :corte'; cp trabajo/a-tal-hora.sql a-tal-hora.sql; acepta a-tal-hora 'la solución'
corte 'hora_llegada < :corte'; rechaza 1 a-tal-hora 'sin lo que llegó justo' 'falta'
corte 'hora <= :corte'; rechaza 1 a-tal-hora 'por la hora del hecho' 'no tendría que salir'
corte ":corte IS NOT NULL"; rechaza 1 a-tal-hora 'sin filtrar' 'no tendría que salir'
cp a-tal-hora.sql trabajo/a-tal-hora.sql
if python3 taller.py correr trabajo/a-tal-hora.sql > salida 2>&1; then falla 'corrió sin el corte'; fi
tiene salida 'falta decirle una hora'
if python3 taller.py correr trabajo/a-tal-hora.sql --corte 15:10 > salida 2>&1; then falla 'aceptó una hora a medias'; fi
tiene salida 'No entiendo la hora'

for _ in 1 2 3 4 5; do bash check.sh; done

echo '== lo que publica la clase es lo que sale'
clase=$lab/../../clases/04-unir-por-tiempo
if [[ -f $clase/practica.md ]]; then
    python3 - "$clase" <<'PY'
import re
import sqlite3
import subprocess
import sys
from pathlib import Path

clase = Path(sys.argv[1])


def sale(*args):
    r = subprocess.run([sys.executable, "taller.py", *args], capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, (args, r.stderr)
    return r.stdout.strip()


def bloques(texto, lengua):
    return re.findall(rf"^ *```{lengua}\n(.*?)^ *```", texto, re.S | re.M)


def filas(salida):
    return [linea.split()[0] for linea in salida.splitlines()[1:-1]]


for lengua in ("", ".en"):
    if lengua and not (clase / "practica.en.md").is_file():
        continue
    lectura = (clase / f"lectura-2{lengua}.md").read_text(encoding="utf-8")
    practica = (clase / f"practica{lengua}.md").read_text(encoding="utf-8")
    solucion = (clase / f"solucion-practica{lengua}.md").read_text(encoding="utf-8")

    # Segunda lectura: la consulta publicada, corrida sobre los ingresos del vivero.
    vivero = sqlite3.connect(":memory:")
    vivero.execute("CREATE TABLE ingresos (id TEXT, hora TEXT, identidad TEXT, resultado TEXT)")
    vivero.executemany("INSERT INTO ingresos VALUES (?, '2026-03-02T' || ? || 'Z', ?, ?)", [
        ("v01", "08:57:20", "Marga", "fallo"), ("v02", "08:58:40", "Marga", "fallo"),
        ("v03", "09:00:10", "Marga", "fallo"), ("v04", "09:01:00", "Marga", "éxito"),
        ("v05", "09:10:00", "Dino", "fallo"), ("v06", "09:12:30", "Dino", "fallo"),
        ("v07", "09:14:20", "Dino", "fallo"), ("v08", "09:16:00", "Dino", "éxito"),
        ("v09", "10:00:00", "Olga", "fallo"), ("v10", "10:00:00", "Olga", "fallo"),
        ("v11", "10:02:00", "Olga", "fallo"), ("v12", "10:05:00", "Olga", "éxito")])
    consulta = bloques(lectura, "sql")[0]
    todas = vivero.execute(consulta).fetchall()
    publicada = [tuple(r.split()) for r in bloques(lectura, "text")[0].splitlines()]
    assert publicada[0] == ("id", "identidad", "reloj", "resultado", "fallos")
    assert publicada[1:] == [tuple(map(str, f)) for f in todas[:8]], (lengua, todas)
    assert [f[4] for f in todas[8:]] == [2, 2, 3, 3]
    assert "`v09` 2, `v10` 2, `v11` 3" in solucion, lengua
    # Con ROWS, Dino llega a 3.
    por_filas = vivero.execute(consulta.replace("RANGE BETWEEN 300", "ROWS BETWEEN 3")).fetchall()
    assert por_filas[7][4] == 3

    # Práctica: las veinte filas, y las consultas que se copian.
    assert sale("mostrar") in practica, lengua
    senales, cerca = bloques(practica, "sql")
    Path("senales.sql").write_text(senales, encoding="utf-8")
    Path("cerca.sql").write_text(cerca, encoding="utf-8")
    par = sale("correr", "cerca.sql", "--base", "bordes")
    assert filas(par) == ["ingresos.log:177", "ingresos.log:183"]
    assert "motivo=clave-vencida vencio=2026-11-18T21:00:00Z" in par and "motivo=clave-vencida vencio=2026-11-18T21:00:00Z" in solucion

    # Solución: las consultas y sus salidas.
    for archivo in ("por-hora.sql", "regla.sql"):
        assert Path(archivo).read_text(encoding="utf-8").strip() in solucion, (lengua, archivo)
        for base in ("veinte", "bordes"):
            assert sale("correr", archivo, "--base", base) in solucion, (lengua, archivo, base)
    horas = [f"2026-11-18T{h}Z" for h in ("14:40:00", "15:10:00", "15:40:04", "15:40:05")]
    cortes = [sale("correr", "a-tal-hora.sql", "--base", "bordes", "--corte", h) for h in horas]
    assert [filas(c) for c in cortes] == [["ingresos.log:92", "ingresos.log:103"]] * 3 + [["ingresos.log:92", "ingresos.log:103", "ingresos.log:122"]]
    assert cortes[3] in solucion, lengua
    assert sale("correr", "senales.sql", "--base", "bordes", "--corte", horas[1]) in solucion, lengua

# Los plazos de la parte 6, y qué pasa con ROWS en la parte 4.
regla = Path("regla.sql").read_text(encoding="utf-8")
esperados = {300: "103 146", 600: "92 103 122 146", 1800: "92 103 122 146 33", 3600: "92 103 122 146 33 166"}
for plazo, ids in esperados.items():
    Path("plazo.sql").write_text(regla.replace("600", str(plazo)), encoding="utf-8")
    assert [i.split(":")[1] for i in filas(sale("correr", "plazo.sql", "--base", "bordes"))] == ids.split(), plazo
Path("plazo.sql").write_text(regla.replace("RANGE", "ROWS"), encoding="utf-8")
assert filas(sale("correr", "plazo.sql")) == ["ingresos.log:6", "ingresos.log:12", "ingresos.log:18"]

# La puerta del museo, resuelta aparte.
practica = (clase / "practica.md").read_text(encoding="utf-8")
museo = []
for r in practica.split("```text\nid  hora      puerta")[1].split("```")[0].splitlines()[1:]:
    p = r.split()
    h, m, s = map(int, p[1].split(":"))
    museo.append((p[0], h * 3600 + m * 60 + s, p[3], p[4], len(p) > 5))


def puerta(hasta, plazo=300, sin=()):
    salida = {}
    for id_, t, quien, que, _ in museo:
        if que != "pase" or t > hasta:
            continue
        v = [x for x in museo if x[0] not in sin and x[2] == quien and x[3] == "rechazo" and 0 <= t - x[1] <= plazo]
        seguros = sum(not x[4] and x[1] < t for x in v)
        salida[id_] = "avisa" if seguros >= 3 else "dudoso" if len(v) >= 3 else "no"
    return salida


assert len(museo) == 17
assert puerta(11.5 * 3600, sin="g") == {"d": "avisa", "h": "no"}
assert puerta(43800) == {"d": "avisa", "h": "dudoso", "l": "dudoso", "m": "no", "q": "no"}
assert puerta(43800, 309)["q"] == "no" and puerta(43800, 310)["q"] == "avisa"
print("Las salidas de la lectura, la práctica y la solución coinciden.")
PY
fi
echo 'Todo bien.'
