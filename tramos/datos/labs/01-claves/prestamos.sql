-- Biblioteca de herramientas para luthiers (caso ficticio).
CREATE TABLE prestamos (
  recibo       INTEGER NOT NULL,
  socio        TEXT NOT NULL,
  herramienta  TEXT NOT NULL,
  salida       TEXT NOT NULL,
  vence        TEXT NOT NULL,
  PRIMARY KEY (socio)  -- cambiá solo lo que está entre paréntesis
) STRICT;

INSERT INTO prestamos VALUES (201, 'Ema',   'gubia-2',   '2026-03-03', '2026-03-10');
INSERT INTO prestamos VALUES (202, 'Ema',   'prensa-1',  '2026-03-03', '2026-03-10');
INSERT INTO prestamos VALUES (203, 'Bruno', 'cepillo-1', '2026-03-03', '2026-03-10');
INSERT INTO prestamos VALUES (204, 'Dalia', 'gubia-2',   '2026-03-11', '2026-03-18');
INSERT INTO prestamos VALUES (205, 'Ema',   'cepillo-1', '2026-03-11', '2026-03-18');
INSERT INTO prestamos VALUES (206, 'Bruno', 'prensa-1',  '2026-03-12', '2026-03-19');
INSERT INTO prestamos VALUES (207, 'Ema',   'gubia-2',   '2026-03-20', '2026-03-27');
INSERT INTO prestamos VALUES (208, 'Dalia', 'formon-1',  '2026-03-20', '2026-03-27');

SELECT * FROM prestamos;
SELECT 'filas que entraron', count(*) FROM prestamos;
