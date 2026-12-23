-- Caso ficticio: la utilería de la misma compañía. Es la tabla de las lecturas.
CREATE TABLE utileria (
    id       INTEGER PRIMARY KEY,
    objeto   TEXT,
    obra     TEXT,
    caja     INTEGER,
    cantidad INTEGER
);
INSERT INTO utileria (id, objeto, obra, caja, cantidad) VALUES
    (1, 'farol de chapa', 'Faroles', 1, 3),
    (2, 'escalera corta', 'Faroles', 2, 1),
    (3, 'luna de tela',   'Luna',    2, 1),
    (4, 'balde',          'Luna',    3, 2),
    (5, 'aro',            'Circo',   3, 4),
    (6, 'balde',          'Circo',   4, 1);
