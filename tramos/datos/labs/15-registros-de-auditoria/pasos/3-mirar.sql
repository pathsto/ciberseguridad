-- Como duena: lo que quedó.
SELECT id, nombre, riego FROM arboles ORDER BY id;
SELECT id, rol, operacion, arbol, nombre_antes, nombre_despues, riego_antes, riego_despues, telefono_cambio
FROM cambios ORDER BY id;
SELECT id, cuando, rol FROM cambios ORDER BY id;
