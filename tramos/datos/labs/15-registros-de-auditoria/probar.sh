#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica con un PostgreSQL temporal, sin sudo y sin puertos.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d "${TMPDIR:-/tmp}/auditoria.XXXXXXXX")
terminar() {
    if [[ -d "$tmp/trabajo" ]]; then (cd "$tmp" && bash base.sh apagar) > /dev/null 2>&1 || true; fi
    rm -rf "$tmp"
}
trap terminar EXIT
cp -r ./*.sql ./*.sh revisar.py pasos guardado "$tmp/"
cd "$tmp"

fallar() { echo "FALLÓ: $*" >&2; exit 1; }
tiene() { grep -Fq -- "$2" "$1" || { cat "$1"; fallar "no aparece «$2»"; }; }
entrar() { bash base.sh entrar "$@" 2>&1; }

# Sin base: el registro guardado se resuelve solo con Python.
if python3 revisar.py guardado/ronda > salida.txt; then fallar 'aceptó respuestas vacías'; fi
[[ $(grep -c '^falta' salida.txt) == 5 ]] || fallar 'no pidió las cinco respuestas'

bash preparar.sh
psql --version
[[ $(bash base.sh consulta postgres bonsais 'SHOW listen_addresses') == '' ]] || fallar 'la base escucha en la red'
if bash preparar.sh > /dev/null 2>&1; then fallar 'pisó trabajo/'; fi
if bash check.sh > salida.txt 2>&1; then fallar 'aprobó sin registro'; fi

# variante <base> <texto que sale> <texto que entra>: el registro, con una sola diferencia.
variante() {
    bash base.sh consulta postgres postgres "CREATE DATABASE $1 TEMPLATE bonsais" > /dev/null
    sed "s/$2/$3/" registro.sql > variante.sql
    if cmp -s registro.sql variante.sql; then fallar "la variante $1 no cambia nada"; fi
    bash base.sh entrar duena "$1" < variante.sql > /dev/null
}
{
    echo '=== Lectura 2: sin SECURITY DEFINER'
    variante sin_definer '^SECURITY DEFINER$' ''
    echo 'UPDATE arboles SET riego = 2 WHERE id = 3;
SELECT id, riego FROM arboles WHERE id = 3;' | entrar app sin_definer
    echo '=== Lectura 2: con permiso para agregar'
    echo 'GRANT INSERT ON cambios TO app;' | entrar duena sin_definer
    echo "UPDATE arboles SET riego = 2 WHERE id = 3;
INSERT INTO cambios (rol, operacion, arbol, riego_antes, riego_despues, telefono_cambio)
VALUES ('agente', 'UPDATE', 3, 2, 12, false);" | entrar app sin_definer
    echo 'SELECT id, rol, operacion, arbol, riego_antes, riego_despues FROM cambios ORDER BY id;' | entrar duena sin_definer
    echo '=== Lectura 2: SECURITY DEFINER con current_user'
    variante con_current session_user current_user
    echo 'UPDATE arboles SET riego = 2 WHERE id = 3;' | entrar app con_current
    echo 'SELECT id, rol, operacion, arbol, riego_antes, riego_despues FROM cambios ORDER BY id;' | entrar duena con_current
    echo '=== Sin REVOKE: la función usada en otra tabla'
    variante sin_revoke '^REVOKE ALL.*' ''
    echo "CREATE TEMP TABLE falsa (id integer, nombre text, riego integer, telefono text);
CREATE TRIGGER falso AFTER INSERT ON falsa
FOR EACH ROW EXECUTE FUNCTION anotar_cambio();
INSERT INTO falsa VALUES (1, 'Olmo', 90, NULL);" | entrar app sin_revoke
    echo 'SELECT id, rol, operacion, arbol, riego_antes, riego_despues FROM cambios ORDER BY id;
SELECT id, riego FROM arboles WHERE id = 1;' | entrar duena sin_revoke
} > variantes.txt
cat variantes.txt

# La práctica, en el orden de la clase.
{
    echo '$ bash base.sh registro'
    bash base.sh registro 2>&1
    for paso in 'app 1-app' 'agente 2-agente' 'duena 3-mirar' 'app 4-intentos' 'agente 4-intentos' 'duena 5-duena' 'postgres 6-set-role'; do
        read -r rol archivo <<< "$paso"
        printf '\n$ bash base.sh entrar %s < pasos/%s.sql\n' "$rol" "$archivo"
        entrar "$rol" < "pasos/$archivo.sql"
    done
} > sesiones.txt
echo '----- sesiones.txt'
cat sesiones.txt
echo '----- fin'
# Las salidas guardadas son las de verdad, salvo la hora.
sin_hora() { sed -E 's/[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9:]{8}[+-][0-9:]+/HORA/' "$1"; }
diff <(sin_hora guardado/sesiones.txt) <(sin_hora sesiones.txt) || fallar 'guardado/sesiones.txt no es lo que da la práctica'
diff guardado/variantes.txt variantes.txt || fallar 'guardado/variantes.txt no es lo que dan las variantes'
[[ $(grep -c 'ERROR:' sesiones.txt) == 20 ]] || fallar 'tenían que fallar los veinte intentos'

# Las notas del error plantado que se prueban con una orden.
nota() { bash base.sh consulta postgres bonsais "BEGIN; SET SESSION AUTHORIZATION app; $1; RESET SESSION AUTHORIZATION; $2; ROLLBACK"; }
# La prueba mínima de la nota 3, tal como la da la solución.
[[ $(bash base.sh consulta postgres bonsais "BEGIN;
SET SESSION AUTHORIZATION duena;
CREATE FUNCTION quien() RETURNS text LANGUAGE sql SECURITY DEFINER
AS 'SELECT current_user::text';
SET SESSION AUTHORIZATION app;
SELECT quien() AS adentro, current_user AS afuera;
ROLLBACK;") == 'duena|app' ]] || fallar 'nota 3: tenía que dar duena adentro y app afuera'
ultima='SELECT operacion, arbol, riego_antes, riego_despues, telefono_cambio FROM cambios ORDER BY id DESC LIMIT 1'
[[ $(nota 'UPDATE arboles SET riego = 2 WHERE id = 1' "$ultima") == 'UPDATE|1|2|2|f' ]] || fallar 'nota 8: el mismo riego tenía que quedar anotado'
[[ $(bash base.sh consulta duena bonsais 'SELECT string_agg(id::text, $$ $$ ORDER BY id) FROM cambios') == '1 2 4 5 6' ]] || fallar 'nota 4: tenía que faltar solo el 3'
[[ $(bash base.sh consulta duena bonsais 'BEGIN; DELETE FROM arboles; SELECT count(*) FROM cambios; ROLLBACK') == 9 ]] || fallar 'nota 6: DELETE tenía que anotar los cuatro árboles'

bash check.sh | tee salida.txt
if grep -q '^MAL' salida.txt; then fallar 'rechazó el registro de la clase'; fi

# Apagar y encender no pierde nada.
bash base.sh apagar
if bash base.sh entrar app < pasos/2-agente.sql > salida.txt 2>&1; then fallar 'entró con la base apagada'; fi
tiene salida.txt 'La base está apagada'
bash base.sh encender

# check.sh encuentra cada permiso de más y cada función mal hecha.
debe_ver() {
    if bash check.sh > salida.txt 2>&1; then cat salida.txt; fallar "aprobó: $1"; fi
    tiene salida.txt "$1"
}
duena() { bash base.sh consulta duena bonsais "$1" > /dev/null; }
duena 'GRANT DELETE, SELECT ON cambios TO agente'
debe_ver 'MAL   agente pudo borrar anotaciones'
duena 'REVOKE ALL ON cambios FROM agente'
duena 'GRANT TRUNCATE ON arboles TO app'
debe_ver 'MAL   app pudo vaciar la tabla'
duena 'REVOKE TRUNCATE ON arboles FROM app'
duena 'GRANT EXECUTE ON FUNCTION anotar_cambio() TO PUBLIC'
debe_ver 'MAL   app pudo usar la función en otra tabla'
duena 'REVOKE ALL ON FUNCTION anotar_cambio() FROM PUBLIC'
duena 'ALTER TABLE arboles DISABLE TRIGGER anotar_cambio'
debe_ver 'MAL   anota un alta'
duena 'ALTER TABLE arboles ENABLE TRIGGER anotar_cambio'
bash check.sh > /dev/null || fallar 'no volvió a aprobar'

# Varias rondas al azar, resueltas por otro camino: con consultas.
respuesta() { sed -i "s/^$1=.*/$1=$2/" trabajo/ronda/respuestas.txt; }
for vuelta in 1 2 3 4 5 6; do
    bash base.sh ronda > salida.txt
    R=$(cat trabajo/ronda/reclamo.txt)
    q() { bash base.sh consulta duena ronda "$1"; }
    if bash check.sh > /dev/null; then fallar 'aprobó una ronda sin responder'; fi
    respuesta riego_en_la_copia "$(q "SELECT riego_antes FROM cambios WHERE arbol = $R ORDER BY id LIMIT 1")"
    respuesta anotacion_que_dejo_el_riego_de_hoy "$(q "SELECT max(id) FROM cambios WHERE arbol = $R AND riego_antes <> riego_despues")"
    respuesta rol_de_esa_anotacion "$(q "SELECT rol FROM cambios WHERE arbol = $R AND riego_antes <> riego_despues ORDER BY id DESC LIMIT 1")"
    corte="SELECT * FROM (SELECT id, arbol, riego_antes, lag(riego_despues) OVER (PARTITION BY arbol ORDER BY id) AS previo FROM cambios) AS t WHERE previo <> riego_antes"
    respuesta arbol_que_no_encaja "$(q "SELECT arbol FROM ($corte) AS c")"
    respuesta primera_anotacion_que_no_encaja "$(q "SELECT id FROM ($corte) AS c")"
    bash check.sh > salida.txt || { cat salida.txt trabajo/ronda/*; fallar "rechazó la ronda $vuelta"; }
    # La copia da el mismo riego que el registro; hay un número salteado; la última anotación del reclamo no es la buscada.
    [[ $(grep "^$R," trabajo/ronda/copia.csv | cut -d, -f3) == "$(sed -n 's/^riego_en_la_copia=//p' trabajo/ronda/respuestas.txt)" ]] || fallar 'la copia no coincide'
    [[ $(q 'SELECT max(id) - count(*) FROM cambios') == 1 ]] || fallar 'tenía que faltar un número'
    respuesta anotacion_que_dejo_el_riego_de_hoy "$(q "SELECT max(id) FROM cambios WHERE arbol = $R")"
    if bash check.sh > salida.txt; then fallar 'aceptó la última anotación del árbol'; fi
    tiene salida.txt 'MAL   anotacion_que_dejo_el_riego_de_hoy'
    # La otra punta del salto, la más vieja, tampoco es la que se pide.
    respuesta primera_anotacion_que_no_encaja "$(q "SELECT max(id) FROM cambios WHERE arbol = (SELECT arbol FROM ($corte) AS c) AND id < (SELECT id FROM ($corte) AS c)")"
    if bash check.sh > salida.txt; then fallar 'aceptó la más vieja de las dos que no coinciden'; fi
    tiene salida.txt 'MAL   primera_anotacion_que_no_encaja'
    if ((vuelta < 6)); then rm -r trabajo/ronda; fi
done
echo '----- una ronda'
for f in copia.csv arboles.csv cambios.csv reclamo.txt; do echo "## $f"; cat "trabajo/ronda/$f"; done
echo '----- fin'

# Parte 1 de la práctica: el ejemplo 41.4, tal como está, cuando a la tabla le agregan una columna.
# Cada orden va en su conexión: en una que ya usó la función, PostgreSQL puede seguir con el plan viejo.
emp() { bash base.sh consulta postgres postgres "$1" 2>&1; }
emp "CREATE TABLE emp (empname text NOT NULL, salary integer);
    CREATE TABLE emp_audit (operation char(1) NOT NULL, stamp timestamp NOT NULL, userid text NOT NULL, empname text NOT NULL, salary integer);
    CREATE FUNCTION process_emp_audit() RETURNS trigger AS \$\$ BEGIN
        INSERT INTO emp_audit SELECT 'U', now(), current_user, NEW.*; RETURN NULL; END; \$\$ LANGUAGE plpgsql;
    INSERT INTO emp VALUES ('Prueba', 5000);
    CREATE TRIGGER emp_audit AFTER UPDATE ON emp FOR EACH ROW EXECUTE FUNCTION process_emp_audit()"
emp 'UPDATE emp SET salary = 6000'
[[ $(emp 'SELECT operation, salary FROM emp_audit') == 'U|6000' ]] || fallar 'el ejemplo 41.4 tenía que guardar solo el valor nuevo'
emp 'ALTER TABLE emp ADD COLUMN documento text'
if emp 'UPDATE emp SET salary = 7000' > salida.txt; then emp 'SELECT * FROM emp_audit'; fallar 'el ejemplo 41.4 aceptó una columna más'; fi
tiene salida.txt 'INSERT has more expressions than target columns'

# La ronda guardada, con la solución de la clase.
cat > guardado/ronda/respuestas.txt <<'R'
riego_en_la_copia=3
anotacion_que_dejo_el_riego_de_hoy=8
rol_de_esa_anotacion=agente
arbol_que_no_encaja=7
primera_anotacion_que_no_encaja=15
R
python3 revisar.py guardado/ronda || fallar 'la ronda guardada no da lo que dice la solución'

echo 'Pruebas completas.'
