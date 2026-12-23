-- Caso ficticio: el inventario de una compañía de títeres.
CREATE TABLE titeres (
    id      INTEGER PRIMARY KEY,
    nombre  TEXT,
    obra    TEXT,
    tecnica TEXT,
    caja    INTEGER,
    estado  TEXT
);
INSERT INTO titeres (id, nombre, obra, tecnica, caja, estado) VALUES
    ( 1, 'Bruno',      'Faroles', 'guante',  1, 'listo'),
    ( 2, 'Catalina',   'Faroles', 'varilla', 1, 'listo'),
    ( 3, 'Farolero',   'Faroles', 'hilo',    1, 'listo'),
    ( 4, 'Perro',      'Faroles', 'guante',  3, 'a reparar'),
    ( 5, 'Marea',      'Luna',    'varilla', 4, 'listo'),
    ( 6, 'Sapo',       'Luna',    'guante',  4, 'listo'),
    ( 7, 'Pocera',     'Luna',    'guante',  7, 'listo'),
    ( 8, 'Bruno',      'Luna',    'hilo',    5, 'a reparar'),
    ( 9, 'Nube',       'Luna',    'varilla', 5, 'prestado'),
    (10, 'Grillo',     'Luna',    'varilla', 4, 'listo'),
    (11, 'Domadora',   'Circo',   'guante',  6, 'listo'),
    (12, 'Leona',      'Circo',   'guante',  6, 'prestado'),
    (13, 'Trapecista', 'Circo',   'hilo',    6, NULL),
    (14, 'Payaso',     'Circo',   'varilla', 6, 'a reparar'),
    (15, 'Elefante',   'Circo',   'varilla', 8, 'listo'),
    (16, 'Vecina',     'Faroles', 'guante',  3, 'listo');
