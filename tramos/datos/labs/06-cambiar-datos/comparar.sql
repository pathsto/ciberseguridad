-- Compara la base abierta con la original. Se corre desde la carpeta del laboratorio, con la copia abierta:
--   .read comparar.sql
-- «antes»: filas de la original que ya no están iguales en la copia. «despues»: filas de la copia que no estaban así.
ATTACH 'trabajo/original.db' AS original;
SELECT 'antes' AS cuando, * FROM (SELECT * FROM original.titeres EXCEPT SELECT * FROM main.titeres)
UNION ALL
SELECT 'despues' AS cuando, * FROM (SELECT * FROM main.titeres EXCEPT SELECT * FROM original.titeres)
ORDER BY id, cuando;
DETACH original;
