-- Paseos de perros: caso ficticio, con datos inventados. La planilla, tal como está.
CREATE TABLE planilla (renglon INTEGER, dia TEXT, turno TEXT, paseador TEXT, cel_paseador TEXT, plaza TEXT,
  chapa INTEGER, perro TEXT, familia TEXT, cel_familia TEXT, a_favor INTEGER);
INSERT INTO planilla VALUES
  (1, '2027-08-02', 'mañana', 'Julia', '555-0301', 'Norte', 71, 'Milo', 'Arce', '555-0211', 4),
  (2, '2027-08-02', 'mañana', 'Julia', '555-0301', 'Norte', 72, 'Nube', 'Arce', '555-0211', 4),
  (3, '2027-08-02', 'mañana', 'Julia', '555-0301', 'Norte', 75, 'Milo', 'Bordón', '555-0223', 1),
  (4, '2027-08-02', 'mañana', 'Omar', '555-0302', 'Norte', 78, 'Tango', 'Cueto', NULL, 2),
  (5, '2027-08-02', 'tarde', 'Julia', '555-0301', 'Río', 80, 'Pampa', 'Dávila', '555-0247', 0),
  (6, '2027-08-02', 'tarde', 'Julia', '555-0301', 'Río', 71, 'Milo', 'Arce', '555-0211', 4),
  (7, '2027-08-03', 'mañana', 'Omar', '555-0302', 'Norte', 75, 'Milo', 'Bordón', '555-0223', 1),
  (8, '2027-08-03', 'mañana', 'Omar', '555-0302', 'Norte', 80, 'Pampa', 'Dávila', '555-0288', 0),
  (9, '2027-08-03', 'tarde', 'Julia', '555-0301', 'Norte', 78, 'Tango', 'Cueto', NULL, 2),
  (10, '2027-08-03', 'tarde', 'Julia', '555-0301', 'Norte', 72, 'Nube', 'Arce', '555-0211', 4);
