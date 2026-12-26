CREATE TABLE cuentas (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL UNIQUE,
    rol TEXT NOT NULL CHECK (rol IN ('cliente', 'tecnico', 'coordinacion')),
    clave TEXT,
    correo TEXT NOT NULL,
    avisos TEXT NOT NULL DEFAULT 'si' CHECK (avisos IN ('si', 'no'))
);

CREATE TABLE reparaciones (
    id INTEGER PRIMARY KEY,
    cliente_id INTEGER NOT NULL REFERENCES cuentas (id),
    titulo TEXT NOT NULL,
    estado TEXT NOT NULL CHECK (estado IN ('recibida', 'en curso', 'terminada'))
);

-- huella es el hash del identificador que lleva la cookie. creada y usada son segundos.
CREATE TABLE sesiones (
    huella TEXT PRIMARY KEY,
    cuenta_id INTEGER NOT NULL REFERENCES cuentas (id),
    token TEXT NOT NULL,
    creada REAL NOT NULL,
    usada REAL NOT NULL
);
