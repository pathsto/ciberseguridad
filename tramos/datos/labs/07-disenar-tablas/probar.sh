#!/usr/bin/env bash
# Resuelve el laboratorio de punta a punta en una carpeta temporal y prueba que
# el verificador rechace los diseños equivocados. Usa la consola sqlite3 y Python.
set -euo pipefail
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp "$lab"/*.sql "$lab"/*.py "$lab"/*.sh "$tmp"
cd "$tmp"

falla() { echo "FALLA: $*" >&2; exit 1; }
base() { rm -f "$1"; sqlite3 -bail "$1" ".read $2"; }
igual() { [[ "$1" == "$2" ]] || falla "esperaba «$2» y salió «$1»"; }

echo "== versiones: consola $(sqlite3 --version | cut -d' ' -f1), módulo $(python3 -I -c 'import sqlite3; print(sqlite3.sqlite_version)')"
bash preparar.sh
if bash preparar.sh 2> /dev/null; then falla 'pisó trabajo/'; fi
if bash check.sh > /dev/null 2>&1; then falla 'aceptó el archivo sin completar'; fi

echo '== tres problemas de la planilla ancha'
base prueba.db club.sql
igual "$(sqlite3 prueba.db "SELECT count(*), count(DISTINCT recorrida || socio) FROM planilla;")" '12|8'
sqlite3 prueba.db "UPDATE planilla SET contacto = 'Bruno' WHERE recorrida = 'R3';"
igual "$(sqlite3 prueba.db "SELECT DISTINCT contacto FROM planilla WHERE sitio = 'Loma' ORDER BY 1;")" $'Bruno\nIrma'
if sqlite3 prueba.db "INSERT INTO planilla (sitio, contacto) VALUES ('Molino', 'Tito');" 2> aviso; then
    falla 'cargó un sitio sin recorrida'
fi
grep -qF 'NOT NULL constraint failed: planilla.recorrida' aviso || falla "otro error: $(cat aviso)"
sqlite3 prueba.db "DELETE FROM planilla WHERE recorrida = 'R4';"
igual "$(sqlite3 prueba.db "SELECT count(*) FROM planilla WHERE sitio = 'Cantera';")" 0

echo '== el club, partido'
cat >> trabajo/partir-club.sql <<'S'
CREATE TABLE sitios (sitio TEXT NOT NULL PRIMARY KEY, contacto TEXT NOT NULL);
INSERT INTO sitios SELECT DISTINCT sitio, contacto FROM planilla;
CREATE TABLE recorridas (recorrida TEXT NOT NULL PRIMARY KEY, fecha TEXT NOT NULL, sitio TEXT NOT NULL);
INSERT INTO recorridas SELECT DISTINCT recorrida, fecha, sitio FROM planilla;
CREATE TABLE tareas (recorrida TEXT NOT NULL, socio INTEGER NOT NULL, tarea TEXT NOT NULL, PRIMARY KEY (recorrida, socio));
INSERT INTO tareas SELECT DISTINCT recorrida, socio, tarea FROM planilla;
CREATE TABLE traen (recorrida TEXT NOT NULL, socio INTEGER NOT NULL, trae TEXT NOT NULL, PRIMARY KEY (recorrida, socio, trae));
INSERT INTO traen SELECT DISTINCT recorrida, socio, trae FROM planilla;
CREATE VIEW unida AS
SELECT traen.recorrida, recorridas.fecha, recorridas.sitio, sitios.contacto, traen.socio,
       socios.nombre, socios.telefono, tareas.tarea, traen.trae
FROM traen
JOIN tareas ON tareas.recorrida = traen.recorrida AND tareas.socio = traen.socio
JOIN recorridas ON recorridas.recorrida = traen.recorrida
JOIN sitios ON sitios.sitio = recorridas.sitio
JOIN socios ON socios.socio = traen.socio;
S
cp trabajo/partir-club.sql club-bien.sql
bash check.sh > salida || falla "no aceptó el diseño de referencia: $(cat salida)"
base club.db club.sql
sqlite3 -bail club.db '.read trabajo/partir-club.sql'
igual "$(sqlite3 club.db 'SELECT (SELECT count(*) FROM planilla), (SELECT count(*) FROM unida);')" '12|12'
sqlite3 -bail club.db '.read comparar-club.sql' > comparacion
if grep -q '555-' comparacion; then falla "hay diferencias: $(cat comparacion)"; fi
sqlite3 club.db "UPDATE sitios SET contacto = 'Bruno' WHERE sitio = 'Loma'; INSERT INTO sitios VALUES ('Molino', 'Tito');"
igual "$(sqlite3 club.db "SELECT DISTINCT contacto FROM unida WHERE sitio = 'Loma';")" Bruno
for t in recorridas tareas traen; do sqlite3 club.db "DELETE FROM $t WHERE recorrida = 'R4';"; done
igual "$(sqlite3 club.db "SELECT contacto FROM sitios WHERE sitio = 'Cantera';")" Delia

echo '== las ventas, partidas'
cat >> trabajo/partir-ventas.sql <<'S'
CREATE TABLE socios (socio INTEGER PRIMARY KEY, nombre TEXT NOT NULL);
INSERT INTO socios SELECT DISTINCT socio, nombre FROM planilla WHERE socio IS NOT NULL;
CREATE TABLE articulos (articulo TEXT NOT NULL PRIMARY KEY, detalle TEXT NOT NULL);
INSERT INTO articulos SELECT DISTINCT articulo, detalle FROM planilla;
CREATE TABLE ventas (venta TEXT NOT NULL PRIMARY KEY, fecha TEXT NOT NULL, socio INTEGER);
INSERT INTO ventas SELECT DISTINCT venta, fecha, socio FROM planilla;
CREATE TABLE renglones (venta TEXT NOT NULL, articulo TEXT NOT NULL, precio INTEGER NOT NULL,
  cantidad INTEGER NOT NULL, PRIMARY KEY (venta, articulo));
INSERT INTO renglones SELECT DISTINCT venta, articulo, precio, cantidad FROM planilla;
CREATE VIEW unida AS
SELECT renglones.venta, ventas.fecha, ventas.socio, socios.nombre, renglones.articulo,
       articulos.detalle, renglones.precio, renglones.cantidad
FROM renglones
JOIN ventas ON ventas.venta = renglones.venta
JOIN articulos ON articulos.articulo = renglones.articulo
LEFT JOIN socios ON socios.socio = ventas.socio;
S
cp trabajo/partir-ventas.sql ventas-bien.sql
bash check.sh ventas > salida || falla "no aceptó las ventas de referencia: $(cat salida)"
base ventas.db ventas.sql
sqlite3 -bail ventas.db '.read trabajo/partir-ventas.sql'
sqlite3 -bail ventas.db '.read comparar-ventas.sql' > comparacion
if grep -q '2027-' comparacion; then falla "hay diferencias: $(cat comparacion)"; fi

echo '== diseños equivocados'
# rechaza <caso> <texto que tiene que aparecer> <expresión de sed sobre el diseño bueno>
rechaza() {
    sed -E "$3" "$1-bien.sql" > "trabajo/partir-$1.sql"
    if cmp -s "$1-bien.sql" "trabajo/partir-$1.sql"; then falla "la prueba no cambió nada: $3"; fi
    if bash check.sh "$1" > salida 2>&1; then falla "aceptó: $3"; fi
    grep -qF -- "$2" salida || falla "faltó «$2» en: $(cat salida)"
}
rechaza club 'la vista unida lee la planilla' 's/^FROM traen$/FROM traen JOIN planilla USING (recorrida)/'
rechaza club 'al unir, 26. Faltan 0 y sobran 14.' 's/ AND tareas.socio = traen.socio//'
# Unir solo por socio repite filas que ya estaban: EXCEPT no muestra nada y la cuenta sí.
rechaza club 'al unir, 24. Faltan 0 y sobran 12.' 's/tareas.recorrida = traen.recorrida AND //'
base repetida.db club.sql
sqlite3 -bail repetida.db '.read trabajo/partir-club.sql'
sqlite3 -bail repetida.db '.read comparar-club.sql' > comparacion
if grep -q '555-' comparacion; then falla "EXCEPT no tenía que mostrar filas: $(cat comparacion)"; fi
grep -qE '12 +24' comparacion || falla "la cuenta tenía que dar 12 y 24: $(cat comparacion)"
rechaza club 'la clave de socios tiene columnas de más' 's/socio    INTEGER PRIMARY KEY/socio INTEGER/; s/^  telefono TEXT NOT NULL$/  telefono TEXT NOT NULL, PRIMARY KEY (socio, nombre)/'
rechaza club 'sitios no tiene PRIMARY KEY' 's/sitio TEXT NOT NULL PRIMARY KEY/sitio TEXT/'
# La misma unión floja, con la recorrida tomada de tareas: aparecen filas falsas.
# Son 12 si cambia solo la columna y 4 si recorridas también se une por tareas.
floja='s/tareas.recorrida = traen.recorrida AND //; s/^SELECT traen.recorrida/SELECT tareas.recorrida/'
for caso in "12|$floja" "4|$floja; s/recorridas.recorrida = traen.recorrida/recorridas.recorrida = tareas.recorrida/"; do
    sed "${caso#*|}" club-bien.sql > trabajo/partir-club.sql
    base falsas.db club.sql
    sqlite3 -bail falsas.db '.read trabajo/partir-club.sql'
    igual "$(sqlite3 falsas.db 'SELECT count(*) FROM unida;')" 24
    igual "$(sqlite3 falsas.db 'SELECT count(*) FROM (SELECT * FROM unida EXCEPT SELECT * FROM planilla);')" "${caso%%|*}"
    igual "$(sqlite3 falsas.db "SELECT count(*) > 0 FROM unida WHERE recorrida = 'R2' AND socio = 12 AND trae = 'trípode';")" 1
done
# Con otro tipo de columna, la misma fila falta y sobra.
rechaza club 'Faltan 12 y sobran 12' '/^CREATE TABLE traen/s/socio INTEGER/socio TEXT/'
rechaza ventas 'Faltan 8 y sobran 8' 's/precio INTEGER/precio TEXT/'
rechaza ventas 'Faltan 3 y sobran 0' 's/^LEFT JOIN/JOIN/'
rechaza ventas 'socios tiene una fila que la planilla no dice' 's/, nombre TEXT NOT NULL/, nombre TEXT/; s/ WHERE socio IS NOT NULL//'
rechaza ventas 'no comandos con punto' '1s/^/.headers on\n/'

# La tarea guardada por socio: hoy sale igual, con otra planilla no.
sed -e 's/telefono TEXT NOT NULL$/telefono TEXT NOT NULL, tarea TEXT NOT NULL/' \
    -e 's/^SELECT DISTINCT socio, nombre, telefono FROM/SELECT DISTINCT socio, nombre, telefono, tarea FROM/' \
    -e '/tareas (recorrida/d; /INTO tareas/d; /^JOIN tareas/d; s/tareas\.tarea/socios.tarea/' club-bien.sql > trabajo/partir-club.sql
if bash check.sh > salida; then falla 'aceptó la tarea guardada por socio'; fi
grep -qF 'Faltan 0 y sobran 0.' salida || falla "con la planilla de hoy tenía que salir igual: $(cat salida)"
grep -qF 'UNIQUE constraint failed: socios.socio' salida || falla "salida: $(cat salida)"

# El contacto dentro de recorridas: salen las filas, pero el dato queda repetido.
sed -e '/sitios (sitio/d; /INTO sitios/d; /^JOIN sitios/d; s/sitios\.contacto/recorridas.contacto/' \
    -e 's/fecha TEXT NOT NULL, sitio TEXT NOT NULL/&, contacto TEXT NOT NULL/' \
    -e 's/recorrida, fecha, sitio FROM/recorrida, fecha, sitio, contacto FROM/' club-bien.sql > trabajo/partir-club.sql
if bash check.sh > salida; then falla 'aceptó el contacto en recorridas'; fi
grep -qF 'en recorridas se repite contacto: depende solo de sitio' salida || falla "salida: $(cat salida)"

# El precio guardado por artículo.
sed -e 's/detalle TEXT NOT NULL/&, precio INTEGER NOT NULL/; s/articulo, detalle FROM/articulo, detalle, precio FROM/' \
    -e 's/articulo TEXT NOT NULL, precio INTEGER NOT NULL,/articulo TEXT NOT NULL,/; s/articulo, precio, cantidad FROM/articulo, cantidad FROM/' \
    -e 's/renglones\.precio/articulos.precio/' ventas-bien.sql > trabajo/partir-ventas.sql
if bash check.sh ventas > salida; then falla 'aceptó el precio por artículo'; fi
grep -qF 'Faltan 0 y sobran 0.' salida || falla "con la planilla de hoy tenía que salir igual: $(cat salida)"
grep -qF 'UNIQUE constraint failed: articulos.articulo' salida || falla "salida: $(cat salida)"
grep -qF 'en articulos, según las reglas, articulo no alcanza para decir precio' salida || falla "salida: $(cat salida)"
echo 'Todo bien.'
