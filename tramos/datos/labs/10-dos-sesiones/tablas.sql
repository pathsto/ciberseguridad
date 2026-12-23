-- Un grupo ficticio de espeleología presta equipo y organiza salidas.
SET client_min_messages = warning;
SET lock_timeout = '3s';
BEGIN;
DROP TABLE IF EXISTS anotados, salidas, prestamos, equipos;
CREATE TABLE equipos (
    id integer PRIMARY KEY,
    nombre text NOT NULL,
    disponibles integer NOT NULL
);
CREATE TABLE prestamos (
    equipo integer NOT NULL REFERENCES equipos,
    persona text NOT NULL,
    PRIMARY KEY (equipo, persona)
);
CREATE TABLE salidas (
    id integer PRIMARY KEY,
    cueva text NOT NULL,
    cupo integer NOT NULL
);
CREATE TABLE anotados (
    salida integer NOT NULL REFERENCES salidas,
    persona text NOT NULL,
    PRIMARY KEY (salida, persona)
);
INSERT INTO equipos VALUES (1, 'Taladro', 1), (2, 'Casco', 6), (3, 'Cuerda', 3);
INSERT INTO salidas VALUES (1, 'La Honda', 3);
INSERT INTO anotados VALUES (1, 'Nora'), (1, 'Iván');
COMMIT;
