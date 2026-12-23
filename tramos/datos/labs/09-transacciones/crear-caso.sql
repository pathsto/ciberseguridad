-- La base del caso de la parte 5: las mismas sedes y una lista de traslados.
CREATE TABLE sedes (
    sede TEXT PRIMARY KEY,
    gubias INTEGER NOT NULL,
    ganchos INTEGER NOT NULL,
    CONSTRAINT no_quedan_negativas CHECK (gubias >= 0),
    CONSTRAINT entran_en_el_tablero CHECK (gubias <= ganchos)
);
CREATE TABLE traslados (
    numero INTEGER PRIMARY KEY,
    desde TEXT NOT NULL,
    hacia TEXT NOT NULL,
    gubias INTEGER NOT NULL
);
INSERT INTO sedes VALUES ('galpon', 20, 40);
INSERT INTO sedes VALUES ('plaza', 10, 15);
INSERT INTO traslados VALUES (6, 'plaza', 'galpon', 2);
INSERT INTO traslados VALUES (7, 'galpon', 'plaza', 5);
