BEGIN;
UPDATE sedes SET gubias = gubias - 3 WHERE sede = 'galpon';
UPDATE sedes SET gubias = gubias + 3 WHERE sede = 'plaza';
INSERT INTO traslados VALUES (7, 'galpon', 'plaza', 3);
COMMIT;
SELECT sede, gubias FROM sedes;
SELECT * FROM traslados;
