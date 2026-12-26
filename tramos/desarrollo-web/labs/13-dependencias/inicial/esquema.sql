CREATE TABLE IF NOT EXISTS personas (
  id         INTEGER PRIMARY KEY,
  usuario    TEXT NOT NULL UNIQUE,
  nombre     TEXT NOT NULL,
  contacto   TEXT,
  rol        TEXT NOT NULL,
  hash_clave TEXT
);

CREATE TABLE IF NOT EXISTS arreglos (
  id         INTEGER PRIMARY KEY,
  titulo     TEXT NOT NULL,
  detalle    TEXT NOT NULL,
  sector     TEXT NOT NULL,
  estado     TEXT NOT NULL DEFAULT 'nuevo' CHECK (estado IN ('nuevo', 'en_curso', 'cerrado')),
  creado_por INTEGER NOT NULL REFERENCES personas (id),
  creado_en  TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Una persona inventada: en esta clase no hay cuentas. / A made-up person: there are no accounts in this class.
INSERT OR IGNORE INTO personas (id, usuario, nombre, rol) VALUES (1, 'practica', 'Persona de práctica', 'vive');
