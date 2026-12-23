-- Los datos de las lecturas y del error plantado. Caso ficticio.
CREATE TABLE socios (
    numero INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL
);
CREATE TABLE prestamos (
    id INTEGER PRIMARY KEY,
    equipo TEXT NOT NULL,
    socio INTEGER
);
INSERT INTO socios VALUES
    (11, 'Nadia'),
    (12, 'Bruno'),
    (13, 'Inés');
INSERT INTO prestamos VALUES
    (1, 'Reflector 114', 11),
    (2, 'Refractor 70', 12),
    (3, 'Binoculares', 11),
    (4, 'Trípode', NULL),
    (5, 'Refractor 90', 19);
