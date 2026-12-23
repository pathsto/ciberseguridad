#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta en una carpeta temporal.
# Tiene las respuestas: no lo abras antes de terminar.
set -euo pipefail
lab=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }

cp -R "$lab"/*.sh "$lab"/*.py "$lab"/*.sql "$lab"/datos "$tmp"/
cd "$tmp"
command -v sqlite3 >/dev/null || falla 'no está la consola sqlite3'
python3 --version
echo "consola de SQLite: $(sqlite3 --version)"

# sql BASE INSTRUCCION...: las corre en una consola y muestra las filas separadas con «|».
sql() { local base=$1; shift; printf '%s\n' '.mode list' '.headers off' '.nullvalue NULL' "$@" | sqlite3 -batch -bail "$base"; }
# da ESPERADO REAL NOMBRE
da() { [[ "$2" == "$1" ]] || falla "$3. Esperaba:"$'\n'"$1"$'\n'"y dio:"$'\n'"$2"; echo "bien  $3"; }
ids() { cut -d'|' -f1 | paste -sd, -; }
comparadas() { sql "$1" '.read comparar.sql' > comparadas.txt; echo "$(grep -c '^despues' comparadas.txt || true) $(grep -c '^antes' comparadas.txt || true)"; }

echo '1. Preparar y rechazar'
if bash check.sh >/dev/null 2>&1; then falla 'check.sh aceptó una carpeta que no existe'; fi
bash preparar.sh
if bash preparar.sh 2>/dev/null; then falla 'preparar.sh pisó una carpeta empezada'; fi
if bash check.sh >/dev/null 2>&1; then falla 'check.sh aceptó la práctica sin hacer'; fi
if sql trabajo/original.db "DELETE FROM titeres;" 2>/dev/null; then falla 'la original se pudo cambiar'; fi
if sql trabajo/copia.db "ATTACH 'trabajo/original.db' AS o;" 'DELETE FROM o.titeres;' 2>/dev/null; then falla 'la original se pudo cambiar desde la copia'; fi
if python3 -I titeres.py copiar trabajo/original.db trabajo/copia.db 2>/dev/null; then falla 'copiar pisó una base'; fi

echo '2. Las lecturas'
copia() { rm -f "$2"; python3 -I titeres.py copiar "$1" "$2" >/dev/null; }
copia trabajo/ejemplo.db l.db
da '4|balde|Luna|2|2' "$(sql l.db "UPDATE utileria SET caja = 2 WHERE objeto = 'balde' AND obra = 'Luna' RETURNING *;")" 'UPDATE devuelve la fila nueva'
da '7|soga|Circo|4|NULL' "$(sql l.db "INSERT INTO utileria (objeto, obra, caja) VALUES ('soga', 'Circo', 4) RETURNING *;")" 'INSERT devuelve el id y el NULL'
da '5|aro|Circo|3|4' "$(sql l.db "DELETE FROM utileria WHERE obra = 'Circo' AND objeto = 'aro' RETURNING *;")" 'DELETE devuelve la fila que sacó'
da '' "$(sql l.db "UPDATE utileria SET caja = 9 WHERE objeto = 'trompeta' RETURNING *;")" 'una condición que nadie cumple no es un error'
copia trabajo/ejemplo.db l.db
da '3,4' "$(sql l.db "UPDATE utileria SET caja = 2 WHERE obra = 'Luna' RETURNING *;" | ids)" 'se tocan dos filas'
da '4|balde|Luna|3|2' "$(sql l.db "ATTACH 'trabajo/ejemplo.db' AS original;" 'SELECT * FROM original.utileria EXCEPT SELECT * FROM main.utileria;')" 'y cambia una'
da '5|aro|Circo|5|4' "$(sql l.db 'UPDATE utileria SET caja = 5 WHERE caja = 3 RETURNING *;' 'SELECT * FROM utileria WHERE caja = 3;')" 'repetir el SELECT después da vacío'
copia trabajo/ejemplo.db l.db
da '1,2,3,4,5,6' "$(sql l.db 'UPDATE utileria SET caja = 6 RETURNING *;' | ids)" 'sin WHERE se tocan todas'

copia trabajo/ejemplo.db l.db
printf '%s\n' 'UPDATE utileria SET caja = 6' '#;' | sqlite3 l.db 2>/dev/null || true
da '1,2,2,3,3,4' "$(sql l.db 'SELECT caja FROM utileria ORDER BY id;' | paste -sd, -)" 'con «#;» el cambio a medias no corre'
printf '%s\n' "UPDATE utileria SET caja = 6 WHERE obra = 'Circo" ';' '#;' "'#;" "UPDATE utileria SET cantidad = 9 WHERE id = 1;" | sqlite3 l.db 2>/dev/null || true
da '1|9,2|1,2|1,3|2,3|4,4|1' "$(sql l.db 'SELECT caja, cantidad FROM utileria ORDER BY id;' | paste -sd, -)" 'con una comilla abierta, «'"'"'#;» la descarta y la consola sigue'
printf '%s\n' 'UPDATE utileria SET caja = 6' | sqlite3 l.db
da '6,6,6,6,6,6' "$(sql l.db 'SELECT caja FROM utileria ORDER BY id;' | paste -sd, -)" 'al cerrar la entrada, el cambio a medias corre'

echo '3. Los cinco pedidos'
luna="FROM titeres WHERE obra = 'Luna' AND estado = 'listo'"
faroles="obra = 'Faroles' AND (tecnica = 'guante' OR tecnica = 'varilla')"
circo="obra = 'Circo' AND estado <> 'prestado'"
c=trabajo/copia.db
da '' "$(sql $c "SELECT * FROM titeres WHERE nombre = 'Lechuza' AND obra = 'Faroles';")" 'pedido 1, antes'
da '17' "$(sql $c "INSERT INTO titeres (nombre, obra, tecnica, caja, estado) VALUES ('Lechuza', 'Faroles', 'varilla', 3, 'a reparar') RETURNING *;" | ids)" 'pedido 1, RETURNING'
da '1 0' "$(comparadas $c)" 'pedido 1, comparar'
da '5,6,7,10' "$(sql $c "SELECT * $luna;" | ids)" 'pedido 2, antes'
da '5,6,7,10' "$(sql $c "UPDATE titeres SET caja = 7 WHERE obra = 'Luna' AND estado = 'listo' RETURNING *;" | sort -n | ids)" 'pedido 2, RETURNING'
da '4 3' "$(comparadas $c)" 'pedido 2, comparar'
da '1,8' "$(sql $c "SELECT * FROM titeres WHERE nombre = 'Bruno';" | ids)" 'hay dos con el mismo nombre'
da '8' "$(sql $c "UPDATE titeres SET estado = 'listo' WHERE nombre = 'Bruno' AND estado = 'a reparar' RETURNING *;" | ids)" 'pedido 3, RETURNING'
da '5 4' "$(comparadas $c)" 'pedido 3, comparar'
da '1,2,4,5,9,10,14,15,16,17' "$(sql $c "SELECT * FROM titeres WHERE obra = 'Faroles' AND tecnica = 'guante' OR tecnica = 'varilla';" | ids)" 'pedido 4, sin paréntesis'
da '1,2,4,16,17' "$(sql $c "SELECT * FROM titeres WHERE $faroles;" | ids)" 'pedido 4, antes'
da '1,2,4,16,17' "$(sql $c "UPDATE titeres SET caja = 2 WHERE $faroles RETURNING *;" | sort -n | ids)" 'pedido 4, RETURNING'
da '9 8' "$(comparadas $c)" 'pedido 4, comparar'
da '11,14,15' "$(sql $c "SELECT * FROM titeres WHERE $circo;" | ids)" 'pedido 5, antes'
da '11,14,15' "$(sql $c "DELETE FROM titeres WHERE $circo RETURNING *;" | sort -n | ids)" 'pedido 5, RETURNING'
da '9 11' "$(comparadas $c)" 'pedido 5, comparar'
da '14' "$(sql $c 'SELECT * FROM titeres;' | wc -l | tr -d ' ')" '16 filas, más 9, menos 11'
printf '%s\n' '1 0 1 1 0' '2 4 4 4 3' '3 1 1 5 4' '4 5 5 9 8' '5 3 3 9 11' > trabajo/cuentas.txt
bash check.sh pedidos

echo '   El pedido 3 por id, y por nombre solo'
cp $c buena.db
cp trabajo/original.db b.db && chmod u+w b.db
da '8' "$(sql b.db "UPDATE titeres SET estado = 'listo' WHERE id = 8 RETURNING *;" | ids)" 'por id toca una: vale la misma cuenta, 1 1'
python3 -I titeres.py copiar trabajo/original.db n.db >/dev/null
da '1,8' "$(sql n.db "UPDATE titeres SET estado = 'listo' WHERE nombre = 'Bruno' RETURNING *;" | sort -n | ids)" 'por nombre solo toca dos'
da "$(sql b.db 'SELECT * FROM titeres;')" "$(sql n.db 'SELECT * FROM titeres;')" 'y las dos tablas quedan iguales: lo separan las cuentas'
cp trabajo/cuentas.txt bien.txt
sed 's/^3 1 1/3 2 2/' bien.txt > trabajo/cuentas.txt
if bash check.sh pedidos > salida.txt; then falla 'check.sh aceptó las cuentas del cambio por nombre solo'; fi
grep -qF 'pedido 3: returning no es 2' salida.txt || falla 'no señaló el pedido 3'
cp bien.txt trabajo/cuentas.txt

echo '4. Lo que check.sh tiene que rechazar'
cp $c buena.db
# rechaza TEXTO INSTRUCCION: con ese cambio de más, check.sh falla y dice TEXTO.
rechaza() {
    sql $c "$2" >/dev/null
    if bash check.sh pedidos > salida.txt; then falla "check.sh aceptó: $2"; fi
    grep -qF -- "$1" salida.txt || { cat salida.txt; falla "no dijo «$1»"; }
    echo "bien  rechaza: $2"
    cp buena.db $c
}
rechaza 'La fila 9 no quedó' "UPDATE titeres SET caja = 2 WHERE nombre = 'Nube';"
rechaza 'Falta la fila 13' "DELETE FROM titeres WHERE obra = 'Circo' AND estado IS NULL;"
rechaza 'Falta la fila 1:' 'DELETE FROM titeres;'
rechaza 'hay 2' "INSERT INTO titeres (nombre) VALUES ('otra');"
rechaza 'La fila nueva, 17' "UPDATE titeres SET tecnica = 'hilo' WHERE id = 17;"
sed 's/^4 5 5/4 10 10/' trabajo/cuentas.txt > mal.txt && cp trabajo/cuentas.txt bien.txt && cp mal.txt trabajo/cuentas.txt
if bash check.sh pedidos > salida.txt; then falla 'check.sh aceptó una cuenta equivocada'; fi
grep -qF 'pedido 4: select no es 10' salida.txt || falla 'no señaló la cuenta equivocada'
cp bien.txt trabajo/cuentas.txt

echo '5. Sin WHERE, en otra copia'
python3 -I titeres.py copiar trabajo/original.db trabajo/sin-where.db
da '16' "$(sql trabajo/sin-where.db 'UPDATE titeres SET caja = 7 RETURNING *;' | wc -l | tr -d ' ')" 'se tocan las 16'
da '15 15' "$(comparadas trabajo/sin-where.db)" 'y 15 quedan distintas'

echo '6. El museo'
da '4,5,6,7,9,12' "$(sql trabajo/caso-despues.db "ATTACH 'trabajo/caso-antes.db' AS original;" 'SELECT * FROM original.radios EXCEPT SELECT * FROM main.radios;' | sort -n | ids)" 'qué cambió de verdad'
python3 -I titeres.py copiar trabajo/caso-antes.db trabajo/caso-corregido.db
r=trabajo/caso-corregido.db
if bash check.sh caso >/dev/null; then falla 'check.sh aceptó el caso sin corregir'; fi
da '11,12' "$(sql $r "UPDATE radios SET estado = 'no funciona' WHERE sala = 4 RETURNING *;" | sort -n | ids)" 'pedido 1'
da '3,4,7' "$(sql $r "UPDATE radios SET estado = 'funciona' WHERE id = 3 OR id = 4 OR id = 7 RETURNING *;" | sort -n | ids)" 'pedido 2'
da '1,2,3' "$(sql $r 'UPDATE radios SET sala = 99 WHERE sala = 2 RETURNING *;' | sort -n | ids)" 'pedido 3, a un lugar libre'
da '4,5,6,7' "$(sql $r 'UPDATE radios SET sala = 2 WHERE sala = 3 RETURNING *;' | sort -n | ids)" 'pedido 3, la otra sala'
da '1,2,3' "$(sql $r 'UPDATE radios SET sala = 3 WHERE sala = 99 RETURNING *;' | sort -n | ids)" 'pedido 3, desde el lugar libre'
bash check.sh

echo '7. La consola que trae Python'
if python3 -m sqlite3 --version >/dev/null 2>&1; then
    copia trabajo/ejemplo.db p.db
    da "(4, 'balde', 'Luna', 2, 2)" "$(python3 -m sqlite3 p.db "UPDATE utileria SET caja = 2 WHERE objeto = 'balde' AND obra = 'Luna' RETURNING *;")" 'devuelve la fila'
    da '4|balde|Luna|2|2' "$(sql p.db 'SELECT * FROM utileria WHERE id = 4;')" 'y el cambio queda guardado'
else
    echo 'Este Python no la trae: hace falta 3.12 o más nuevo. Este contraste no se hizo.'
fi
echo 'Laboratorio probado.'
