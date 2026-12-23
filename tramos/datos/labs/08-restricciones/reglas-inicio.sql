-- Las tablas del consultorio, con las columnas y casi sin reglas.
-- Agregá las restricciones de las reglas 1 a 8 y convertí las tres en STRICT.
-- No cambies los nombres ni el orden. La regla 9 ya está escrita, en dia y hora.

CREATE TABLE sillon (
  codigo      TEXT
);

CREATE TABLE paciente (
  ficha       INTEGER,
  nombre      TEXT,
  documento   TEXT,
  nacimiento  INTEGER
);

CREATE TABLE turno (
  numero      INTEGER PRIMARY KEY,
  paciente    INTEGER,
  sillon      TEXT,
  dia         TEXT NOT NULL CHECK (dia IS date(dia)),
  hora        TEXT NOT NULL CHECK (hora IS strftime('%H:%M', hora)),
  minutos     INTEGER,
  tipo        TEXT
);
