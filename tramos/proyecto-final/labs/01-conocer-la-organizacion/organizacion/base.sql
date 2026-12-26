-- Las siete tablas de La Percha Andariega. Las fechas de préstamo van como AAAA-MM-DD
-- y los momentos, en UTC, como AAAA-MM-DDTHH:MM:SSZ.
CREATE TABLE grupos (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL UNIQUE,
    contacto TEXT NOT NULL,
    correo TEXT NOT NULL,
    telefono TEXT NOT NULL
);
-- Las cuentas para entrar a la web. grupo_id queda vacío en las del equipo.
CREATE TABLE personas (
    id INTEGER PRIMARY KEY,
    usuario TEXT NOT NULL UNIQUE,
    nombre TEXT NOT NULL,
    rol TEXT NOT NULL,
    clave TEXT NOT NULL,
    grupo_id INTEGER REFERENCES grupos(id)
);
-- estado: disponible o en arreglo.
CREATE TABLE prendas (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    talle TEXT NOT NULL,
    caja TEXT NOT NULL,
    estado TEXT NOT NULL
);
CREATE TABLE mensajes (
    id INTEGER PRIMARY KEY,
    grupo_id INTEGER REFERENCES grupos(id),
    correo TEXT NOT NULL,
    asunto TEXT NOT NULL,
    texto TEXT NOT NULL,
    recibido TEXT NOT NULL,
    estado TEXT NOT NULL
);
-- Lo que un grupo pide. estado: pendiente, aceptado o cancelado.
CREATE TABLE pedidos (
    id INTEGER PRIMARY KEY,
    grupo_id INTEGER NOT NULL REFERENCES grupos(id),
    prenda_id INTEGER NOT NULL REFERENCES prendas(id),
    desde TEXT NOT NULL,
    hasta TEXT NOT NULL,
    nota TEXT NOT NULL DEFAULT '',
    estado TEXT NOT NULL,
    mensaje_id INTEGER REFERENCES mensajes(id)
);
-- Lo que se presta. Nace de un pedido aceptado.
-- estado: reservado, entregado, devuelto o cancelado.
CREATE TABLE prestamos (
    id INTEGER PRIMARY KEY,
    pedido_id INTEGER NOT NULL REFERENCES pedidos(id),
    estado TEXT NOT NULL
);
-- Una fila por cada cambio que hacen la web o el agente.
CREATE TABLE cambios (
    id INTEGER PRIMARY KEY,
    momento TEXT NOT NULL,
    actor TEXT NOT NULL,
    en_nombre_de TEXT NOT NULL,
    accion TEXT NOT NULL,
    objeto TEXT NOT NULL,
    resultado TEXT NOT NULL,
    traza TEXT NOT NULL
);
