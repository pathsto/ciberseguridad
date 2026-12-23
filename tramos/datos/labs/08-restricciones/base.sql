-- Lo que el consultorio ya tiene cargado. Personas y documentos inventados.
INSERT INTO sillon (codigo) VALUES ('S1');
INSERT INTO sillon (codigo) VALUES ('S2');
INSERT INTO paciente (ficha, nombre, documento, nacimiento) VALUES (12, 'Ana Ledesma', 'D-501', 1958);
INSERT INTO paciente (ficha, nombre, documento, nacimiento) VALUES (13, 'Bruno Paz', NULL, NULL);
INSERT INTO paciente (ficha, nombre, documento, nacimiento) VALUES (14, 'Carla Núñez', 'D-502', 1990);
INSERT INTO turno (numero, paciente, sillon, dia, hora, minutos, tipo) VALUES (1, 12, 'S1', '2027-03-02', '10:00', 60, 'primera');
INSERT INTO turno (numero, paciente, sillon, dia, hora, minutos, tipo) VALUES (2, 13, 'S1', '2027-03-02', '11:00', 20, 'control');
