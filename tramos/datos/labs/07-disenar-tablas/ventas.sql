-- Planilla de ventas del mismo club ficticio. Una fila por artículo de cada venta.
-- Sin socio ni nombre: compró alguien que no es del club.
CREATE TABLE planilla (
  venta    TEXT    NOT NULL,
  fecha    TEXT    NOT NULL,
  socio    INTEGER,
  nombre   TEXT,
  articulo TEXT    NOT NULL,
  detalle  TEXT    NOT NULL,
  precio   INTEGER NOT NULL,
  cantidad INTEGER NOT NULL,
  PRIMARY KEY (venta, articulo)
);
INSERT INTO planilla VALUES
  ('V1', '2027-03-06', 12,   'Nadia', 'A1', 'guía de aves',       3000, 1),
  ('V1', '2027-03-06', 12,   'Nadia', 'A2', 'gorra',              5000, 1),
  ('V2', '2027-03-20', NULL, NULL,    'A1', 'guía de aves',       3000, 2),
  ('V3', '2027-03-20', 33,   'Nadia', 'A3', 'póster del humedal', 4000, 1),
  ('V4', '2027-04-10', 15,   'Omar',  'A1', 'guía de aves',       3000, 1),
  ('V4', '2027-04-10', 15,   'Omar',  'A2', 'gorra',              5000, 2),
  ('V5', '2027-04-24', NULL, NULL,    'A2', 'gorra',              5000, 1),
  ('V5', '2027-04-24', NULL, NULL,    'A3', 'póster del humedal', 4000, 1);
