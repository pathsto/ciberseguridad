-- Como duena. Cada prueba termina en ROLLBACK: no queda nada cambiado.
SELECT count(*) FROM cambios;
-- a
BEGIN;
UPDATE cambios SET rol = 'app' WHERE rol = 'agente';
SELECT id, rol, arbol, riego_antes, riego_despues FROM cambios WHERE arbol = 3 ORDER BY id;
ROLLBACK;
-- b
BEGIN;
ALTER TABLE arboles DISABLE TRIGGER anotar_cambio;
UPDATE arboles SET riego = 30 WHERE id = 1;
SELECT count(*) FROM cambios;
ROLLBACK;
-- c
BEGIN;
TRUNCATE arboles;
SELECT count(*) FROM cambios;
ROLLBACK;
