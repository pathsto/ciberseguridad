-- Como postgres, el superusuario, haciéndose pasar por app.
BEGIN;
SET ROLE app;
SELECT session_user, current_user;
UPDATE arboles SET riego = 7 WHERE id = 1;
RESET ROLE;
SELECT rol, operacion, arbol, riego_antes, riego_despues FROM cambios ORDER BY id DESC LIMIT 1;
ROLLBACK;
