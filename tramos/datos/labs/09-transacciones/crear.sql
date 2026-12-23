-- Las dos sedes del taller. La base rechaza una cantidad negativa
-- o una que no entre en los ganchos del tablero de esa sede.
CREATE TABLE sedes (
    sede TEXT PRIMARY KEY,
    gubias INTEGER NOT NULL,
    ganchos INTEGER NOT NULL,
    CONSTRAINT no_quedan_negativas CHECK (gubias >= 0),
    CONSTRAINT entran_en_el_tablero CHECK (gubias <= ganchos)
);
INSERT INTO sedes VALUES ('galpon', 20, 40);
INSERT INTO sedes VALUES ('plaza', 10, 15);
