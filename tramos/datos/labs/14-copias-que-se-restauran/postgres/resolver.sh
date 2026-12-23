#!/usr/bin/env bash
# Para quien mantiene la clase: hace la parte de PostgreSQL y muestra cada comando con su salida.
# De acá sale postgres/salidas.txt. Necesita los servidores andando y el entorno cargado.
set -uo pipefail
umask 077

# ver <comando>: lo muestra, lo corre y muestra con qué código salió si no fue 0.
ver() {
    echo "\$ $1"
    bash -c "$1" 2>&1
    local codigo=$?
    if [[ $codigo != 0 ]]; then echo "[salió con $codigo]"; fi
    echo
}
titulo() { echo "### $1"; echo; }

titulo 'A. Copiar y restaurar sin mirar nada más'
ver 'pg_dump -h "$ORIGEN" -d orquideario > trabajo/copia.sql'
ver 'grep -A 3 "^COPY public.plantas" trabajo/copia.sql'
ver 'createdb -h "$NUEVO" -T template0 ensayo'
ver 'psql -X -q -h "$NUEVO" -d ensayo < trabajo/copia.sql; echo "código: $?"'

titulo 'B. Comparar'
for tabla in plantas floraciones; do
    ver "psql -X -At -h \"\$ORIGEN\" -d orquideario -c 'SELECT * FROM $tabla ORDER BY id' > trabajo/$tabla-origen.txt"
    ver "psql -X -At -h \"\$NUEVO\" -d ensayo -c 'SELECT * FROM $tabla ORDER BY id' > trabajo/$tabla-ensayo.txt"
    ver "diff trabajo/$tabla-origen.txt trabajo/$tabla-ensayo.txt && echo iguales"
done
ver 'psql -X -h "$ORIGEN" -d orquideario -c "\d floraciones"'
ver 'psql -X -h "$NUEVO" -d ensayo -c "\d floraciones"'
ver "psql -X -h \"\$NUEVO\" -d ensayo -c \"INSERT INTO floraciones VALUES (9, 99, '2026-10-01')\""
ver 'psql -X -h "$ORIGEN" -d orquideario -c "\dt" -c "\dp"'
ver 'psql -X -h "$NUEVO" -d ensayo -c "\dt" -c "\dp"'
ver 'psql -X -h "$ORIGEN" -U orq_lectura -d orquideario -c "SELECT COUNT(*) FROM plantas"'
ver 'psql -X -h "$NUEVO" -U orq_lectura -d ensayo -c "SELECT COUNT(*) FROM plantas" 2>&1 | sed "s/on socket .* failed/on socket «...» failed/"'

titulo 'C. Los roles, aparte'
ver 'pg_dumpall -h "$ORIGEN" --roles-only > trabajo/roles.sql'
ver 'grep "ROLE orq_" trabajo/roles.sql > trabajo/roles-orq.sql'
ver 'sed "s/SCRAM-SHA-256[^'"'"']*/SCRAM-SHA-256.../" trabajo/roles-orq.sql'
ver 'psql -X -q -v ON_ERROR_STOP=1 -h "$NUEVO" -d postgres < trabajo/roles-orq.sql'
ver 'psql -X -h "$NUEVO" -U orq_lectura -d ensayo -c "SELECT COUNT(*) FROM plantas"'

titulo 'D. Restaurar de nuevo, en otra base'
ver 'createdb -h "$NUEVO" -T template0 ensayo2'
ver 'psql -X -q -v ON_ERROR_STOP=1 -1 -h "$NUEVO" -d ensayo2 < trabajo/copia.sql; echo "código: $?"'
ver 'psql -X -h "$NUEVO" -d ensayo2 -c "\dt" -c "\dp"'
ver 'psql -X -h "$NUEVO" -U orq_lectura -d ensayo2 -c "SELECT COUNT(*) FROM plantas"'
ver 'psql -X -h "$NUEVO" -U orq_lectura -d ensayo2 -c "SELECT COUNT(*) FROM floraciones"'

titulo 'E. Lo que todavía es distinto'
ver 'psql -X -h "$ORIGEN" -U orq_visita -d orquideario -c "SELECT 1" 2>&1 | sed "s/on socket .* failed/on socket «...» failed/"'
ver 'psql -X -h "$NUEVO" -U orq_visita -d ensayo2 -c "SELECT 1"'
ver 'psql -X -q -h "$NUEVO" -d ensayo2 -c "REVOKE CONNECT ON DATABASE ensayo2 FROM PUBLIC" -c "GRANT CONNECT ON DATABASE ensayo2 TO orq_app, orq_lectura"'
ver 'psql -X -h "$NUEVO" -U orq_visita -d ensayo2 -c "SELECT 1" 2>&1 | sed "s/on socket .* failed/on socket «...» failed/"'

titulo 'F. Lo que se perdería'
ver 'psql -X -q -h "$ORIGEN" -d orquideario < postgres/despues.sql'
for tabla in plantas floraciones; do
    ver "psql -X -At -h \"\$ORIGEN\" -d orquideario -c 'SELECT * FROM $tabla ORDER BY id' > trabajo/$tabla-ahora.txt"
    ver "psql -X -At -h \"\$NUEVO\" -d ensayo2 -c 'SELECT * FROM $tabla ORDER BY id' > trabajo/$tabla-ensayo2.txt"
    ver "diff trabajo/$tabla-ensayo2.txt trabajo/$tabla-ahora.txt"
done
