-- Planilla de recorridas de un club ficticio de observación de aves.
-- Una fila por cada cosa que trae cada persona a cada recorrida.
CREATE TABLE planilla (
  recorrida TEXT    NOT NULL,
  fecha     TEXT    NOT NULL,
  sitio     TEXT    NOT NULL,
  contacto  TEXT    NOT NULL,
  socio     INTEGER NOT NULL,
  nombre    TEXT    NOT NULL,
  telefono  TEXT    NOT NULL,
  tarea     TEXT    NOT NULL,
  trae      TEXT    NOT NULL,
  PRIMARY KEY (recorrida, socio, trae)
);
INSERT INTO planilla VALUES
  ('R1', '2027-03-06', 'Loma',    'Irma',  12, 'Nadia', '555-0112', 'registro',  'telescopio'),
  ('R1', '2027-03-06', 'Loma',    'Irma',  12, 'Nadia', '555-0112', 'registro',  'trípode'),
  ('R1', '2027-03-06', 'Loma',    'Irma',  15, 'Omar',  '555-0115', 'mapa',      'binoculares'),
  ('R2', '2027-03-20', 'Laguna',  'Raúl',  12, 'Nadia', '555-0112', 'registro',  'telescopio'),
  ('R2', '2027-03-20', 'Laguna',  'Raúl',  21, 'Sofía', '555-0121', 'recepción', 'binoculares'),
  ('R2', '2027-03-20', 'Laguna',  'Raúl',  21, 'Sofía', '555-0121', 'recepción', 'manta'),
  ('R3', '2027-04-10', 'Loma',    'Irma',  15, 'Omar',  '555-0115', 'mapa',      'binoculares'),
  ('R3', '2027-04-10', 'Loma',    'Irma',  15, 'Omar',  '555-0115', 'mapa',      'cuaderno'),
  ('R3', '2027-04-10', 'Loma',    'Irma',  21, 'Sofía', '555-0121', 'recepción', 'manta'),
  ('R3', '2027-04-10', 'Loma',    'Irma',  33, 'Nadia', '555-0133', 'mapa',      'telescopio'),
  ('R4', '2027-04-24', 'Cantera', 'Delia', 33, 'Nadia', '555-0133', 'mapa',      'telescopio'),
  ('R4', '2027-04-24', 'Cantera', 'Delia', 33, 'Nadia', '555-0133', 'mapa',      'trípode');
