-- Como app: la página de la guardería.
UPDATE arboles SET riego = 2 WHERE id = 3;
UPDATE arboles SET telefono = '555-0199' WHERE id = 2;
SELECT id, nombre, telefono FROM arboles WHERE id = 1;
BEGIN;
UPDATE arboles SET riego = 9 WHERE id = 4;
ROLLBACK;
INSERT INTO arboles VALUES (5, 'Glicina', 1, '555-0105');
DELETE FROM arboles WHERE id = 5;
