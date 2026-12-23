-- Caso ficticio: el funicular de un cerro. Dos tablas, sin datos de personas.

-- Los avisos que cargó el turno de mantenimiento. Se usan en las lecturas.
CREATE TABLE avisos (
    id INTEGER PRIMARY KEY,
    equipo TEXT NOT NULL,
    tipo TEXT NOT NULL,
    gravedad INTEGER NOT NULL,
    fecha TEXT NOT NULL,
    estado TEXT NOT NULL
);

INSERT INTO avisos VALUES
    (1, 'consola',  'acceso', 3, '2026-03-02', 'abierto'),
    (2, 'boletera', 'red',    1, '2026-03-02', 'cerrado'),
    (3, 'camaras',  'acceso', 1, '2026-03-05', 'abierto'),
    (4, 'boletera', 'red',    2, '2026-03-09', 'abierto'),
    (5, 'consola',  'disco',  3, '2026-03-11', 'cerrado'),
    (6, 'camaras',  'acceso', 2, '2026-03-14', 'cerrado');

-- Los equipos. «expuesto» dice si se puede llegar a él desde internet y
-- «actualizado», la fecha de su última actualización. Se usan en la práctica.
CREATE TABLE equipos (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    lugar TEXT NOT NULL,
    expuesto TEXT NOT NULL,
    actualizado TEXT NOT NULL,
    criticidad INTEGER NOT NULL
);

INSERT INTO equipos VALUES
    (1,  'motor',      'base',   'no', '2025-11-20', 3),
    (2,  'consola',    'base',   'si', '2026-01-15', 3),
    (3,  'altavoces',  'base',   'no', '2026-02-10', 2),
    (4,  'boletera',   'media',  'si', '2025-12-03', 3),
    (5,  'molinete',   'media',  'no', '2025-10-08', 2),
    (6,  'pantalla',   'media',  'si', '2026-02-21', 1),
    (7,  'camaras',    'taller', 'si', '2025-09-30', 2),
    (8,  'impresora',  'taller', 'no', '2026-01-27', 1),
    (9,  'mirador',    'cima',   'si', '2026-02-02', 2),
    (10, 'meteo',      'cima',   'si', '2025-12-19', 1),
    (11, 'respaldo',   'taller', 'no', '2025-12-28', 3),
    (12, 'calefactor', 'base',   'no', '2026-01-09', 1);
