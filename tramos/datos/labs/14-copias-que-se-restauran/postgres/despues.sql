-- La tarde del orquideario, después de la copia.
INSERT INTO plantas VALUES (7, 'Miltonia', 'sur');
UPDATE plantas SET sala = 'sur' WHERE id = 2;
DELETE FROM floraciones WHERE id = 4;
INSERT INTO floraciones VALUES (6, 7, '2026-10-03');
