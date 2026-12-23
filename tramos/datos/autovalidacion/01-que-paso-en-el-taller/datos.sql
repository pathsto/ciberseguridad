-- Taller ficticio de máquinas compartidas, con datos inventados.
CREATE TABLE personas (legajo INTEGER PRIMARY KEY, nombre TEXT NOT NULL);
CREATE TABLE llaveros (numero TEXT PRIMARY KEY, legajo INTEGER);
CREATE TABLE habilitaciones (legajo INTEGER, maquina TEXT, desde TEXT);
CREATE TABLE usos (id INTEGER PRIMARY KEY, dia TEXT, llavero TEXT, maquina TEXT, minutos INTEGER);
INSERT INTO personas VALUES
  (1, 'Ema'), (2, 'Fabio'), (3, 'Inés'), (4, 'Inés'), (5, 'Tadeo'), (6, 'Zulma');
INSERT INTO llaveros VALUES
  ('L1', 1), ('L2', 2), ('L3', 3), ('L4', 4), ('L5', 1), ('L6', NULL), ('L7', 5);
INSERT INTO habilitaciones VALUES
  (1, 'torno', '2027-03-01'), (1, 'torno', '2027-08-20'), (1, 'sierra', '2027-09-07'),
  (2, 'sierra', '2027-05-10'), (3, 'torno', '2027-06-02'), (4, 'láser', '2027-04-15'),
  (5, 'torno', '2027-01-20'), (6, 'sierra', '2027-02-11');
INSERT INTO usos VALUES
  (1, '2027-09-06', 'L1', 'torno', 50), (2, '2027-09-06', 'L1', 'sierra', 20),
  (3, '2027-09-06', 'L2', 'sierra', 45), (4, '2027-09-06', 'L6', 'sierra', 35),
  (5, '2027-09-07', 'L3', 'torno', 40), (6, '2027-09-07', 'L4', 'torno', 30),
  (7, '2027-09-07', 'L5', 'torno', NULL), (8, '2027-09-07', 'L5', 'sierra', 25),
  (9, '2027-09-08', 'L9', 'láser', 60), (10, '2027-09-08', 'L4', 'láser', 55),
  (11, '2027-09-08', 'L2', 'láser', 15), (12, '2027-09-08', 'L6', 'torno', NULL),
  (13, '2027-09-09', 'L1', 'torno', 50), (14, '2027-09-09', 'L3', 'torno', 70);
