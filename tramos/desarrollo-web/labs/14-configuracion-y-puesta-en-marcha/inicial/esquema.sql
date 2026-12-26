CREATE TABLE IF NOT EXISTS personas (
  id         INTEGER PRIMARY KEY,
  usuario    TEXT NOT NULL UNIQUE,
  nombre     TEXT NOT NULL,
  contacto   TEXT,
  rol        TEXT NOT NULL CHECK (rol IN ('vive', 'mantenimiento', 'agente')),
  hash_clave TEXT
);

CREATE TABLE IF NOT EXISTS arreglos (
  id         INTEGER PRIMARY KEY,
  titulo     TEXT NOT NULL,
  detalle    TEXT NOT NULL,
  sector     TEXT NOT NULL,
  estado     TEXT NOT NULL DEFAULT 'nuevo' CHECK (estado IN ('nuevo', 'en_curso', 'cerrado')),
  creado_por INTEGER NOT NULL REFERENCES personas (id),
  creado_en  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS sesiones (
  hash_token TEXT PRIMARY KEY,
  persona_id INTEGER NOT NULL REFERENCES personas (id),
  vence_en   TEXT NOT NULL
);
