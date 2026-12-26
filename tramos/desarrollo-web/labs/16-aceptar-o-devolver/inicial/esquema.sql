-- Las tablas como nacieron. No se edita: lo que cambia después va en migrar.py.
-- The tables as they were born. Don't edit it: later changes go in migrar.py.
CREATE TABLE personas (
  id         INTEGER PRIMARY KEY,
  usuario    TEXT NOT NULL UNIQUE,
  nombre     TEXT NOT NULL,
  contacto   TEXT NOT NULL,
  rol        TEXT NOT NULL CHECK (rol IN ('vive', 'mantenimiento', 'agente')),
  hash_clave TEXT
);

CREATE TABLE sesiones (
  hash_token TEXT PRIMARY KEY,
  persona_id INTEGER NOT NULL REFERENCES personas (id),
  vence_en   INTEGER NOT NULL
);

CREATE TABLE arreglos (
  id         INTEGER PRIMARY KEY,
  titulo     TEXT NOT NULL,
  detalle    TEXT NOT NULL,
  sector     TEXT NOT NULL,
  estado     TEXT NOT NULL DEFAULT 'nuevo' CHECK (estado IN ('nuevo', 'en_curso', 'cerrado')),
  creado_por INTEGER NOT NULL REFERENCES personas (id),
  creado_en  TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
