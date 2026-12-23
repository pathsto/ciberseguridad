-- Quién puede entrar a esta base: la aplicación y quien consulta. orq_visita, no.
REVOKE CONNECT ON DATABASE orquideario FROM PUBLIC;
GRANT CONNECT ON DATABASE orquideario TO orq_app, orq_lectura;

CREATE TABLE plantas (
    id integer PRIMARY KEY,
    genero text NOT NULL,
    sala text NOT NULL CHECK (sala IN ('norte', 'sur'))
);
CREATE TABLE floraciones (
    id integer PRIMARY KEY,
    planta integer NOT NULL REFERENCES plantas (id),
    fecha date NOT NULL
);
ALTER TABLE plantas OWNER TO orq_duenio;
ALTER TABLE floraciones OWNER TO orq_duenio;

GRANT SELECT, INSERT, UPDATE ON plantas TO orq_app;
GRANT SELECT, INSERT, DELETE ON floraciones TO orq_app;
GRANT SELECT ON plantas TO orq_lectura;

INSERT INTO plantas VALUES
    (1, 'Cattleya', 'norte'), (2, 'Miltonia', 'norte'), (3, 'Oncidium', 'sur'),
    (4, 'Zygopetalum', 'sur'), (5, 'Cattleya', 'norte'), (6, 'Oncidium', 'norte');
INSERT INTO floraciones VALUES
    (1, 1, '2026-09-02'), (2, 3, '2026-09-04'), (3, 3, '2026-09-19'),
    (4, 5, '2026-09-21'), (5, 6, '2026-09-28');
