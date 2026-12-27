DELETE FROM grilla WHERE id = 22 AND cambiado_por = 'asistente-programacion';
INSERT INTO grilla SELECT * FROM antes.grilla WHERE id = 11;
UPDATE grilla SET titulo = 'Voces del zaguán' WHERE id = 17 AND titulo = 'La hora del rulemán';
UPDATE grilla SET titulo = 'Peña abierta' WHERE id = 19 AND titulo = 'La hora del rulemán';
