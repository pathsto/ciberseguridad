-- La base de las lecturas: una persona que afina pianos. Caso ficticio.
CREATE TABLE piano (
  codigo   TEXT PRIMARY KEY,
  lugar    TEXT NOT NULL,
  serie    TEXT UNIQUE
) STRICT;

CREATE TABLE visita (
  numero   INTEGER PRIMARY KEY,
  piano    TEXT NOT NULL REFERENCES piano (codigo),
  dia      TEXT NOT NULL,
  minutos  INTEGER CHECK (minutos BETWEEN 30 AND 240),
  UNIQUE (piano, dia)
) STRICT;

INSERT INTO piano (codigo, lugar, serie) VALUES ('P-01', 'Escuela 7', '40118');
INSERT INTO piano (codigo, lugar, serie) VALUES ('P-02', 'Club Sarmiento', NULL);
INSERT INTO visita (piano, dia, minutos) VALUES ('P-01', '2027-04-06', 90);
