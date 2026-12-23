-- Caso ficticio: las radios de un museo de barrio, antes de los tres pedidos.
CREATE TABLE radios (
    id     INTEGER PRIMARY KEY,
    tipo   TEXT,
    sala   INTEGER,
    estado TEXT
);
INSERT INTO radios (id, tipo, sala, estado) VALUES
    ( 1, 'mesa',     2, 'funciona'),
    ( 2, 'mesa',     2, 'funciona'),
    ( 3, 'pie',      2, 'no funciona'),
    ( 4, 'mesa',     3, 'en taller'),
    ( 5, 'portatil', 3, 'funciona'),
    ( 6, 'pie',      3, 'funciona'),
    ( 7, 'auto',     3, 'en taller'),
    ( 8, 'mesa',     1, 'funciona'),
    ( 9, 'portatil', 1, 'en taller'),
    (10, 'auto',     1, 'funciona'),
    (11, 'pie',      4, 'no funciona'),
    (12, 'mesa',     4, 'funciona');
