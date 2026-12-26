-- La base de la versión 0: todavía no hay prioridad.
-- The version 0 database: there is no priority yet.
CREATE TABLE personas (
  id         INTEGER PRIMARY KEY,
  usuario    TEXT NOT NULL UNIQUE,
  nombre     TEXT NOT NULL,
  contacto   TEXT,
  rol        TEXT NOT NULL CHECK (rol IN ('vive', 'mantenimiento', 'agente')),
  hash_clave TEXT
);

CREATE TABLE arreglos (
  id              INTEGER PRIMARY KEY,
  titulo          TEXT NOT NULL,
  detalle         TEXT NOT NULL,
  sector          TEXT NOT NULL,
  estado          TEXT NOT NULL DEFAULT 'nuevo' CHECK (estado IN ('nuevo', 'en_curso', 'cerrado')),
  creado_por      INTEGER NOT NULL REFERENCES personas (id),
  creado_en       TEXT NOT NULL,
  clave_operacion TEXT,
  UNIQUE (creado_por, clave_operacion)
);

CREATE TABLE sesiones (
  hash_token TEXT PRIMARY KEY,
  persona_id INTEGER NOT NULL REFERENCES personas (id),
  vence_en   TEXT NOT NULL
);

CREATE TABLE tokens (
  hash_token TEXT PRIMARY KEY,
  persona_id INTEGER NOT NULL REFERENCES personas (id)
);
