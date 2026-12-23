# Se usa con «source», parado en una copia del laboratorio y con el servidor andando.
# Quien lo llama define super(), que corre psql como superusuario por el socket.
# Hace la práctica de punta a punta, prueba lo que afirma la clase y prueba el verificador.

fallar() { echo "FALLÓ: $*" >&2; exit 1; }

# pedir <código esperado> <rol> <instrucción>
pedir() {
    bash intentar.sh "$2" "$3" > salida.txt || { cat salida.txt; fallar "no entró: $2"; }
    grep -Fxq "código: $1" salida.txt || { cat salida.txt; fallar "se esperaba $1: $2, $3"; }
}

# mostrar <archivo> <rol> <instrucción>: guarda el comando y su salida.
mostrar() {
    { echo "\$ bash intentar.sh $2 \"$3\""; bash intentar.sh "$2" "$3"; echo; } >> "$1"
}

aplicar() {
    psql -X -w -q -1 -v ON_ERROR_STOP=1 -U propietario -f trabajo/permisos.sql
}

# con_permisos <texto SQL>: la plantilla con ese texto agregado, ya corrida.
con_permisos() {
    { cat plantilla.sql; printf '%s\n' "$1"; } > trabajo/permisos.sql
    aplicar
}

# aceptar <SQL> / rechazar <cantidad de MAL> <texto> <SQL>
aceptar() {
    con_permisos "$1"
    bash check.sh > salida.txt 2>&1 || { cat salida.txt; fallar "rechazó: $1"; }
}
rechazar() {
    con_permisos "$3"
    if bash check.sh > salida.txt 2>&1; then cat salida.txt; fallar "aceptó: $3"; fi
    grep '^MAL' salida.txt | grep -Fq -- "$2" || { cat salida.txt; fallar "no explicó «$2»: $3"; }
    [[ $(grep -c '^MAL' salida.txt) == "$1" ]] || { cat salida.txt; fallar "se esperaban $1 avisos: $3"; }
}

