CREATE TABLE plantas (
    id INTEGER PRIMARY KEY,
    genero TEXT NOT NULL,
    sala TEXT NOT NULL CHECK (sala IN ('norte', 'sur')),
    ronda INTEGER NOT NULL
);
CREATE TABLE floraciones (
    id INTEGER PRIMARY KEY,
    planta INTEGER NOT NULL REFERENCES plantas (id),
    fecha TEXT NOT NULL
);
