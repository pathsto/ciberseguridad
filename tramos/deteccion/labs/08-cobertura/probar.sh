#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta en una carpeta temporal.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
lab=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1
uname -sm
python3 -c 'import sqlite3, sys; print("Python", sys.version.split()[0], "SQLite", sqlite3.sqlite_version)'
cp ./*.py ./*.sql ./*.sh "$tmp"
cd "$tmp"
bash preparar.sh
if bash preparar.sh 2> caso; then echo 'FALLA: pisó trabajo/' >&2; exit 1; fi
python3 - "$lab/../../clases/08-cobertura" <<'PY'
import re
import subprocess
import sys
from pathlib import Path

clase, trabajo = Path(sys.argv[1]), Path("trabajo")


def correr(*args):
    r = subprocess.run([sys.executable, *args], capture_output=True, text=True, encoding="utf-8")
    return r.returncode, (r.stdout + r.stderr).rstrip()


def acepta(que, caso):
    codigo, salida = correr("revisar.py", que)
    assert codigo == 0, f"no aceptó {caso}:\n{salida}"


def rechaza(que, caso, *textos, codigo=1):
    dio, salida = correr("revisar.py", que)
    assert dio == codigo, f"salió con {dio} y no con {codigo}: {caso}\n{salida}"
    for texto in textos:
        assert texto in salida, f"falta «{texto}» en {caso}:\n{salida}"


def cambiar(texto, *pares):
    for de, a in pares:
        assert de in texto, f"no está: {de}"
        texto = texto.replace(de, a)
    return texto


def con(consulta):
    (trabajo / "cobertura.sql").write_text(consulta, encoding="utf-8")


print("== la consulta publicada en la solución")
rechaza("consulta", "una consulta sin escribir", "todavía no tiene una consulta", codigo=2)
solucion = (clase / "solucion-practica.md").read_text(encoding="utf-8")
buena = re.search(r"```sql\n(.*?)\n```", solucion, re.S).group(1)
con(buena)
acepta("consulta", "la solución")
print(correr("cobertura.py", "consulta", "trabajo/cobertura.sql")[1])

print("== otras consultas válidas")
agrupada = """
WITH horas AS (
    SELECT fuente, equipo, COUNT(DISTINCT strftime('%Y-%m-%d %H', hora)) AS n
    FROM eventos
    WHERE accion = 'señal' AND hora >= (SELECT desde FROM periodo) AND hora < (SELECT hasta FROM periodo)
    GROUP BY fuente, equipo
),
buenas AS (
    SELECT r.hipotesis, r.regla, t.equipo
    FROM reglas AS r JOIN pruebas AS t USING (regla, version)
    WHERE t.esperado = 'avisa' AND t.salio = 'avisa'
)
SELECT a.hipotesis, a.equipo,
    CASE WHEN COALESCE(MAX(n), 0) < 24 THEN 'Sin dato' WHEN COUNT(r.regla) = 0 THEN 'con dato, sin regla'
         WHEN COUNT(b.regla) = 0 THEN 'con regla, sin probar' ELSE 'PROBADA' END, MAX(n)
FROM alcance AS a
JOIN hipotesis AS h USING (hipotesis)
LEFT JOIN horas ON horas.fuente = h.fuente AND horas.equipo = a.equipo
LEFT JOIN reglas AS r ON r.hipotesis = a.hipotesis
LEFT JOIN buenas AS b ON b.regla = r.regla AND b.equipo = a.equipo
GROUP BY a.hipotesis, a.equipo
"""
con(agrupada)
acepta("consulta", "la que une y agrupa, con otra escritura de los estados y una columna más")
con(cambiar(buena, ("'sin dato'", "'no data'"), ("'con dato y sin regla'", "'data but no rule'"),
            ("'con regla sin probar'", "'untested rule'"), ("'probada'", "'tested'")))
acepta("consulta", "los estados en inglés")
con(cambiar(buena, ("e.hora >= p.desde AND e.hora < p.hasta", "date(e.hora) = date(p.desde)")))
acepta("consulta", "el período comparado por día")
con(cambiar(buena, ("e.accion = 'señal' AND ", "e.accion = 'señal' AND e.repite IS NULL AND "),
            ("COUNT(DISTINCT substr(e.hora, 1, 13))", "COUNT(*)")))
acepta("consulta", "contar filas después de sacar las repetidas")

print("== consultas con un error")
MAL = "todavía no"
errores = [
    ("cuenta filas y no horas", [("COUNT(DISTINCT substr(e.hora, 1, 13))", "COUNT(*)")], ["H01 en movil-2"]),
    ("incluye los dos extremos", [("e.hora >= p.desde AND e.hora < p.hasta", "e.hora BETWEEN p.desde AND p.hasta")],
     ["H01 en catalogo"]),
    ("incluye los dos extremos y pide 24 o más",
     [("e.hora >= p.desde AND e.hora < p.hasta", "e.hora BETWEEN p.desde AND p.hasta"), ("= 24", ">= 24")], ["H01 en movil-2"]),
    ("no mira la versión", [(" AND t.version = r.version", "")], ["H01 en puesto-2"]),
    ("pide esperado = salio", [("t.esperado = 'avisa' AND t.salio = 'avisa'", "t.esperado = t.salio")], ["H01 en puesto-3"]),
    ("mira solo salio", [("t.esperado = 'avisa' AND ", "")], ["H02 en puesto-3"]),
    ("no mira qué salió", [(" AND t.salio = 'avisa'", "")], ["H08 en puesto-2"]),
    ("no mira el equipo de la prueba", [(" AND t.equipo = a.equipo", "")], ["H01 en movil-1"]),
    ("no mira la fuente", [("d.fuente = h.fuente AND ", "")], ["H04 en movil-1"]),
    ("escribe el día", [("e.hora >= p.desde AND e.hora < p.hasta", "e.hora LIKE '2026-12-09%'")], ["otra.db", "periodo"]),
]
for caso, pares, textos in errores:
    con(cambiar(buena, *pares))
    rechaza("consulta", caso, MAL, *textos)
partes = re.search(r"CASE\n(.*?)(\n +WHEN NOT EXISTS \(SELECT 1\n.*?'con regla sin probar')", buena, re.S)
con(cambiar(buena, (partes.group(0), "CASE" + cambiar(partes.group(2), ("NOT EXISTS", "EXISTS"),
    ("'con regla sin probar'", "'probada'")) + "\n" + partes.group(1)), ("ELSE 'probada'", "ELSE 'con regla sin probar'")))
rechaza("consulta", "pregunta por la prueba antes que por el dato", "H01 en movil-2", "H08 en puesto-3")
con("SELECT a.hipotesis, a.equipo, CASE WHEN r.regla IS NULL THEN 'con dato y sin regla' ELSE 'probada' END"
    " FROM alcance AS a LEFT JOIN reglas AS r ON r.hipotesis = a.hipotesis")
rechaza("consulta", "la que cuenta reglas", "H06 en catalogo: sale 2 veces", "H01 en movil-3")
con(buena)
filas = [[c.strip() for c in f.split("|")] for f in correr("cobertura.py", "consulta", "trabajo/cobertura.sql")[1].splitlines()[2:-1]]
con("SELECT * FROM (VALUES " + ", ".join(f"('{h}', '{e}', '{s}')" for h, e, s in filas) + ")")
rechaza("consulta", "los estados cargados a mano", "al quitar los registros de archivos")
assert "No cambió ninguna fila" in correr("cobertura.py", "quitar", "archivos")[1]
con("SELECT hipotesis, equipo FROM alcance")
rechaza("consulta", "dos columnas", "tres columnas", codigo=2)
con("DELETE FROM alcance")
rechaza("consulta", "una orden que borra", "no pudo correr", codigo=2)
con(buena)
for _ in range(20):
    acepta("consulta", "la solución con otros datos al azar")

print("== la tabla a mano")
a_mano = trabajo / "a-mano.csv"
rechaza("mano", "sin completar", "faltan 15", codigo=2)
bien = "hipotesis,equipo,estado\n" + "".join(",".join(f) + "\n" for f in filas if f[0] in ("H01", "H06", "H08"))
publicadas = re.findall(r"^\| (H\d\d) \| `([\w-]+)` \| ([\w ]+) \|", solucion, re.M)
assert sorted(publicadas) == sorted(tuple(f) for f in filas if f[0] in ("H01", "H06", "H08")), "la solución a mano"
a_mano.write_text(bien, encoding="utf-8")
acepta("mano", "las quince filas")
a_mano.write_text("\ufeff" + bien.replace(",", ";").upper(), encoding="utf-8")
acepta("mano", "punto y coma, mayúsculas y la marca que agregan algunas planillas")
a_mano.write_text(cambiar(bien, ("H01,movil-2,sin dato", "H01,movil-2,probada")), encoding="utf-8")
rechaza("mano", "movil-2 probada", "H01 en movil-2: revisá «probada»")
a_mano.write_text(cambiar(bien, ("H06,respaldo,sin dato\n", "")), encoding="utf-8")
rechaza("mano", "una fila de menos", "H06 en respaldo: falta")
a_mano.write_text(bien, encoding="utf-8")

print("== la decisión")
horas = {"T1": 3, "T2": 4, "T3": 5, "T4": 5, "T5": 7, "T6": 4, "T7": 6}
decision = trabajo / "decision.csv"


def decidir(cerrar, motivo='"una razón, con coma"', fecha="2027-02-15", a_cerrar="cerrar", aceptar="aceptar"):
    decision.write_text("trabajo,decision,motivo,revisar\n" + "".join(
        f"{t},{a_cerrar if t in cerrar else aceptar},{motivo},{'' if t in cerrar else fecha}\n" for t in horas), encoding="utf-8")


rechaza("decision", "sin completar", "T1: falta el motivo")
entran = 0
for x in horas:
    for y in horas:
        if x < y:
            decidir((x, y))
            if horas[x] + horas[y] <= 10:
                entran += 1
                acepta("decision", f"{x} y {y}")
            else:
                rechaza("decision", f"{x} y {y}", "y hay 10")
print(f"{entran} parejas entran en diez horas.")
decidir(("T1", "T6"), a_cerrar="close", aceptar="accept")
acepta("decision", "las decisiones en inglés")
decision.write_text(decision.read_text(encoding="utf-8").replace("una razón", "una razón más"), encoding="cp1252")
acepta("decision", "el archivo guardado por una planilla con otra codificación")
decidir(("T1",))
rechaza("decision", "un solo trabajo", "van dos")
decidir(("T1", "T6"), motivo="")
rechaza("decision", "sin motivos", "falta el motivo")
for fecha in ("", "2026-12-01", "2027-02-30", "febrero"):
    decidir(("T1", "T6"), fecha=fecha)
    rechaza("decision", f"la fecha «{fecha}»", "T2: falta la fecha")
decidir(("T1", "T6"), motivo="una razón, sin comillas")
rechaza("decision", "una coma sin comillas", "comillas dobles", codigo=2)
decidir(("T3", "T4"))
assert correr("revisar.py")[0] == 0

print("== lo que publica la clase es lo que sale")
salidas = {
    "lectura-3": [("consulta", "ejemplo.sql")],
    "practica": [("consulta", "senales.sql"), ("ensayar",), ("simular", "T1", "T6")],
    "solucion-practica": [("quitar", "archivos"), ("simular", "T3", "T4")],
}
for lengua in ("", ".en"):
    for nombre, pedidos in salidas.items():
        texto = (clase / f"{nombre}{lengua}.md").read_text(encoding="utf-8")
        for pedido in pedidos:
            codigo, salida = correr("cobertura.py", *pedido)
            assert codigo == 0 and salida in texto, (nombre + lengua, pedido, salida)
    texto = (clase / f"solucion-practica{lengua}.md").read_text(encoding="utf-8")
    assert buena in texto, "la consulta" + lengua
    assert correr("cobertura.py", "resumen")[1].split("\n\n")[0] in texto, "el resumen" + lengua
    ejemplo = (Path("ejemplo.sql")).read_text(encoding="utf-8").split("\n", 1)[1].strip()
    assert ejemplo in (clase / f"lectura-3{lengua}.md").read_text(encoding="utf-8"), "la consulta de la lectura" + lengua
siete = correr("cobertura.py", "simular", "t7")[1]
assert "probada: 12 -> 12" in siete and "se veía en 0 de 9 equipos y ahora en 4" in siete
assert "No cambió ninguna fila" in correr("cobertura.py", "quitar", "movil-3")[1]
print(correr("cobertura.py", "resumen")[1])
print("Las salidas coinciden, en los dos idiomas.")
PY
echo 'Todo bien.'
