-- Todo es ficticio: el taller, las personas, las torres y los registros.

-- Lecturas. Cada fila de visitas es una visita a una torre.
CREATE TABLE visitas (
    id       INTEGER PRIMARY KEY,
    torre    TEXT NOT NULL,
    fecha    TEXT NOT NULL,
    minutos  INTEGER NOT NULL,
    relojero TEXT                -- NULL: no quedó anotado quién fue
);
INSERT INTO visitas (id, torre, fecha, minutos, relojero) VALUES
    (1, 'Municipalidad', '2026-08-03',  90, 'Elsa'),
    (2, 'Estación',      '2026-08-04',  40, 'Elsa'),
    (3, 'Municipalidad', '2026-08-10',  30, NULL),
    (4, 'Parroquia',     '2026-08-11', 120, 'Bruno'),
    (5, 'Municipalidad', '2026-08-17',  60, 'Bruno'),
    (6, 'Estación',      '2026-08-18',  50, NULL),
    (7, 'Parroquia',     '2026-08-19',  30, 'Elsa'),
    (8, 'Mercado',       '2026-08-20',  45, 'Elsa');

-- Cada fila de repuestos es una pieza que se cambió en una visita.
CREATE TABLE repuestos (
    visita INTEGER NOT NULL,
    pieza  TEXT NOT NULL
);
INSERT INTO repuestos (visita, pieza) VALUES
    (1, 'cable'), (1, 'buje'), (1, 'pasador'),
    (4, 'engranaje'), (4, 'cable'),
    (5, 'buje'),
    (8, 'aguja');

-- Práctica, partes 1 a 4. Cada fila de intentos es un intento de entrar al sistema.
CREATE TABLE intentos (
    id        INTEGER PRIMARY KEY,
    momento   TEXT NOT NULL,     -- AAAA-MM-DD HH:MM:SS
    cuenta    TEXT NOT NULL,     -- lo que se escribió, exista o no esa cuenta
    resultado TEXT NOT NULL,     -- 'bien' o 'falla'
    equipo    TEXT               -- NULL: el sistema no reconoció el equipo
);
INSERT INTO intentos (id, momento, cuenta, resultado, equipo) VALUES
    ( 1, '2026-09-14 08:02:11', 'nadia',    'bien',  'pc-mostrador'),
    ( 2, '2026-09-14 08:15:40', 'irene',    'falla', 'pc-taller'),
    ( 3, '2026-09-14 08:16:05', 'irene',    'bien',  'pc-taller'),
    ( 4, '2026-09-14 08:47:30', 'deposito', 'falla', 'tablet'),
    ( 5, '2026-09-14 09:03:12', 'tobias',   'falla', 'pc-taller'),
    ( 6, '2026-09-14 09:03:41', 'tobias',   'falla', 'pc-taller'),
    ( 7, '2026-09-14 09:04:20', 'tobias',   'falla', 'pc-taller'),
    ( 8, '2026-09-14 09:05:02', 'tobias',   'bien',  'pc-taller'),
    ( 9, '2026-09-14 09:20:18', 'irene',    'falla', 'tablet'),
    (10, '2026-09-14 09:20:55', 'irene',    'bien',  'tablet'),
    (11, '2026-09-14 09:31:07', 'nadia',    'bien',  'pc-mostrador'),
    (12, '2026-09-14 09:52:44', 'deposito', 'falla', 'tablet'),
    (13, '2026-09-14 15:10:26', 'nadia',    'bien',  'pc-mostrador'),
    (14, '2026-09-14 21:14:09', 'admin',    'falla', NULL),
    (15, '2026-09-14 21:14:12', 'admin',    'falla', NULL),
    (16, '2026-09-14 21:14:15', 'admin',    'falla', NULL),
    (17, '2026-09-15 08:05:33', 'nadia',    'bien',  'pc-mostrador'),
    (18, '2026-09-15 09:01:50', 'tobias',   'falla', 'pc-mostrador'),
    (19, '2026-09-15 09:02:37', 'tobias',   'falla', 'pc-taller'),
    (20, '2026-09-15 09:10:04', 'irene',    'bien',  'pc-taller'),
    (21, '2026-09-15 09:12:48', 'deposito', 'falla', NULL),
    (22, '2026-09-15 09:13:30', 'deposito', 'falla', NULL),
    (23, '2026-09-15 09:14:21', 'deposito', 'bien',  'tablet'),
    (24, '2026-09-15 09:40:16', 'nadia',    'bien',  'pc-mostrador');

-- Cada fila de permisos es un área que una cuenta puede abrir.
CREATE TABLE permisos (
    cuenta TEXT NOT NULL,
    area   TEXT NOT NULL,
    PRIMARY KEY (cuenta, area)
);
INSERT INTO permisos (cuenta, area) VALUES
    ('tobias',   'planos'),
    ('tobias',   'repuestos'),
    ('irene',    'planos'),
    ('irene',    'clientes'),
    ('irene',    'repuestos'),
    ('deposito', 'repuestos'),
    ('nadia',    'clientes');

-- Práctica, parte 5. La puerta junta en una fila los rechazos iguales y
-- seguidos de una misma tarjeta, y anota cuántos fueron en veces.
CREATE TABLE rechazos (
    id      INTEGER PRIMARY KEY,
    desde   TEXT NOT NULL,       -- AAAA-MM-DD HH:MM, el primero de los que junta
    tarjeta TEXT NOT NULL,
    veces   INTEGER NOT NULL
);
INSERT INTO rechazos (id, desde, tarjeta, veces) VALUES
    (1, '2026-10-03 07:10', 'lucio',    1),
    (2, '2026-10-03 07:12', 'lucio',    4),
    (3, '2026-10-03 07:40', 'marta',    2),
    (4, '2026-10-03 08:05', 'lucio',    1),
    (5, '2026-10-03 08:20', 'suplente', 2),
    (6, '2026-10-03 08:45', 'marta',    1),
    (7, '2026-10-03 09:15', 'ramon',    2),
    (8, '2026-10-03 09:30', 'ramon',    1),
    (9, '2026-10-03 09:50', 'suplente', 1);

-- Cada fila de turnos es un turno en el que trabaja una persona.
CREATE TABLE turnos (
    tarjeta TEXT NOT NULL,
    turno   TEXT NOT NULL,
    PRIMARY KEY (tarjeta, turno)
);
INSERT INTO turnos (tarjeta, turno) VALUES
    ('lucio', 'mañana'),
    ('marta', 'mañana'),
    ('marta', 'tarde'),
    ('ramon', 'tarde');
