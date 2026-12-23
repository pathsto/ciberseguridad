-- La tabla de la guardería y lo que puede hacer cada rol. Caso ficticio.
-- La corre preparar.sh, conectado como duena: por eso la tabla es suya.
CREATE TABLE arboles (
    id        integer PRIMARY KEY,
    nombre    text    NOT NULL,
    riego     integer NOT NULL CHECK (riego > 0),  -- cada cuántos días se riega
    telefono  text                                 -- de quien dejó el árbol
);

GRANT SELECT, INSERT, DELETE ON arboles TO app;
GRANT UPDATE (nombre, riego, telefono) ON arboles TO app;
GRANT SELECT (id, nombre, riego) ON arboles TO agente;
GRANT UPDATE (riego) ON arboles TO agente;