recorrido() {
    local solucion linea rol
    solucion=$(cat mantenimiento/solucion.sql)
    mkdir obtenidas

    bash preparar.sh
    if bash preparar.sh 2> /dev/null; then fallar 'pisó trabajo/'; fi
    [[ $(stat -c %a trabajo/claves) == 600 ]] || fallar 'claves se puede leer desde otra cuenta'
    cp trabajo/permisos.sql plantilla.sql

    super -v ON_ERROR_STOP=1 -d postgres < trabajo/roles.sql

    echo '== Sin -h, la conexión va por el socket y se autentica con peer'
    if psql -X -w -U agente -d mapoteca -c 'SELECT 1' > peer.txt 2>&1; then fallar 'peer dejó pasar'; fi
    cat peer.txt
    grep -Fq 'Peer authentication failed for user "agente"' peer.txt || fallar 'falló por otra cosa que peer'

    # shellcheck source=/dev/null
    source trabajo/entorno.sh
    if psql -X -w -U nadie -c 'SELECT 1' > nadie.txt 2>&1; then fallar 'entró un rol que no existe'; fi
    cat nadie.txt

    psql -X -w -q -v ON_ERROR_STOP=1 -U propietario -f tablas.sql
    if bash check.sh > salida.txt; then fallar 'aceptó la plantilla sin completar'; fi

    echo '== Antes de dar permisos'
    local antes=obtenidas/1-sin-permisos.txt
    mostrar $antes propietario 'SELECT titulo FROM mapas'
    mostrar $antes lectura 'SELECT titulo FROM mapas'
    mostrar $antes lectura 'SELECT titulo FROM mapa'
    for rol in aplicacion agente; do pedir 42501 $rol 'SELECT titulo FROM mapas'; done
    # Con punto y coma al final tiene que verse el mismo código que sin él.
    pedir 42501 lectura 'SELECT titulo FROM mapas;'
    pedir 42501 lectura 'SELECT titulo FROM mapas; '
    pedir 42P01 lectura 'SELECT titulo FROM mapa;'
    pedir 00000 propietario "SELECT 'a;b';"
    grep -Fq 'a;b' salida.txt || { cat salida.txt; fallar 'cambió un punto y coma de adentro de un texto'; }
    echo '== Por qué intentar.sh saca el punto y coma: el código después de otro suelto'
    printf 'BEGIN;\nSELECT titulo FROM mapas;\n;\n\\echo código: :SQLSTATE\nROLLBACK;\n' | psql -X -w -U lectura 2>&1
    super -d mapoteca -c 'SELECT titulo FROM mapas;' > super.txt
    paginas antes

    echo '== Con los permisos de la solución'
    con_permisos "$solucion"
    bash check.sh | tee obtenidas/3-check.txt
    paginas despues

    { echo '$ psql -X -U propietario -c "\dp"'; psql -X -w -U propietario -c '\dp'; } > obtenidas/2-permisos.txt
    local desp=obtenidas/4-con-permisos.txt
    mostrar $desp aplicacion 'DELETE FROM pedidos WHERE id = 2'
    mostrar $desp aplicacion "UPDATE pedidos SET estado = 'aprobado' WHERE id = 2"
    mostrar $desp lectura 'SELECT * FROM socios_sin_telefono'
    mostrar $desp lectura 'SELECT nombre, telefono FROM socios'
    mostrar $desp lectura 'SELECT telefono FROM socios_sin_telefono'
    mostrar $desp agente 'INSERT INTO pedidos (mapa, socio) VALUES (3, 13)'
    mostrar $desp agente "INSERT INTO pedidos (mapa, socio, estado) VALUES (3, 13, 'aprobado')"
    mostrar $desp agente 'INSERT INTO pedidos (mapa, socio) VALUES (3, 99)'
    mostrar $desp agente "UPDATE pedidos SET estado = 'aprobado' WHERE id = 2"
    mostrar $desp agente "UPDATE pedidos SET estado = 'aprobado' WHERE id = 99"
    mostrar $desp aplicacion "UPDATE pedidos SET estado = 'aprobado' WHERE id = 99"
    mostrar $desp lectura 'DROP TABLE mapas'

    echo '== El mismo intento, como superusuario y con SET ROLE'
    {
        echo "\$ sudo -u postgres psql -X -d mapoteca -c \"BEGIN; UPDATE pedidos SET estado = 'aprobado' WHERE id = 2; ROLLBACK;\""
        super -d mapoteca -c "BEGIN; UPDATE pedidos SET estado = 'aprobado' WHERE id = 2; ROLLBACK;"
        echo
        echo '$ sudo -u postgres psql -X -d mapoteca -c "SET ROLE agente; SELECT session_user, current_user;"'
        super -d mapoteca -c 'SET ROLE agente; SELECT session_user, current_user;'
    } > obtenidas/5-superusuario.txt
    super -d mapoteca -c "SET ROLE agente; DELETE FROM pedidos;" > salida.txt 2>&1 || true
    grep -Fq 'permission denied for table pedidos' salida.txt || { cat salida.txt; fallar 'SET ROLE no aplicó los permisos del agente'; }

    echo '== Lo que afirma la clase'
    pedir 42501 lectura 'CREATE TEMPORARY TABLE t (n integer)'
    pedir 42501 propietario 'CREATE ROLE otro'
    # Un UPDATE con WHERE necesita también SELECT.
    con_permisos 'GRANT UPDATE ON pedidos TO agente;'
    pedir 42501 agente "UPDATE pedidos SET estado = 'nuevo' WHERE id = 2"
    pedir 00000 agente "UPDATE pedidos SET estado = 'nuevo'"
    con_permisos 'GRANT SELECT, UPDATE ON pedidos TO agente;'
    pedir 00000 agente "UPDATE pedidos SET estado = 'nuevo' WHERE id = 2"
    # GRANT suma: dar menos después no achica lo que ya estaba.
    con_permisos 'GRANT INSERT ON pedidos TO agente; GRANT INSERT (mapa, socio) ON pedidos TO agente;'
    pedir 00000 agente "INSERT INTO pedidos (mapa, socio, estado) VALUES (1, 11, 'aprobado')"
    con_permisos 'GRANT INSERT ON pedidos TO agente; REVOKE INSERT (estado) ON pedidos FROM agente;'
    pedir 00000 agente "INSERT INTO pedidos (mapa, socio, estado) VALUES (1, 11, 'aprobado')"
    con_permisos 'GRANT INSERT ON pedidos TO agente; REVOKE INSERT ON pedidos FROM agente; GRANT INSERT (mapa, socio) ON pedidos TO agente;'
    pedir 42501 agente "INSERT INTO pedidos (mapa, socio, estado) VALUES (1, 11, 'aprobado')"
    # Sacarle un permiso a un rol no alcanza si lo tiene PUBLIC.
    con_permisos 'GRANT SELECT ON mapas TO PUBLIC, lectura; REVOKE SELECT ON mapas FROM lectura;'
    pedir 00000 lectura 'SELECT * FROM mapas'
    # Por una vista simple se puede escribir en la tabla, si se da el permiso sobre la vista.
    local vista='CREATE VIEW socios_sin_telefono AS SELECT numero, nombre FROM socios;'
    con_permisos "$vista GRANT ALL ON socios_sin_telefono TO lectura;"
    pedir 00000 lectura "UPDATE socios_sin_telefono SET nombre = 'Otra' WHERE numero = 11"
    pedir 00000 lectura 'DELETE FROM socios_sin_telefono WHERE numero = 13'
    pedir 42501 lectura 'SELECT * FROM socios'
    # security_invoker: la vista usa los permisos de quien consulta.
    con_permisos 'CREATE VIEW socios_sin_telefono WITH (security_invoker) AS SELECT numero, nombre FROM socios; GRANT SELECT ON socios_sin_telefono TO lectura;'
    pedir 42501 lectura 'SELECT * FROM socios_sin_telefono'
    # Con permisos por columna, SELECT * falla y las columnas dadas se leen.
    con_permisos 'GRANT SELECT (numero, nombre) ON socios TO lectura;'
    pedir 42501 lectura 'SELECT * FROM socios'
    pedir 00000 lectura 'SELECT numero, nombre FROM socios'
    # El dueño puede sacarse un permiso y volver a dárselo.
    con_permisos 'REVOKE DELETE ON mapas FROM propietario;'
    pedir 42501 propietario 'DELETE FROM mapas WHERE id = 3'
    con_permisos 'GRANT DELETE ON mapas TO propietario;'

    echo '== El verificador acepta otras formas'
    aceptar "$solucion"
    aceptar "${solucion/SELECT, INSERT, UPDATE ON socios, pedidos TO aplicacion/SELECT, INSERT (numero, nombre, telefono), UPDATE (nombre, telefono) ON socios TO aplicacion;
        GRANT SELECT, INSERT (mapa, socio, estado), UPDATE (mapa, socio, estado) ON pedidos TO aplicacion}"
    # El mostrador puede anotar sin el estado, que tiene un valor por defecto, y corregirlo después.
    aceptar "${solucion/SELECT, INSERT, UPDATE ON socios, pedidos TO aplicacion/SELECT, INSERT, UPDATE ON socios TO aplicacion;
        GRANT SELECT, INSERT (mapa, socio), UPDATE (mapa, socio, estado) ON pedidos TO aplicacion}"
    aceptar "${solucion/SELECT numero, nombre FROM socios/SELECT DISTINCT numero, nombre FROM socios ORDER BY nombre}"

    echo '== El verificador rechaza lo que no cumple'
    rechazar 2 'lectura, socios' "$solucion GRANT SELECT ON ALL TABLES IN SCHEMA public TO lectura; GRANT SELECT (nombre) ON socios TO agente;"
    rechazar 1 "VALUES (1, 11, 'aprobado')" "$solucion GRANT INSERT ON pedidos TO agente;"
    cp salida.txt obtenidas/8-permiso-de-mas.txt
    rechazar 1 "UPDATE pedidos SET estado" "$solucion GRANT UPDATE (estado) ON pedidos TO agente;"
    rechazar 2 'aplicacion, pedidos' "$solucion GRANT ALL ON pedidos TO aplicacion;"
    rechazar 1 'aplicacion, pedidos: tendría que andar y le falta permiso' "$solucion REVOKE INSERT ON pedidos FROM aplicacion; GRANT INSERT (mapa) ON pedidos TO aplicacion;"
    rechazar 1 'aplicacion, pedidos: tendría que andar y le falta permiso' "$solucion REVOKE UPDATE ON pedidos FROM aplicacion; GRANT UPDATE (mapa, socio) ON pedidos TO aplicacion;"
    rechazar 4 'agente, socios_sin_telefono' "$solucion GRANT ALL ON socios_sin_telefono TO agente;"
    rechazar 1 'lectura, mapas: tendría que andar y le falta permiso' "$solucion REVOKE SELECT ON mapas FROM lectura;"
    rechazar 1 'muestra teléfonos' "${solucion/numero, nombre FROM/numero, nombre, telefono AS dato FROM}"
    rechazar 1 'PUBLIC tiene permisos sobre: mapas' "$solucion GRANT SELECT ON mapas TO PUBLIC;"
    rechazar 1 'lectura, socios' "$solucion GRANT TRUNCATE ON socios TO lectura;"
    rechazar 2 'le falta permiso (42501): SELECT numero' "${solucion/socios_sin_telefono AS/socios_sin_telefono WITH (security_invoker) AS}"
    rechazar 1 'aplicacion, tablas nuevas' "$solucion GRANT CREATE ON SCHEMA public TO aplicacion;"
    psql -X -w -q -U propietario -c 'REVOKE CREATE ON SCHEMA public FROM aplicacion;'
    con_permisos ''
    if bash check.sh > salida.txt; then fallar 'aceptó una base sin vista ni permisos'; fi
    grep -Fq 'no existe la vista' salida.txt || { cat salida.txt; fallar 'no avisó que falta la vista'; }
    # Una clave equivocada no es un permiso denegado.
    cp trabajo/claves claves.bien
    sed -i 's/:agente:.*/:agente:otra/' trabajo/claves
    linea=0; bash check.sh > salida.txt 2>&1 || linea=$?
    [[ $linea == 2 ]] || { cat salida.txt; fallar 'confundió no poder entrar con un permiso'; }
    cp claves.bien trabajo/claves
    aceptar "$solucion"

    # Los roles de la clase no cambiaron nada: cada intento se deshizo.
    [[ $(psql -X -w -At -U propietario -c 'SELECT count(*), max(id), (SELECT count(*) FROM socios), (SELECT count(*) FROM mapas) FROM pedidos') == '2|2|3|3' ]] || fallar 'quedó un intento sin deshacer'

    echo '== El club de radio de la parte 5'
    super -q -v ON_ERROR_STOP=1 -d postgres -c 'CREATE DATABASE radio;'
    super -q -v ON_ERROR_STOP=1 -d postgres -c 'GRANT CREATE ON DATABASE radio TO PUBLIC;'
    { echo 'GRANT CREATE ON SCHEMA public TO PUBLIC;'; cat mantenimiento/radio.sql; echo 'REVOKE CREATE ON SCHEMA public FROM PUBLIC;'; } |
        super -q -v ON_ERROR_STOP=1 -d radio
    for rol in duenio_radio tablero bot secretaria; do
        super -q -d postgres -c "ALTER ROLE $rol PASSWORD 'prueba';"
        echo "localhost:*:radio:$rol:prueba" >> trabajo/claves
    done
    { echo '$ psql -X -U duenio_radio -d radio -c "\dp"'; psql -X -w -U duenio_radio -d radio -c '\dp'; } > obtenidas/6-radio-permisos.txt
    (
        export PGDATABASE=radio
        radio=obtenidas/7-radio-intentos.txt
        mostrar $radio tablero 'SELECT * FROM operadores_publicos'
        mostrar $radio bot 'UPDATE reservas SET confirmada = true WHERE id = 2'
        mostrar $radio secretaria "DELETE FROM operadores WHERE licencia = 'OP-9'"
        mostrar $radio bot 'SELECT * FROM operador'
        mostrar $radio tablero 'DELETE FROM reservas WHERE id = 1'
        # Lo que la solución dice que hay detrás de cada conclusión.
        pedir 00000 tablero 'SELECT domicilio FROM operadores'
        pedir 00000 bot "INSERT INTO reservas (equipo, operador, confirmada) VALUES (1, 'OP-1', true)"
        pedir 23503 secretaria "DELETE FROM operadores WHERE licencia = 'OP-1'"
        pedir 00000 secretaria 'DELETE FROM reservas WHERE id = 1'
        pedir 42501 bot 'SELECT * FROM operadores'
        pedir 42501 bot 'SELECT * FROM operadores_publicos'
        {
            echo 'SET ROLE duenio_radio;'
            echo 'REVOKE SELECT ON operadores FROM tablero;'
            echo 'REVOKE INSERT ON reservas FROM bot;'
            echo 'GRANT INSERT (equipo, operador) ON reservas TO bot;'
            echo 'REVOKE DELETE ON operadores, reservas FROM secretaria;'
        } | super -q -v ON_ERROR_STOP=1 -d radio
        pedir 42501 tablero 'SELECT domicilio FROM operadores'
        pedir 00000 tablero 'SELECT * FROM operadores_publicos'
        pedir 42501 bot "INSERT INTO reservas (equipo, operador, confirmada) VALUES (1, 'OP-1', true)"
        pedir 00000 bot "INSERT INTO reservas (equipo, operador) VALUES (1, 'OP-1')"
        pedir 42501 secretaria "DELETE FROM operadores WHERE licencia = 'OP-9'"
        pedir 42501 secretaria 'DELETE FROM reservas WHERE id = 1'
    )

    echo '== Borrar todo'
    super -v ON_ERROR_STOP=1 -d postgres < limpiar.sql
    if psql -X -w -U agente -c 'SELECT 1' > /dev/null 2>&1; then fallar 'quedó el rol agente'; fi
    super -v ON_ERROR_STOP=1 -d postgres < trabajo/roles.sql > /dev/null
    super -v ON_ERROR_STOP=1 -d postgres < limpiar.sql > /dev/null

    comparar_salidas
}

