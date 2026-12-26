CREATE TABLE cuentas (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL UNIQUE,
    rol TEXT NOT NULL CHECK (rol IN ('cliente', 'tecnico', 'coordinacion')),
    clave TEXT
);

CREATE TABLE reparaciones (
    id INTEGER PRIMARY KEY,
    cliente_id INTEGER NOT NULL REFERENCES cuentas (id),
    tecnico_id INTEGER REFERENCES cuentas (id),
    tipo TEXT NOT NULL CHECK (tipo IN ('pantalla', 'bateria', 'revision')),
    titulo TEXT NOT NULL,
    apellido TEXT NOT NULL,
    fecha TEXT NOT NULL,
    costo INTEGER NOT NULL CHECK (costo > 0),
    estado TEXT NOT NULL DEFAULT 'recibida'
        CHECK (estado IN ('recibida', 'en curso', 'terminada', 'cancelada')),
    enlace TEXT NOT NULL DEFAULT ''
);

CREATE TABLE comentarios (
    id INTEGER PRIMARY KEY,
    reparacion_id INTEGER NOT NULL REFERENCES reparaciones (id),
    cuenta_id INTEGER NOT NULL REFERENCES cuentas (id),
    texto TEXT NOT NULL
);

CREATE TABLE fotos (
    reparacion_id INTEGER PRIMARY KEY REFERENCES reparaciones (id),
    tipo TEXT NOT NULL,
    datos BLOB NOT NULL
);

CREATE TABLE facturas (
    reparacion_id INTEGER PRIMARY KEY REFERENCES reparaciones (id),
    total INTEGER NOT NULL
);

CREATE TABLE sesiones (
    huella TEXT PRIMARY KEY,
    cuenta_id INTEGER NOT NULL REFERENCES cuentas (id),
    creada REAL NOT NULL,
    usada REAL NOT NULL
);

CREATE TABLE restablecimientos (
    huella TEXT PRIMARY KEY,
    cuenta_id INTEGER NOT NULL REFERENCES cuentas (id),
    vence REAL NOT NULL
);
