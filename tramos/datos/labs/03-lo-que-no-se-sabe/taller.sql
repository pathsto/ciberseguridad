-- Caso ficticio de la parte 4: las llaves de un taller de luthería compartido.
CREATE TABLE llaves (
    id       INTEGER PRIMARY KEY,
    persona  TEXT NOT NULL,
    lugar    TEXT NOT NULL,
    autorizo TEXT
);
INSERT INTO llaves VALUES
    (1,  'Aldo',   'barnizado', 'Iris'),
    (2,  'Berta',  'maderas',   'Tomás'),
    (3,  'Ciro',   'barnizado', ''),
    (4,  'Dora',   'maderas',   'Iris'),
    (5,  'Ema',    'entrada',   NULL),
    (6,  'Fabio',  'entrada',   'Julia'),
    (7,  'Aldo',   'maderas',   'Iris'),
    (8,  'Greta',  'barnizado', NULL),
    (9,  'Berta',  'entrada',   'Iris'),
    (10, 'Greta',  'maderas',   'Tomás'),
    (11, 'Fabio',  'barnizado', ''),
    (12, 'Ciro',   'entrada',   NULL);

-- Quiénes pueden autorizar una llave.
CREATE TABLE responsables (
    nombre TEXT NOT NULL PRIMARY KEY
);
INSERT INTO responsables VALUES ('Iris'), ('Tomás'), ('Julia'), ('Saúl');