# Los archivos de salidas/ son los que ve quien no tiene la máquina virtual. Desde
# PostgreSQL 17 el dueño tiene un permiso más (m, MAINTAIN): se iguala, y con él los espacios y las líneas vacías.
igualar() { sed -E 's/arwdDxtm/arwdDxt/g; s/-+/-/g; s/ +/ /g; s/ $//; /^$/d' "$1"; }
comparar_salidas() {
    local archivo distintos=0
    for archivo in obtenidas/*; do
        echo "---- ${archivo#obtenidas/}"
        cat "$archivo"
        if ! diff <(igualar "salidas/${archivo#obtenidas/}") <(igualar "$archivo"); then
            echo "DISTINTO: ${archivo#obtenidas/}"
            distintos=1
        fi
    done
    [[ $distintos == 0 ]] || fallar 'salidas/ no coincide con lo que da esta versión'
}

# Los bloques de las páginas que empiezan con «$ bash intentar.sh» se corren sin permisos
# dados y con los de la solución: lo publicado tiene que coincidir con una de las dos veces.
paginas() {
    local momento=$1 pagina linea comando='' n=0
    [[ -d ${CLASE:-} ]] || return 0
    mkdir -p bloques
    for pagina in "$CLASE"/*.md; do
        [[ $pagina == *practica* ]] || [[ $pagina == *lectura* ]] || [[ $pagina == *error* ]] || continue
        awk -v base="bloques/$(basename "$pagina" .md)" '
            /^ *```/ { dentro = !dentro; if (archivo) close(archivo); archivo = ""; next }
            dentro && /^\$ bash intentar\.sh/ { n++; archivo = base "." n; print substr($0, 3) > (archivo ".cmd"); close(archivo ".cmd"); printf "" > archivo; next }
            dentro && archivo && /^\$ / { close(archivo); archivo = ""; next }
            archivo { print > archivo }
        ' "$pagina"
    done
    for comando in bloques/*.cmd; do
        n=${comando%.cmd}
        bash "$comando" > "$n.$momento" 2>&1 || true
        if [[ $momento == despues ]]; then
            if ! diff -q <(sed '/^$/d; s/ *$//' "$n") <(sed '/^$/d; s/ *$//' "$n.antes") > /dev/null &&
               ! diff <(sed '/^$/d; s/ *$//' "$n") <(sed '/^$/d; s/ *$//' "$n.despues"); then
                fallar "la página no muestra lo que sale: $n: $(cat "$comando")"
            fi
            echo "bien  $(basename "$n"): $(cat "$comando")"
        fi
    done
}
