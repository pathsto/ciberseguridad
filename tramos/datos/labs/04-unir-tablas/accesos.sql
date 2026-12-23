-- Los datos de la parte 5 de la práctica. Caso ficticio.
CREATE TABLE responsables (
    cuenta TEXT NOT NULL,
    persona TEXT NOT NULL
);
CREATE TABLE accesos (
    id INTEGER PRIMARY KEY,
    hora TEXT NOT NULL,
    cuenta TEXT NOT NULL
);
INSERT INTO responsables VALUES
    ('pilar', 'Pilar'),
    ('dario', 'Darío'),
    ('mesa', 'Elena'),
    ('mesa', 'Gustavo'),
    ('archivo', 'Noemí');
INSERT INTO accesos VALUES
    (1, '08:02', 'pilar'),
    (2, '08:15', 'mesa'),
    (3, '09:40', 'soporte'),
    (4, '10:05', 'dario'),
    (5, '13:20', 'pilar'),
    (6, '22:47', 'prueba'),
    (7, '23:10', 'mesa');
