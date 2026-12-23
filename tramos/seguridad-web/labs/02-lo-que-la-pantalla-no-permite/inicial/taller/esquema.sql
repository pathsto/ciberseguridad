CREATE TABLE cuentas (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL UNIQUE,
    rol TEXT NOT NULL CHECK (rol IN ('cliente', 'tecnico', 'coordinacion')),
    clave TEXT
);

-- Esta tabla acepta lo que le manden: es parte de la falla de la clase.
CREATE TABLE reparaciones (
    id INTEGER PRIMARY KEY,
    cliente_id INTEGER NOT NULL REFERENCES cuentas (id),
    tecnico_id INTEGER REFERENCES cuentas (id),
    tipo TEXT,
    titulo TEXT,
    apellido TEXT,
    fecha TEXT,
    costo INTEGER,
    estado TEXT NOT NULL DEFAULT 'recibida'
        CHECK (estado IN ('recibida', 'en curso', 'terminada'))
);

CREATE TABLE comentarios (
    id INTEGER PRIMARY KEY,
    reparacion_id INTEGER NOT NULL REFERENCES reparaciones (id),
    cuenta_id INTEGER NOT NULL REFERENCES cuentas (id),
    texto TEXT NOT NULL CHECK (length(texto) BETWEEN 1 AND 500)
);

CREATE TABLE sesiones (
    huella TEXT PRIMARY KEY,
    cuenta_id INTEGER NOT NULL REFERENCES cuentas (id),
    creada REAL NOT NULL,
    usada REAL NOT NULL
);

-- Esta copia no trae la recuperación de la cuenta: la tabla queda vacía.
CREATE TABLE restablecimientos (
    huella TEXT PRIMARY KEY,
    cuenta_id INTEGER NOT NULL REFERENCES cuentas (id),
    vence REAL NOT NULL
);
