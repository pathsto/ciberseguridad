CREATE TABLE cuentas (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL UNIQUE,
    rol TEXT NOT NULL CHECK (rol IN ('cliente', 'tecnico', 'coordinacion')),
    clave TEXT
);

CREATE TABLE reparaciones (
    id INTEGER PRIMARY KEY,
    cliente_id INTEGER NOT NULL REFERENCES cuentas (id),
    titulo TEXT NOT NULL,
    estado TEXT NOT NULL CHECK (estado IN ('recibida', 'en curso', 'terminada'))
);

-- cuenta_id es NULL mientras nadie entró. creada y usada son segundos.
CREATE TABLE sesiones (
    huella TEXT PRIMARY KEY,
    cuenta_id INTEGER REFERENCES cuentas (id),
    destino TEXT,
    creada REAL NOT NULL,
    usada REAL NOT NULL
);
