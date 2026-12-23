-- Las tablas de la mapoteca, con datos inventados. Se corre como «propietario».
-- Si las tablas ya estaban, las borra y las arma de nuevo, sin ningún permiso dado.
SET client_min_messages = warning;
DROP TABLE IF EXISTS pedidos, socios, mapas CASCADE;

CREATE TABLE mapas (
    id     integer PRIMARY KEY,
    titulo text NOT NULL,
    escala text NOT NULL
);

CREATE TABLE socios (
    numero   integer PRIMARY KEY,
    nombre   text NOT NULL,
    telefono text NOT NULL
);

CREATE TABLE pedidos (
    id     integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    mapa   integer NOT NULL REFERENCES mapas (id),
    socio  integer NOT NULL REFERENCES socios (numero),
    estado text NOT NULL DEFAULT 'nuevo'
           CHECK (estado IN ('nuevo', 'aprobado', 'rechazado'))
);

INSERT INTO mapas VALUES
    (1, 'Laguna Honda', '1:50000'),
    (2, 'Paso del Zorro', '1:25000'),
    (3, 'Sierra Baja', '1:100000');

INSERT INTO socios VALUES
    (11, 'Amparo', '555-0141'),
    (12, 'Ulises', '555-0162'),
    (13, 'Greta', '555-0187');

INSERT INTO pedidos (mapa, socio, estado) VALUES
    (1, 11, 'aprobado'),
    (2, 12, 'nuevo');
