-- Lo que corrió quien entregó el informe de la parte 5.
UPDATE radios SET estado = 'no funciona' WHERE sala = 4;
UPDATE radios SET estado = 'funciona' WHERE estado = 'en taller';
UPDATE radios SET sala = 3 WHERE sala = 2;
UPDATE radios SET sala = 2 WHERE sala = 3;
