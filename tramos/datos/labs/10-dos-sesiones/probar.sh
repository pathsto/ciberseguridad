#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica en una carpeta temporal.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d "${TMPDIR:-/tmp}/dos-sesiones-prueba.XXXXXXXX")
trap 'bash "$tmp/base.sh" apagar > /dev/null 2>&1 || true; rm -rf "$tmp"' EXIT
cp ./*.sh ./*.sql sesiones.py "$tmp/"
cp -R guardado "$tmp/"
cd "$tmp"

fallar() { echo "FALLÓ: $*" >&2; exit 1; }
decir() { bash base.sh consola Z -At -v ON_ERROR_STOP=1 -c "$1"; }

# aceptar <archivo> <instrucción>
aceptar() {
    printf '%s\n' "$2" > "trabajo/$1"
    python3 sesiones.py comprobar "$1" > salida.txt 2>&1 || { cat salida.txt; fallar "rechazó: $2"; }
    grep -q '^bien' salida.txt || { cat salida.txt; fallar "no dijo bien: $2"; }
}
# rechazar <texto esperado> <archivo> <instrucción>
rechazar() {
    printf '%s\n' "$3" > "trabajo/$2"
    if python3 sesiones.py comprobar "$2" > salida.txt 2>&1; then cat salida.txt; fallar "aceptó: $3"; fi
    grep '^MAL' salida.txt | grep -Fq -- "$1" || { cat salida.txt; fallar "no explicó «$1»: $3"; }
}

echo '== La base propia'
if bash base.sh consola A < /dev/null > /dev/null 2>&1; then fallar 'abrió una consola con la base apagada'; fi
bash base.sh arrancar
bash base.sh arrancar | grep -Fq 'ya estaba encendida' || fallar 'no reconoció la base encendida'
[[ -z $(decir 'SHOW listen_addresses') ]] || fallar 'escucha en la red'
[[ $(decir 'SHOW transaction_isolation') == 'read committed' ]] || fallar 'el nivel por defecto es otro'
decir 'UPDATE equipos SET disponibles = 9 WHERE id = 1' > /dev/null
bash base.sh apagar
bash base.sh arrancar > /dev/null
[[ $(decir 'SELECT disponibles FROM equipos WHERE id = 1') == 9 ]] || fallar 'apagar perdió los datos'
bash base.sh de-nuevo
[[ $(decir 'SELECT disponibles FROM equipos WHERE id = 1') == 1 ]] || fallar 'de-nuevo no volvió al principio'

echo '== Lo que afirma la clase y no está en las transcripciones'
python3 - <<'P'
import os
import subprocess
import time
from sesiones import CIRO, CONDICION, DESCONTAR, ESCRIBIR_CERO, LEER, RESERVAR, Ventana, base, consultar

def igual(obtenido, esperado, que):
    if obtenido != esperado:
        raise SystemExit(f"FALLÓ: {que}: {obtenido!r} en lugar de {esperado!r}")

a, b = Ventana("A"), Ventana("B")
# Sin punto y coma, o con una comilla abierta, la consola pide que sigas; Ctrl+C descarta la orden.
def seguir(ventana, linea, prompt):
    ventana.mandar(linea)
    limite = time.monotonic() + 15
    while not ventana.texto.endswith("\n" + prompt):
        if time.monotonic() > limite:
            raise SystemExit(f"FALLÓ: no salió el prompt {prompt!r}: {ventana.texto!r}")
        ventana.recibir(0.2)
    ventana.texto = ""

a.correr("BEGIN;")
seguir(a, LEER.rstrip(";"), "A*..> ")
igual("(1 row)" in a.correr(";"), True, "el punto y coma que faltaba")
seguir(a, "SELECT 'sin cerrar;", "A*..> ")
seguir(a, ";", "A*..> ")
os.write(a.terminal, b"\x03")
a.leer()
igual(a.estado, "*", "Ctrl+C con una comilla abierta")
igual("(1 row)" in a.correr(LEER), True, "la consola sigue después de Ctrl+C")
a.correr("ROLLBACK;")
# Con Ctrl+C se deja de esperar, y la transacción queda con error hasta el ROLLBACK.
for linea in ("BEGIN;", DESCONTAR):
    a.correr(linea)
b.correr("BEGIN;")
b.mandar(DESCONTAR)
igual(b.quedo_esperando(), True, "la segunda espera")
hecho = subprocess.run(["bash", "base.sh", "de-nuevo"], capture_output=True, text=True)
igual(hecho.returncode, 2, "de-nuevo con una transacción abierta")
igual("Cerrala con ROLLBACK" in hecho.stderr, True, hecho.stderr)
os.write(b.terminal, b"\x03")
salida = b.leer()
print(salida)
igual("canceling statement due to user request" in salida, True, "Ctrl+C")
igual(b.estado, "!", "prompt después del error")
igual("current transaction is aborted" in b.correr(LEER), True, "transacción abortada")
b.correr("ROLLBACK;")
# Otra fila no espera.
b.correr("BEGIN;")
igual(b.correr("UPDATE equipos SET disponibles = disponibles - 1 WHERE id = 2;"), "UPDATE 1", "otra fila")
b.correr("ROLLBACK;")
a.correr("ROLLBACK;")
# Una sola consulta con dos instrucciones: cada SELECT ve lo confirmado hasta que empieza.
b.correr("BEGIN;")
b.correr(LEER)
a.correr(DESCONTAR)
igual("\n           0\n" in b.correr(LEER), True, "el segundo SELECT ve lo confirmado")
b.correr("COMMIT;")
# Con una restricción, restar de más da error; escribir 0 no.
base("de-nuevo")
consultar("ALTER TABLE equipos ADD CHECK (disponibles >= 0)")
for instruccion, frena in ((DESCONTAR, True), (ESCRIBIR_CERO, False)):
    consultar("UPDATE equipos SET disponibles = 1 WHERE id = 1")
    a.correr("BEGIN;")
    a.correr(instruccion)
    b.correr("BEGIN;")
    b.mandar(instruccion)
    igual(b.quedo_esperando(), True, "espera con CHECK")
    a.correr("COMMIT;")
    salida = b.leer()
    print(salida)
    igual("violates check constraint" in salida, frena, "la restricción")
    b.correr("ROLLBACK;")
# Cero filas cambiadas no es un error: si el programa sigue, el préstamo se guarda igual.
base("de-nuevo")
consultar("UPDATE equipos SET disponibles = 0 WHERE id = 1")
a.correr("BEGIN;")
igual(a.correr(CONDICION), "UPDATE 0", "sin equipos")
igual(a.estado, "*", "la transacción sigue abierta")
igual(a.correr(CIRO), "INSERT 0 1", "INSERT después de UPDATE 0")
a.correr("COMMIT;")
igual(consultar("SELECT count(*) FROM prestamos"), ["1"], "se guardó igual")
# FOR UPDATE no se puede usar con count.
salida = a.correr("SELECT count(*) FROM anotados WHERE salida = 1 FOR UPDATE;")
print(salida)
igual("FOR UPDATE is not allowed with aggregate functions" in salida, True, "count y FOR UPDATE")
a.cerrar()
b.cerrar()
P
bash base.sh apagar

echo '== La comprobación'
bash preparar.sh
if bash preparar.sh > /dev/null 2>&1; then fallar 'pisó una carpeta con trabajo'; fi
if bash check.sh > salida.txt; then fallar 'aceptó los archivos sin completar'; fi
[[ $(grep -c '^MAL' salida.txt) == 2 ]] || { cat salida.txt; fallar 'no avisó de los dos archivos'; }
descuento='UPDATE equipos SET disponibles = disponibles - 1'
lectura='SELECT disponibles FROM equipos WHERE id = 1'
aceptar 1-condicion.sql "$descuento WHERE id = 1 AND disponibles > 0;"
aceptar 1-condicion.sql "$descuento WHERE disponibles >= 1 AND id = 1 RETURNING disponibles"
rechazar 'se registraron 2 préstamos' 1-condicion.sql "$descuento WHERE id = 1;"
rechazar 'cambió 3 filas' 1-condicion.sql "$descuento WHERE disponibles > 0;"
rechazar 'quedan tres' 1-condicion.sql "$descuento WHERE id = 1 AND disponibles = 1;"
rechazar 'quedan tres' 1-condicion.sql 'UPDATE equipos SET disponibles = 0 WHERE id = 1 AND disponibles > 0;'
rechazar 'dejá una sola instrucción' 1-condicion.sql "$descuento WHERE id = 1 AND disponibles > 0; COMMIT;"
rechazar 'syntax error' 1-condicion.sql "$descuento WHERE id = 1 IF disponibles > 0;"
aceptar 2-bloqueo.sql "$lectura FOR UPDATE;"
aceptar 2-bloqueo.sql 'SELECT id, nombre, disponibles FROM equipos WHERE id = 1 FOR NO KEY UPDATE'
rechazar 'leyó sin esperar' 2-bloqueo.sql "$lectura;"
rechazar 'leyó sin esperar' 2-bloqueo.sql "$lectura FOR SHARE;"
rechazar 'could not obtain lock' 2-bloqueo.sql "$lectura FOR UPDATE NOWAIT;"
rechazar 'trajo 3 filas' 2-bloqueo.sql 'SELECT disponibles FROM equipos FOR UPDATE;'
rechazar 'falta la columna' 2-bloqueo.sql 'SELECT nombre FROM equipos WHERE id = 1 FOR UPDATE;'
echo "$descuento WHERE id = 1 AND disponibles > 0;" > trabajo/1-condicion.sql
echo "$lectura FOR UPDATE;" > trabajo/2-bloqueo.sql
bash check.sh

echo '== Las transcripciones guardadas'
mkdir nuevas
python3 sesiones.py transcribir nuevas
diff -r guardado nuevas || { echo '---- nuevas'; tail -n +1 nuevas/*; fallar 'las transcripciones no coinciden con las guardadas'; }
if compgen -G '/tmp/dos-sesiones[.-]*' | grep -v prueba; then fallar 'quedaron carpetas sin borrar'; fi
echo 'Pruebas completas.'
