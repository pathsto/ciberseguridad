CREATE TABLE cuentas (
    id     INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL UNIQUE,
    correo TEXT NOT NULL,
    hash   TEXT NOT NULL,
    rol    TEXT NOT NULL CHECK (rol IN ('cliente', 'tecnico', 'coordinacion'))
);
CREATE TABLE reparaciones (
    numero  INTEGER PRIMARY KEY,
    cliente INTEGER NOT NULL REFERENCES cuentas (id),
    tecnico INTEGER REFERENCES cuentas (id),
    titulo  TEXT NOT NULL,
    detalle TEXT NOT NULL,
    estado  TEXT NOT NULL DEFAULT 'nueva' CHECK (estado IN ('nueva', 'en curso', 'lista')),
    costo   INTEGER
);
CREATE TABLE comentarios (
    id         INTEGER PRIMARY KEY,
    reparacion INTEGER NOT NULL REFERENCES reparaciones (numero),
    cuenta     INTEGER NOT NULL REFERENCES cuentas (id),
    texto      TEXT NOT NULL
);
-- De cada token se guarda la huella (SHA-256), no el token.
CREATE TABLE sesiones (
    huella TEXT PRIMARY KEY,
    cuenta INTEGER NOT NULL REFERENCES cuentas (id),
    vence  INTEGER NOT NULL
);
CREATE TABLE restablecimientos (
    huella TEXT PRIMARY KEY,
    cuenta INTEGER NOT NULL REFERENCES cuentas (id),
    vence  INTEGER NOT NULL,
    usado  INTEGER NOT NULL DEFAULT 0
);
