-- Los datos de las partes 2, 3 y 4 de la práctica. Caso ficticio.
CREATE TABLE socios (
    numero INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    barrio TEXT
);
CREATE TABLE prestamos (
    id INTEGER PRIMARY KEY,
    equipo TEXT NOT NULL,
    socio INTEGER,
    anotado TEXT NOT NULL
);
INSERT INTO socios VALUES
    (21, 'Lucía', 'Norte'),
    (22, 'Martín', 'Centro'),
    (23, 'Olga', NULL),
    (24, 'Martín', 'Sur'),
    (25, 'Tobías', 'Centro'),
    (26, 'Renata', 'Norte');
INSERT INTO prestamos VALUES
    (101, 'Reflector 130', 21, 'Lucía'),
    (102, 'Refractor 80', 22, 'Martín'),
    (103, 'Binoculares', 21, 'Lucía'),
    (104, 'Reflector 200', NULL, 'Iván'),
    (105, 'Refractor 102', 24, 'Martín'),
    (106, 'Montura', 29, 'Saúl'),
    (107, 'Cámara', 23, 'Olga'),
    (108, 'Ocular 25 mm', 21, 'Lucía'),
    (109, 'Trípode', NULL, 'Renata');
