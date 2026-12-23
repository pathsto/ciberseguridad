-- La base que se audita en la parte 5. Los permisos tienen fallas a propósito.
-- Se corre como superusuario sobre una base vacía.
SET client_min_messages = warning;
CREATE ROLE duenio_radio LOGIN;
CREATE ROLE tablero LOGIN;
CREATE ROLE bot LOGIN;
CREATE ROLE secretaria LOGIN;
SET ROLE duenio_radio;

CREATE TABLE equipos (id integer PRIMARY KEY, nombre text NOT NULL);
CREATE TABLE operadores (licencia text PRIMARY KEY, nombre text NOT NULL, domicilio text NOT NULL);
CREATE TABLE reservas (
    id         integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    equipo     integer NOT NULL REFERENCES equipos (id),
    operador   text NOT NULL REFERENCES operadores (licencia),
    confirmada boolean NOT NULL DEFAULT false
);
INSERT INTO equipos VALUES (1, 'Base de la torre'), (2, 'Portátil');
INSERT INTO operadores VALUES ('OP-1', 'Hilda', 'Los Sauces 40'), ('OP-2', 'Ramiro', 'Pasaje Norte 7');
INSERT INTO reservas (equipo, operador, confirmada) VALUES (1, 'OP-1', true), (2, 'OP-2', false);

CREATE VIEW operadores_publicos AS SELECT licencia, nombre FROM operadores;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO tablero;
GRANT SELECT ON equipos, reservas TO bot;
GRANT INSERT ON reservas TO bot;
GRANT SELECT ON equipos, operadores_publicos TO secretaria;
GRANT SELECT, INSERT, UPDATE, DELETE ON operadores, reservas TO secretaria;
RESET ROLE;
