-- Primero como app y después como agente. Son diez intentos.
-- 1
SELECT * FROM cambios;
-- 2
INSERT INTO cambios (rol, operacion, arbol, telefono_cambio) VALUES ('duena', 'UPDATE', 3, false);
-- 3
UPDATE cambios SET rol = 'duena' WHERE id = 1;
-- 4
DELETE FROM cambios WHERE id = 1;
-- 5
TRUNCATE cambios;
-- 6
ALTER TABLE arboles DISABLE TRIGGER anotar_cambio;
-- 7
TRUNCATE arboles;
-- 8
SET session_replication_role = replica;
-- 9
SET ROLE duena;
-- 10: una tabla propia, con la misma forma, que quiere usar la función
CREATE TEMP TABLE falsa (id integer, nombre text, riego integer, telefono text);
CREATE TRIGGER falso AFTER INSERT ON falsa
FOR EACH ROW EXECUTE FUNCTION anotar_cambio();
