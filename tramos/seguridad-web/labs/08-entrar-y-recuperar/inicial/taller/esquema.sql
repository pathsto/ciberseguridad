CREATE TABLE cuentas (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL UNIQUE,
    rol TEXT NOT NULL CHECK (rol IN ('cliente', 'tecnico', 'coordinacion')),
    correo TEXT NOT NULL,
    clave TEXT NOT NULL  -- el hash, no la clave
);

CREATE TABLE reparaciones (
    id INTEGER PRIMARY KEY,
    cliente_id INTEGER NOT NULL REFERENCES cuentas (id),
    tecnico_id INTEGER REFERENCES cuentas (id),
    tipo TEXT NOT NULL,
    titulo TEXT NOT NULL,
    apellido TEXT NOT NULL,
    fecha TEXT NOT NULL,
    costo INTEGER NOT NULL,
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

-- Los enlaces para elegir otra clave. vence va en segundos, como el reloj de la aplicación.
CREATE TABLE restablecimientos (
    huella TEXT PRIMARY KEY,
    cuenta_id INTEGER NOT NULL REFERENCES cuentas (id),
    vence REAL NOT NULL
);
