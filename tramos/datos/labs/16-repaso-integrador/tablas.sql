-- Las tablas del taller de sombreros. Valen para SQLite y para PostgreSQL.
CREATE TABLE fieltros (
    codigo    text PRIMARY KEY NOT NULL,
    color     text NOT NULL,
    compradas integer NOT NULL CHECK (compradas >= 0),
    quedan    integer NOT NULL CHECK (quedan >= 0)
);

CREATE TABLE clientes (
    id       integer PRIMARY KEY,
    nombre   text NOT NULL,
    telefono text NOT NULL
);

CREATE TABLE encargos (
    id      integer PRIMARY KEY,
    talon   integer,
    dia     date NOT NULL DEFAULT CURRENT_DATE,
    cliente integer NOT NULL REFERENCES clientes (id),
    fieltro text NOT NULL REFERENCES fieltros (codigo),
    piezas  integer NOT NULL CHECK (piezas > 0),
    estado  text NOT NULL DEFAULT 'pendiente' CHECK (estado IN ('pendiente', 'armado'))
);

CREATE TABLE salidas (
    encargo integer PRIMARY KEY REFERENCES encargos (id),
    piezas  integer NOT NULL CHECK (piezas > 0)
);

CREATE VIEW clientes_sin_telefono AS SELECT id, nombre FROM clientes;
