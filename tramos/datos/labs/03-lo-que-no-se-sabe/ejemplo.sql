-- Caso ficticio de las lecturas: la temperatura de la sala de crías de un mariposario.
CREATE TABLE mediciones (
    id     INTEGER PRIMARY KEY,
    dia    TEXT NOT NULL,
    grados INTEGER,
    estufa TEXT NOT NULL
);
INSERT INTO mediciones VALUES
    (1, 'lunes',     24,   'no'),
    (2, 'martes',    17,   'no'),
    (3, 'miércoles', NULL, 'no'),
    (4, 'jueves',    22,   'no'),
    (5, 'viernes',   19,   'sí'),
    (6, 'sábado',    NULL, 'sí'),
    (7, 'domingo',   25,   'sí');
