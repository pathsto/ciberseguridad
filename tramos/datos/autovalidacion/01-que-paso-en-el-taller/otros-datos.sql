-- El mismo taller ficticio en otro mes. Sirve para probar tus consultas con otros datos.
CREATE TABLE personas (legajo INTEGER PRIMARY KEY, nombre TEXT NOT NULL);
CREATE TABLE llaveros (numero TEXT PRIMARY KEY, legajo INTEGER);
CREATE TABLE habilitaciones (legajo INTEGER, maquina TEXT, desde TEXT);
CREATE TABLE usos (id INTEGER PRIMARY KEY, dia TEXT, llavero TEXT, maquina TEXT, minutos INTEGER);
INSERT INTO personas VALUES (1, 'Olga'), (2, 'Rita'), (3, 'Olga'), (4, 'Saúl');
INSERT INTO llaveros VALUES ('A1', 1), ('A2', NULL), ('A3', 3), ('A4', 1);
INSERT INTO habilitaciones VALUES
  (1, 'fresa', '2027-01-10'), (1, 'fresa', '2027-02-10'), (1, 'fresa', '2027-12-01'),
  (3, 'horno', '2027-10-05'), (2, 'fresa', '2027-01-01');
INSERT INTO usos VALUES
  (21, '2027-10-04', 'A1', 'fresa', 60), (22, '2027-10-04', 'A4', 'fresa', 60),
  (23, '2027-10-04', 'A3', 'horno', 30), (24, '2027-10-05', 'A3', 'horno', 100),
  (25, '2027-10-05', 'A2', 'horno', 1), (26, '2027-10-05', 'A8', 'fresa', 100),
  (27, '2027-10-06', 'A3', 'fresa', NULL), (28, '2027-10-06', 'A3', 'horno', NULL);
