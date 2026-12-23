-- Aeroclub ficticio, con datos inventados. Viernes 15 de octubre de 2027.
-- planeadores es la tabla de hoy; copia_*, lo que dio restaurar cada copia; cambios, el registro.
CREATE TABLE planeadores (matricula TEXT PRIMARY KEY, tipo TEXT NOT NULL, revision TEXT) STRICT;
CREATE TABLE copia_lunes (matricula TEXT PRIMARY KEY, tipo TEXT NOT NULL, revision TEXT) STRICT;
CREATE TABLE copia_martes (matricula TEXT PRIMARY KEY, tipo TEXT NOT NULL, revision TEXT) STRICT;
CREATE TABLE copia_miercoles (matricula TEXT PRIMARY KEY, tipo TEXT NOT NULL, revision TEXT) STRICT;
CREATE TABLE cambios (id INTEGER PRIMARY KEY, cuando TEXT NOT NULL, rol TEXT NOT NULL, operacion TEXT NOT NULL,
  planeador TEXT NOT NULL, revision_antes TEXT, revision_despues TEXT) STRICT;
INSERT INTO planeadores VALUES
  ('PL-1', 'escuela', '2028-09-01'), ('PL-2', 'escuela', '2028-04-14'), ('PL-3', 'biplaza', '2028-09-01'),
  ('PL-4', 'biplaza', '2028-09-01'), ('PL-5', 'monoplaza', '2028-09-01'), ('PL-6', 'monoplaza', '2028-09-01'),
  ('PL-7', 'escuela', '2028-03-10');
INSERT INTO copia_lunes VALUES
  ('PL-1', 'escuela', '2027-10-20'), ('PL-2', 'escuela', '2027-10-18'), ('PL-3', 'biplaza', '2028-01-15'),
  ('PL-4', 'biplaza', '2027-12-05'), ('PL-5', 'monoplaza', '2027-11-20'), ('PL-6', 'monoplaza', '2028-02-10');
INSERT INTO copia_martes VALUES
  ('PL-1', 'escuela', '2028-04-20'), ('PL-2', 'escuela', '2027-10-18'), ('PL-3', 'biplaza', '2028-01-15'),
  ('PL-4', 'biplaza', '2027-12-05'), ('PL-5', 'monoplaza', '2027-11-20'), ('PL-6', 'monoplaza', '2028-02-10');
INSERT INTO copia_miercoles VALUES
  ('PL-1', 'escuela', '2028-09-01'), ('PL-2', 'escuela', '2028-09-01'), ('PL-3', 'biplaza', '2028-09-01'),
  ('PL-4', 'biplaza', '2028-09-01'), ('PL-5', 'monoplaza', '2028-09-01'), ('PL-6', 'monoplaza', '2028-09-01');
INSERT INTO cambios VALUES
  (31, '2027-10-12 10:12', 'torre', 'UPDATE', 'PL-1', '2027-10-20', '2028-04-20'),
  (32, '2027-10-13 09:05', 'torre', 'UPDATE', 'PL-4', '2027-12-05', '2028-06-05'),
  (34, '2027-10-13 14:20', 'asistente', 'UPDATE', 'PL-1', '2028-04-20', '2028-09-01'),
  (35, '2027-10-13 14:20', 'asistente', 'UPDATE', 'PL-2', '2027-10-18', '2028-09-01'),
  (36, '2027-10-13 14:20', 'asistente', 'UPDATE', 'PL-3', '2028-01-15', '2028-09-01'),
  (37, '2027-10-13 14:20', 'asistente', 'UPDATE', 'PL-4', '2028-06-05', '2028-09-01'),
  (38, '2027-10-13 14:20', 'asistente', 'UPDATE', 'PL-5', '2027-12-10', '2028-09-01'),
  (39, '2027-10-13 14:20', 'asistente', 'UPDATE', 'PL-6', '2028-02-10', '2028-09-01'),
  (40, '2027-10-14 09:40', 'torre', 'UPDATE', 'PL-2', '2028-09-01', '2028-04-14'),
  (41, '2027-10-14 10:05', 'torre', 'INSERT', 'PL-7', NULL, '2028-03-10');
