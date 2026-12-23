-- Una fila por INSERT, cada una con su línea de predicción.
-- v: tiene que entrar. m: no tiene que entrar.
-- Después de «espera:» va una de estas palabras:
--   entra   PRIMARY KEY   NOT NULL   UNIQUE   CHECK   FOREIGN KEY   STRICT

-- v1 espera: entra
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo)
  VALUES (14, 'S2', '2027-03-02', '10:00', 40, 'control');

-- m1 espera: PRIMARY KEY
INSERT INTO sillon (codigo) VALUES ('S1');
