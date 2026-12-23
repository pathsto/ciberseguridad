CREATE TABLE IF NOT EXISTS personas (
    id INTEGER PRIMARY KEY,
    usuario TEXT NOT NULL UNIQUE,
    nombre TEXT NOT NULL,
    contacto TEXT NOT NULL,
    rol TEXT NOT NULL,
    hash_clave TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS arreglos (
    id INTEGER PRIMARY KEY,
    titulo TEXT NOT NULL,
    detalle TEXT NOT NULL,
    sector TEXT NOT NULL,
    estado TEXT NOT NULL DEFAULT 'nuevo' CHECK (estado IN ('nuevo', 'en_curso', 'cerrado')),
    creado_por INTEGER NOT NULL REFERENCES personas (id),
    creado_en TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Una persona inventada. Todavía no hay cuentas para entrar.
-- A made-up person. There are no accounts to sign in with yet.
INSERT OR IGNORE INTO personas (id, usuario, nombre, contacto, rol, hash_clave)
VALUES (1, 'practica', 'Persona de práctica', 'practica@example.org', 'habitante', 'sin clave');
