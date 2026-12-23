-- Caso ficticio de la práctica: quién puede entrar a cada lugar del mariposario y quién lo aprobó.
CREATE TABLE accesos (
    id      INTEGER PRIMARY KEY,
    persona TEXT NOT NULL,
    lugar   TEXT NOT NULL,
    aprobo  TEXT
);
INSERT INTO accesos VALUES
    (1,  'Bruno', 'incubadora', 'Vera'),
    (2,  'Carla', 'depósito',   'Nico'),
    (3,  'Dante', 'incubadora', NULL),
    (4,  'Elsa',  'jardín',     'Vera'),
    (5,  'Bruno', 'oficina',    'Olga'),
    (6,  'Farid', 'depósito',   'Vera'),
    (7,  'Carla', 'incubadora', NULL),
    (8,  'Gina',  'jardín',     'Nico'),
    (9,  'Dante', 'oficina',    'Vera'),
    (10, 'Elsa',  'oficina',    NULL),
    (11, 'Farid', 'jardín',     'Olga'),
    (12, 'Gina',  'incubadora', 'Vera'),
    (13, 'Hugo',  'jardín',     NULL),
    (14, 'Hugo',  'incubadora', 'Nico'),
    (15, 'Irma',  'depósito',   'Olga');

-- Quiénes pueden aprobar un acceso.
CREATE TABLE equipo (
    nombre TEXT NOT NULL PRIMARY KEY
);
INSERT INTO equipo VALUES ('Vera'), ('Nico'), ('Olga'), ('Ramiro'), ('Delfina');
